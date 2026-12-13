"""Offline tests. They need the real dataset (REPO_ROOT=<repo> if code/ is not inside the repo).
The end-to-end test MOCKS the model with the worked sample plans purely to test plumbing (CSV format,
validator, evaluator); the shipped agent contains no case-specific answers."""
import csv, json, os, sys, pathlib, importlib
import pytest
HERE = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(HERE))
import config
DS = config.DATASET
pytestmark = pytest.mark.skipif(not (DS / "sample_output.csv").exists(), reason="dataset not found (set REPO_ROOT)")
import evidence, validator, tools

REQS = list(csv.DictReader(open(DS / "sample_marketing_requests.csv", encoding="utf-8"))) if DS.exists() else []
GOLD = {r["case_id"]: r for r in csv.DictReader(open(DS / "sample_output.csv", encoding="utf-8"))} if DS.exists() else {}

def gold_plan(cid):
    g = GOLD[cid]; p = {k: json.loads(g[k]) for k in config.JSON_COLUMNS}
    p["unallocated_budget_usd"] = float(g["unallocated_budget_usd"]); p["rationale"] = g["rationale"]; return p

def test_no_future_rows_visible():
    for r in REQS[:10]:
        db = evidence.CaseDB(r["as_of"])
        for t, (_, col) in config.TABLES.items():
            if col: assert db.query(f'SELECT MAX({col}) FROM {t}')["rows"][0][0] is None or db.query(f'SELECT MAX({col}) FROM {t}')["rows"][0][0][:10] <= r["as_of"][:10]

def test_raw_tables_and_writes_blocked():
    db = evidence.CaseDB("2026-01-01")
    assert "error" in db.query("select * from _raw_ads.ads") and "error" in db.query("drop table ads")

def test_pending_hidden_report_is_pending():            # a later report must not leak into an earlier cutoff
    r = next(x for x in REQS if x["case_id"] == "case_01")
    ev = evidence.build_evidence(evidence.CaseDB(r["as_of"]), r)
    c = {(x["ad_id"], x["scope_id"]): x for x in ev["scorecards_by_ad_and_scope"]}[("ad_12", "scope_29")]
    assert c["secondary_status"] == "pending" and c["meets_secondary_limit"] is None

def test_scorecards_reproduce_worked_plans():
    ok = tot = 0
    for r in REQS:
        ev = evidence.build_evidence(evidence.CaseDB(r["as_of"]), r)
        sc = {(c["ad_id"], c["scope_id"]): c for c in ev["scorecards_by_ad_and_scope"]}
        for m in json.loads(GOLD[r["case_id"]]["decision_metrics_json"]):
            c = sc.get((m["ad_variant_id"], m["scope"]["scope_id"])); tot += 1
            sv = m["secondary"]["value"]
            ok += bool(c) and m["secondary"]["status"] == c["secondary_status"] and ((sv is None and c["secondary_rate_pct"] is None) or abs(sv - c["secondary_rate_pct"]) < .02)
    assert ok == tot

def test_validator_accepts_worked_plans_and_rejects_bad_ones():
    for r in REQS:
        ev = evidence.build_evidence(evidence.CaseDB(r["as_of"]), r)
        assert validator.validate(gold_plan(r["case_id"]), r, ev)[0] == [], r["case_id"]
    r = REQS[0]; ev = evidence.build_evidence(evidence.CaseDB(r["as_of"]), r); p = gold_plan(r["case_id"])
    p["unallocated_budget_usd"] += 5; assert validator.validate(p, r, ev)[0]                    # budget mismatch
    p = gold_plan(r["case_id"]); p["evidence_refs_json"].append({"source_id": "delivery_99999", "detail": "x"}); assert validator.validate(p, r, ev)[0]
    p = gold_plan(r["case_id"]); p["allocations_json"][0]["scope"]["scope_id"] = "scope_01"; assert validator.validate(p, r, ev)[0]  # wrong scope

def test_tools():
    assert tools.compare_rates(50, 1000, 80, 1000)["supports_difference"] and not tools.compare_rates(5, 10, 6, 10)["supports_difference"]
    assert tools.calc("19*26-58")["result"] == 436 and "error" in tools.calc("__import__('os')")

def test_end_to_end_with_mocked_model(tmp_path, monkeypatch):
    import types
    fake = types.ModuleType("agent")
    def run_case(req):
        ev = evidence.build_evidence(evidence.CaseDB(req["as_of"]), req); p = gold_plan(req["case_id"])
        return p, {"case_id": req["case_id"], "plan": p, "calls": [{"tool": "read_brief"}, {"tool": "get_case_evidence"}],
                   "model_calls": [{"model": "mock", "input": 10, "output": 5, "cache_read": 0, "cache_write": 0}]}, ev
    fake.run_case = run_case; monkeypatch.setitem(sys.modules, "agent", fake)
    monkeypatch.setattr(config, "TRACE_DIR", tmp_path / "traces")
    import main; importlib.reload(main); monkeypatch.setattr(main, "TRACE_DIR", tmp_path / "traces")
    out = tmp_path / "output.csv"; monkeypatch.setattr(sys, "argv", ["main.py", "--sample", "--out", str(out), "--workers", "2"]); main.main()
    raw = out.read_bytes(); assert b"\r" not in raw
    rows = list(csv.DictReader(open(out, encoding="utf-8"))); assert len(rows) == len(REQS) and list(rows[0]) == config.OUTPUT_COLUMNS
    for r in rows:
        for c in config.JSON_COLUMNS: assert isinstance(json.loads(r[c]), list) and "\n" not in r[c] and ", " not in r[c][:3]
