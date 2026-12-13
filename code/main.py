"""python3 code/main.py  ->  runs every request in dataset/marketing_requests.csv and writes <repo>/output.csv
Options: --sample (use sample requests) --limit N --workers N --out PATH --fresh (ignore cached traces)"""
import argparse, csv, json, sys, threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from config import DATASET, ROOT, TRACE_DIR, OUTPUT_COLUMNS, JSON_COLUMNS

def fallback(req):
    """Only if the agent produced no validated plan: fund nothing (always within every limit), and say so."""
    return {"allocations_json": [], "unallocated_budget_usd": float(req["budget_usd"]), "decision_metrics_json": [],
            "creative_recommendations_json": [], "comparisons_json": [], "evidence_refs_json": [{"source_id": req["case_id"], "detail": "Request budget."}],
            "rationale": "The agent could not produce a validated plan for this request, so the full budget is left unallocated pending review."}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", action="store_true"); ap.add_argument("--limit", type=int)
    ap.add_argument("--workers", type=int, default=6); ap.add_argument("--fresh", action="store_true")
    ap.add_argument("--out", default=str(ROOT / "output.csv")); a = ap.parse_args()
    from agent import run_case
    from llm import DailyQuotaExhausted
    stop = threading.Event()
    src = DATASET / ("sample_marketing_requests.csv" if a.sample else "marketing_requests.csv")
    reqs = list(csv.DictReader(open(src, newline="", encoding="utf-8")))[: a.limit]
    TRACE_DIR.mkdir(exist_ok=True)

    def work(req):
        tp = TRACE_DIR / f"{req['case_id']}.json"
        if tp.exists() and not a.fresh:
            return req["case_id"], json.loads(tp.read_text())
        tr = {"case_id": req["case_id"], "plan": None, "error": "not run"}
        for _ in range(3):
            if stop.is_set(): break
            try:
                plan, tr, _ev = run_case(req)
                if plan: break
            except DailyQuotaExhausted as e:
                stop.set(); tr = {"case_id": req["case_id"], "plan": None, "error": "daily quota used up"}; break
            except Exception as e:
                tr = {"case_id": req["case_id"], "plan": None, "error": repr(e)}
        if tr.get("plan"): tp.write_text(json.dumps(tr, ensure_ascii=False, indent=1, default=str))  # only finished cases are cached
        return req["case_id"], tr

    traces = {}
    with ThreadPoolExecutor(a.workers) as ex:
        for f in as_completed([ex.submit(work, r) for r in reqs]):
            cid, tr = f.result(); traces[cid] = tr
            print(cid, "ok" if tr.get("plan") else "NO PLAN -> fallback", file=sys.stderr, flush=True)

    dump = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, OUTPUT_COLUMNS, lineterminator="\n"); w.writeheader()
        for r in reqs:
            p = traces[r["case_id"]].get("plan") or fallback(r)
            un = p["unallocated_budget_usd"]
            w.writerow({"case_id": r["case_id"], **{c: dump(p.get(c, [])) for c in JSON_COLUMNS},
                        "unallocated_budget_usd": int(un) if float(un).is_integer() else round(float(un), 2),
                        "rationale": " ".join(str(p.get("rationale", "")).split())})
    missing = [c for c, t in traces.items() if not t.get("plan")]
    print(f"wrote {a.out} ({len(reqs)} rows). Finished: {len(reqs) - len(missing)}. Not finished (safe fallback rows): {len(missing)}.", file=sys.stderr)
    if stop.is_set():
        print("STOPPED: the free daily Gemini limit is used up. Run the same command again after the quota resets (finished cases are kept), "
              "or set ORCH_MODEL to a model with a bigger free quota.", file=sys.stderr)

if __name__ == "__main__":
    main()
