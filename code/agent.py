"""LLM tool-calling agent (Gemini): one run = one request -> one validated plan + a full trace.
The brief and the as_of-safe evidence are put in the first message (fewer model calls = fits free-tier quotas);
the model can still query SQL, inspect creatives, run significance tests and do arithmetic before submit_plan."""
import base64, json
from google.genai import types
import llm, tools
from config import MODEL, ROOT, HERE
from evidence import CaseDB, build_evidence
from validator import validate

PLAN_KEYS = ["allocations_json", "unallocated_budget_usd", "decision_metrics_json", "creative_recommendations_json",
             "comparisons_json", "evidence_refs_json", "rationale"]


def _system():
    contract = (ROOT / "problem_statement.md").read_text() if (ROOT / "problem_statement.md").exists() else ""
    guide = (ROOT / "dataset" / "output_json.md").read_text() if (ROOT / "dataset" / "output_json.md").exists() else ""
    base = (HERE / "prompts" / "system.md").read_text()
    return base + "\n\n# CHALLENGE CONTRACT\n" + contract + "\n\n# JSON FIELD GUIDE\n" + guide


def _fn(name, desc, props=None, required=None):
    schema = {"type": "object", "properties": props} if props else None
    if schema and required: schema["required"] = required
    return types.FunctionDeclaration(name=name, description=desc, **({"parameters_json_schema": schema} if schema else {}))


S, N = {"type": "string"}, {"type": "number"}
DECLS = [
    _fn("sql_query", "One read-only SELECT over as_of-filtered tables: ads, case_scopes, delivery_report, outcome_reports, secondary_reports, video_segment_metrics, ab_tests, ad_limits.",
        {"sql": S}, ["sql"]),
    _fn("inspect_creative", "View an ad's copy/CTA and its image, or video frames at given seconds (video timestamps are from the start of the video).",
        {"ad_id": S, "at_seconds": {"type": "array", "items": N}}, ["ad_id"]),
    _fn("compare_rates", "Two-proportion significance test between arms (a vs b).",
        {k: N for k in ("success_a", "n_a", "success_b", "n_b")}, ["success_a", "n_a", "success_b", "n_b"]),
    _fn("calc", "Evaluate an arithmetic expression exactly (use instead of mental maths).", {"expression": S}, ["expression"]),
    _fn("submit_plan", "Submit the final plan as ONE JSON string in plan_json, an object with keys: " + ", ".join(PLAN_KEYS) +
        ". It is validated (eligibility, caps, secondary limit, budget, citations). If errors come back, fix them and resubmit.",
        {"plan_json": S}, ["plan_json"]),
]
CONFIG = types.GenerateContentConfig(
    system_instruction=None, tools=[types.Tool(function_declarations=DECLS)],
    tool_config=types.ToolConfig(function_calling_config=types.FunctionCallingConfig(mode="ANY")),
    automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
    temperature=0.2, max_output_tokens=16000)


def _parts_from_blocks(blocks):
    parts = []
    for b in blocks:
        if b.get("type") == "image":
            parts.append(types.Part.from_bytes(data=base64.b64decode(b["source"]["data"]), mime_type=b["source"]["media_type"]))
        elif b.get("type") == "text":
            parts.append(types.Part.from_text(text=b["text"]))
    return parts


def _parse_plan(args):
    p = args.get("plan_json")
    if isinstance(p, str):
        try: p = json.loads(p)
        except Exception as e: return None, [f"plan_json is not valid JSON: {e}"]
    if not isinstance(p, dict): return None, ["plan_json must be a JSON object"]
    miss = [k for k in PLAN_KEYS if k not in p]
    return (p, []) if not miss else (None, [f"plan_json is missing keys: {miss}"])


def run_case(req: dict, max_turns=10):
    db = CaseDB(req["as_of"]); evidence = build_evidence(db, req)
    brief = tools.read_brief(req["campaign_id"])
    ev_text = json.dumps(evidence, ensure_ascii=False, separators=(",", ":"), default=str)
    cfg = CONFIG.model_copy(update={"system_instruction": _system()})
    first = ("Plan this request. Request row:\n" + json.dumps(req, ensure_ascii=False) +
             "\n\nCAMPAIGN BRIEF (already read for you):\n" + json.dumps(brief, ensure_ascii=False) +
             "\n\nCASE EVIDENCE (already retrieved for you; everything is cut off at as_of):\n" + ev_text +
             "\n\nUse sql_query / inspect_creative / compare_rates / calc only if they could change the decision, then call submit_plan.")
    contents = [types.Content(role="user", parts=[types.Part.from_text(text=first)])]
    trace = {"case_id": req["case_id"], "model": MODEL, "model_calls": [], "validation_rounds": [], "plan": None,
             "calls": [{"tool": "read_brief", "input": {"campaign_id": req["campaign_id"]}, "output": "[prefetched into first message]"},
                       {"tool": "get_case_evidence", "input": {}, "output": f"[prefetched into first message: {len(ev_text)} chars]"}]}
    for _ in range(max_turns):
        r = llm.generate(MODEL, contents, cfg)
        u = r.usage_metadata
        cached = (getattr(u, "cached_content_token_count", 0) or 0) if u else 0
        trace["model_calls"].append({"model": MODEL, "input": ((u.prompt_token_count or 0) - cached) if u else 0,
                                     "output": ((u.candidates_token_count or 0) + (getattr(u, "thoughts_token_count", 0) or 0)) if u else 0,
                                     "cache_read": cached, "cache_write": 0})
        cand = r.candidates[0] if r.candidates else None
        parts = (cand.content.parts or []) if cand and cand.content else []
        calls = [p.function_call for p in parts if p.function_call]
        if not calls:
            contents.append(types.Content(role="user", parts=[types.Part.from_text(text="Call submit_plan with your final plan.")]))
            continue
        contents.append(cand.content)
        responses, extra, done = [], [], False
        for c in calls:
            a, err = dict(c.args or {}), False
            try:
                if c.name == "sql_query": out = db.query(a["sql"])
                elif c.name == "inspect_creative":
                    out, blocks = tools.inspect_creative(db, a["ad_id"], a.get("at_seconds")); extra += _parts_from_blocks(blocks)
                elif c.name == "compare_rates": out = tools.compare_rates(**{k: a[k] for k in ("success_a", "n_a", "success_b", "n_b")})
                elif c.name == "calc": out = tools.calc(a["expression"])
                elif c.name == "submit_plan":
                    plan, perrs = _parse_plan(a)
                    errs, warns = (perrs, []) if perrs else validate(plan, req, evidence)
                    trace["validation_rounds"].append({"errors": errs, "warnings": warns})
                    if errs: out, err = {"validation_errors": errs}, True
                    else: out, done = {"ok": True, "warnings": warns}, True; trace["plan"] = plan
                else: out, err = {"error": "unknown tool"}, True
            except Exception as e:
                out, err = {"error": f"{type(e).__name__}: {e}"}, True
            text = json.dumps(out, ensure_ascii=False, separators=(",", ":"), default=str)[:60000]
            trace["calls"].append({"tool": c.name, "input": a if c.name != "submit_plan" else {"attempt": len(trace["validation_rounds"])},
                                   "output": text[:4000]})
            responses.append(types.Part.from_function_response(name=c.name, response={"error": text} if err else {"output": text}))
        contents.append(types.Content(role="user", parts=responses + extra))
        if done: break
    return trace["plan"], trace, evidence
