"""Evaluator for a full run.   python3 code/evaluation/main.py [--sample] [--judge] [--gold]
Reads output.csv + code/traces/*.json, re-derives evidence independently (as_of-safe), and writes
evaluation/evaluation.md (one verdict per case_id) and evaluation/usage_report.md."""
import argparse, csv, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from config import DATASET, ROOT, TRACE_DIR, OUTPUT_COLUMNS, JSON_COLUMNS, JUDGE_MODEL, PRICE_IN, PRICE_OUT
from evidence import CaseDB, build_evidence
from validator import validate

OUT = Path(__file__).resolve().parent
CREATIVE_WORDS = re.compile(r"creative|image|video|opening|headline|copy|brief|frame|timestamp|peer|language|cta", re.I)

def jl(s):
    try: return json.loads(s)
    except Exception: return None

def check_case(req, row, trace, ev):
    errs, warns, notes = [], [], []
    if not row: return ["no output row"], warns, notes
    if list(row.keys()) != OUTPUT_COLUMNS: errs.append("header/columns differ from contract")
    plan = {c: jl(row[c]) for c in JSON_COLUMNS}
    try: plan["unallocated_budget_usd"] = float(row["unallocated_budget_usd"])
    except ValueError: errs.append("unallocated_budget_usd not numeric"); return errs, warns, notes
    plan["rationale"] = row["rationale"]
    if any(plan[c] is None for c in JSON_COLUMNS): return errs + ["a _json column is not valid JSON"], warns, notes
    if not trace.get("plan"): warns.append("fallback row: agent produced no validated plan")
    e, w = validate(plan, req, ev); errs += e; warns += w

    # process checks from the trace
    used = [c["tool"] for c in trace.get("calls", [])]
    if "read_brief" not in used: warns.append("brief never read")
    if "get_case_evidence" not in used and "sql_query" not in used: errs.append("decided without retrieving any performance evidence")
    if plan["creative_recommendations_json"] and any(x.get("reference") for x in plan["creative_recommendations_json"]) and "inspect_creative" not in used:
        warns.append("creative claim with a reference but no creative was inspected")
    if CREATIVE_WORDS.search(req["question"]) and "inspect_creative" not in used and (plan["creative_recommendations_json"] or any(c.get("status") == "proposed" for c in plan["comparisons_json"])):
        warns.append("question concerns creative but no inspection happened")

    # independent metric re-computation
    cards = {(c["ad_id"], c["scope_id"]): c for c in ev["scorecards_by_ad_and_scope"]}
    ov = float(req["outcome_value_usd"]) if req["outcome_value_usd"] else None
    for m in plan["decision_metrics_json"]:
        c = cards.get((m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id")))
        if not c: warns.append(f"metric for {m.get('ad_variant_id')} has no matching delivery scorecard"); continue
        p, s = m.get("primary", {}), m.get("secondary", {})
        exp = {"cost_per_outcome": c["cost_per_outcome"], "max_confirmed_outcomes": c["qualifying_outcomes"],
               "net_value": (c["qualifying_outcomes"] * ov - c["spend_usd"]) if ov is not None and c["qualifying_outcomes"] is not None else "skip"}.get(req["objective"], "skip")
        if exp != "skip" and isinstance(p.get("value"), (int, float)) and exp is not None and abs(p["value"] - exp) > 0.02 * max(1, abs(exp)) + 0.01:
            errs.append(f"primary {p['value']} != recomputed {exp} for {m['ad_variant_id']}/{m['scope']['scope_id']}")
        if (s.get("value") is None) != (c["secondary_rate_pct"] is None) or (s.get("value") is not None and abs(s["value"] - c["secondary_rate_pct"]) > 0.05):
            errs.append(f"secondary {s.get('value')} != recomputed {c['secondary_rate_pct']} for {m['ad_variant_id']}/{m['scope']['scope_id']}")
        if s.get("meets_limit") != c["meets_secondary_limit"]: errs.append(f"meets_limit mismatch for {m['ad_variant_id']}/{m['scope']['scope_id']}")
    # leftover budget while a confirmed-passing option still had headroom
    alloc = defaultdict(float)
    for a in plan["allocations_json"]: alloc[a["scope"]["scope_id"]] += a["allocation_usd"]
    scopes = {s["scope_id"]: s for s in ev["scopes"]}; lims = {(l["scope_id"], l["ad_id"]): l["max_spend_usd"] for l in ev["effective_ad_limits"]}
    head = 0.0
    for sid, s in scopes.items():
        if s["eligible"] != 1 or s["max_spend_usd"] is None: continue
        best = [lims.get((sid, c["ad_id"]), s["max_spend_usd"]) for c in cards.values()
                if c["scope_id"] == sid and c["meets_secondary_limit"] and c["ad_matches_campaign"]]
        if best: head += max(0, min(s["max_spend_usd"], max(best)) - alloc.get(sid, 0))
    if plan["unallocated_budget_usd"] > 0.01 and head > 0.01:
        warns.append(f"${plan['unallocated_budget_usd']:g} unallocated while passing options had ${head:g} headroom")
    as_of = req["as_of"][:10]
    if any(d > as_of for d in re.findall(r"\d{4}-\d{2}-\d{2}", row["rationale"] + row["comparisons_json"])):
        warns.append("text mentions a date after as_of (check for leakage vs. a future test date)")
    notes.append("tools: " + ", ".join(f"{k}x{v}" for k, v in Counter(used).items()))
    return errs, warns, notes

def judge(client, req, plan_row, ev):
    from types import SimpleNamespace
    from google.genai import types
    import llm
    cards = json.dumps(ev["scorecards_by_ad_and_scope"], separators=(",", ":"))[:30000]
    prompt = ("You audit a marketing budget plan. Using ONLY the scorecards, judge whether the rationale and comparisons make claims the evidence supports. "
        'Reply JSON {"score":1-5,"issue":"<=20 words"} (5 = fully supported).\nREQUEST: ' + req["question"][:1500] +
        "\nSCORECARDS: " + cards + "\nPLAN: " + json.dumps({k: plan_row[k] for k in ("allocations_json", "comparisons_json", "rationale")})[:6000])
    r = llm.generate(JUDGE_MODEL, prompt, types.GenerateContentConfig(max_output_tokens=400, temperature=0))
    u = r.usage_metadata
    usage = SimpleNamespace(input_tokens=(u.prompt_token_count or 0) if u else 0, output_tokens=(u.candidates_token_count or 0) if u else 0)
    m = re.search(r"\{.*\}", r.text or "", re.S)
    try: return (json.loads(m.group(0)) if m else None), usage
    except Exception: return None, usage

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--sample", action="store_true"); ap.add_argument("--judge", action="store_true")
    ap.add_argument("--gold", action="store_true", help="also compare with dataset/sample_output.csv (sample cases)")
    ap.add_argument("--output", default=str(ROOT / "output.csv")); a = ap.parse_args()
    reqs = list(csv.DictReader(open(DATASET / ("sample_marketing_requests.csv" if a.sample else "marketing_requests.csv"), encoding="utf-8")))
    rows = {r["case_id"]: r for r in csv.DictReader(open(a.output, encoding="utf-8"))}
    gold = {r["case_id"]: r for r in csv.DictReader(open(DATASET / "sample_output.csv", encoding="utf-8"))} if a.gold else {}
    client = None
    if a.judge:
        client = True
    verdicts, stats, jscores, jtok = [], Counter(), [], [0, 0, 0]
    gm = dict(n=0, same_pairs=0, jac=0.0, l1=0.0)
    usage = defaultdict(lambda: Counter())
    for req in reqs:
        cid = req["case_id"]; tp = TRACE_DIR / f"{cid}.json"
        trace = json.loads(tp.read_text()) if tp.exists() else {}
        for mc in trace.get("model_calls", []):
            u = usage[mc["model"]]; u["calls"] += 1; u["requests"] += 0
            for k in ("input", "output", "cache_read", "cache_write"): u[k] += mc.get(k, 0)
        if trace.get("model_calls"): usage[trace["model_calls"][0]["model"]]["requests"] += 1
        ev = build_evidence(CaseDB(req["as_of"]), req)
        errs, warns, notes = check_case(req, rows.get(cid), trace, ev)
        if client and rows.get(cid) and not errs:
            j, u = judge(client, req, rows[cid], ev); jtok[0] += 1; jtok[1] += u.input_tokens; jtok[2] += u.output_tokens
            if j: jscores.append(j["score"]); 
            if j and j["score"] <= 3: warns.append(f"judge {j['score']}/5: {j['issue']}")
        verdict = "FAIL" if errs else ("REVIEW" if warns else "PASS")
        stats[verdict] += 1
        verdicts.append((cid, verdict, errs, warns, notes))
        if cid in gold and rows.get(cid):
            ga = {(x["ad_variant_id"], x["scope"]["scope_id"]): x["allocation_usd"] for x in jl(gold[cid]["allocations_json"])}
            pa = {(x["ad_variant_id"], x["scope"]["scope_id"]): x["allocation_usd"] for x in jl(rows[cid]["allocations_json"]) or []}
            gm["n"] += 1; gm["same_pairs"] += set(ga) == set(pa); gm["jac"] += len(set(ga) & set(pa)) / max(1, len(set(ga) | set(pa)))
            gm["l1"] += sum(abs(ga.get(k, 0) - pa.get(k, 0)) for k in set(ga) | set(pa)) / max(1.0, float(req["budget_usd"]))
    n = max(1, len(reqs))
    L = ["# Evaluation", "", f"Scored cases: {len(reqs)} | PASS {stats['PASS']} | REVIEW {stats['REVIEW']} | FAIL {stats['FAIL']}", "",
         "## How decisions are reviewed",
         "- **Evidence:** the evaluator rebuilds the as_of-safe evidence itself (rows reported after as_of are hidden) and checks the agent retrieved the brief and performance records, cited only IDs that exist in that evidence, and inspected creatives when it made creative claims.",
         "- **Reasoning:** every reported primary/secondary value, status and meets_limit is recomputed from delivery, outcome and secondary snapshots and compared; analyzed comparisons must be visible completed tests; proposed tests need a decision rule.",
         "- **Decision:** eligible scopes only, client campaign ads only, scope and ad caps, secondary limit, allocations + unallocated = budget; REVIEW flags budget left unallocated while passing options had headroom.",
         "- Verdicts: **FAIL** = a hard violation or wrong number; **REVIEW** = warnings (pending-metric funding, unexplained leftover, creative claim without inspection, judge score <= 3); **PASS** = none."]
    if gm["n"]: L += ["", f"Agreement with worked plans ({gm['n']} sample cases): same ad/scope set {gm['same_pairs']}/{gm['n']}, mean Jaccard {gm['jac']/gm['n']:.2f}, mean amount L1 gap {100*gm['l1']/gm['n']:.1f}% of budget."]
    if jscores: L += ["", f"LLM-judge evidence support: mean {sum(jscores)/len(jscores):.2f}/5 over {len(jscores)} cases."]
    L += ["", "## Verdict per case_id", "", "| case_id | verdict | reasons | steps |", "|---|---|---|---|"]
    for cid, v, errs, warns, notes in verdicts:
        reason = "; ".join(errs[:3] + warns[:3]) or "all checks passed"
        L.append(f"| {cid} | {v} | {reason.replace('|', '/')[:400]} | {(notes[0] if notes else 'no trace')} |")
    (OUT / "evaluation.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    cost = lambda u: (u["input"] * PRICE_IN + u["cache_write"] * PRICE_IN * 1.25 + u["cache_read"] * PRICE_IN * 0.1 + u["output"] * PRICE_OUT) / 1e6
    T = Counter(); R = ["# Token usage and cost", "", "Run: the full-dataset run that produced the submitted output.csv (from code/traces).", "",
                        "Provider: Google Gemini (free tier by default, so cost is 0 unless prices are set). Cost is an ESTIMATE from the per-million-token rates in config.py "
                        f"(input ${PRICE_IN}, output ${PRICE_OUT}; cache reads 0.1x and cache writes 1.25x input). Update ORCH_PRICE_IN/OUT for current prices.", "",
                        "| model | requests | model calls | input | cache read | cache write | output | total tokens | est. cost USD |", "|---|---|---|---|---|---|---|---|---|"]
    for m, u in usage.items():
        tot = u["input"] + u["output"] + u["cache_read"] + u["cache_write"]; c = cost(u)
        R.append(f"| {m} | {u['requests']} | {u['calls']} | {u['input']} | {u['cache_read']} | {u['cache_write']} | {u['output']} | {tot} | {c:.2f} |")
        for k in ("requests", "calls", "input", "output", "cache_read", "cache_write"): T[k] += u[k]
        T["tot"] += tot; T["cost"] += c
    reqn = max(1, len(reqs))
    R += ["", f"Totals: {T['calls']} model calls, {T['input']} input, {T['cache_read']} cache-read, {T['cache_write']} cache-write, {T['output']} output tokens = {T['tot']} tokens.",
          f"Requests in the run: {len(reqs)}. Average per request: {T['tot']/reqn:.0f} tokens, {T['calls']/reqn:.1f} model calls, estimated ${T['cost']/reqn:.4f}. Estimated total cost: ${T['cost']:.2f}."]
    if jtok[0]: R += ["", f"Evaluator LLM-judge (separate from the run above): {jtok[0]} calls, {jtok[1]} input / {jtok[2]} output tokens, model {JUDGE_MODEL}."]
    (OUT / "usage_report.md").write_text("\n".join(R) + "\n", encoding="utf-8")
    print(f"PASS {stats['PASS']} REVIEW {stats['REVIEW']} FAIL {stats['FAIL']}  -> evaluation/evaluation.md, usage_report.md")

if __name__ == "__main__":
    main()
