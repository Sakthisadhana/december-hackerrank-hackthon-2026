"""Deterministic verification of a plan against the contract and the as_of evidence.
errors = must fix (agent is told to resubmit). warnings = reported by the evaluator."""
import json, operator
from collections import defaultdict
from evidence import allowed_source_ids, OPS

STATUS = {"confirmed", "pending", "unavailable", "partial_window", "projected"}

def validate(plan: dict, req: dict, ev: dict, ads_ok: dict | None = None):
    errs, warns = [], []
    for k in ("allocations_json", "decision_metrics_json", "creative_recommendations_json", "comparisons_json", "evidence_refs_json"):
        v = plan.get(k)
        if not isinstance(v, list) or any(not isinstance(x, dict) for x in v):
            errs.append(f"{k} must be an array of objects ([] if empty)")
    if not str(plan.get("rationale") or "").strip(): errs.append("rationale is empty")
    if errs: return errs, warns

    try:
        budget = float(req["budget_usd"]); un = float(plan.get("unallocated_budget_usd"))
    except (TypeError, ValueError):
        return ["unallocated_budget_usd must be a number"], warns

    scopes = {s["scope_id"]: s for s in ev["scopes"]}
    limits = {(l["scope_id"], l["ad_id"]): l for l in ev["effective_ad_limits"]}
    cards = {(c["ad_id"], c["scope_id"]): c for c in ev["scorecards_by_ad_and_scope"]}
    total, per_scope, seen = 0.0, defaultdict(float), set()
    for a in plan["allocations_json"]:
        ad, sid, amt = a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"), a.get("allocation_usd")
        if not ad or not sid or not isinstance(amt, (int, float)) or amt <= 0:
            errs.append(f"bad allocation record {a} (need ad_variant_id, scope.scope_id, allocation_usd>0)"); continue
        if (ad, sid) in seen: errs.append(f"duplicate allocation for {ad} in {sid}")
        seen.add((ad, sid)); total += amt; per_scope[sid] += amt
        s = scopes.get(sid)
        if not s: errs.append(f"{sid} is not a scope of {req['case_id']}"); continue
        if s["eligible"] != 1: errs.append(f"{sid} is not eligible")
        lim = limits.get((sid, ad))
        if lim and amt > lim["max_spend_usd"] + 1e-9: errs.append(f"{ad} in {sid}: {amt} exceeds ad limit {lim['max_spend_usd']} ({lim['limit_id']})")
        c = cards.get((ad, sid))
        if c and not c["ad_matches_campaign"]: errs.append(f"{ad} is a peer/other-campaign ad and cannot be funded")
        if c and c["meets_secondary_limit"] is False: errs.append(f"{ad} in {sid} fails the secondary limit ({c['secondary_rate_pct']}%)")
        if c and c["meets_secondary_limit"] is None: warns.append(f"{ad} in {sid} funded with secondary status {c['secondary_status']}")
        if not c: warns.append(f"{ad} in {sid} has no delivery history at as_of")
    for sid, amt in per_scope.items():
        cap = scopes.get(sid, {}).get("max_spend_usd")
        if cap is not None and amt > cap + 1e-9: errs.append(f"{sid}: allocated {amt} exceeds scope cap {cap}")
    if un < -1e-9: errs.append("unallocated_budget_usd is negative")
    if abs(total + un - budget) > 0.01:
        errs.append(f"allocations ({total:g}) + unallocated ({un:g}) must equal the request budget ({budget:g}); unallocated is computed from rollout allocations only")

    for m in plan["decision_metrics_json"]:
        for side in ("primary", "secondary"):
            x = m.get(side)
            if not isinstance(x, dict): errs.append(f"decision metric missing {side}: {str(m)[:80]}"); continue
            if x.get("status") not in STATUS: errs.append(f"{side}.status must be one of {sorted(STATUS)}")
            if x.get("status") in ("pending", "unavailable") and x.get("value") not in (None,):
                errs.append(f"{side} is {x.get('status')} so value must be null")
        s = m.get("secondary") or {}
        if isinstance(s.get("value"), (int, float)) and isinstance(s.get("limit"), (int, float)) and s.get("operator") in OPS:
            if s.get("meets_limit") is not bool(OPS[s["operator"]](s["value"], s["limit"])):
                errs.append(f"meets_limit inconsistent with value/limit for {m.get('ad_variant_id')}")
    known_tests = {t["comparison_id"] for t in ev["ab_tests"]}
    for c in plan["comparisons_json"]:
        st = c.get("status")
        for f in ("arms", "varied", "held_fixed"):
            if not isinstance(c.get(f), list): errs.append(f"comparison.{f} must be a list of strings")
        if st == "analyzed" and c.get("comparison_id") not in known_tests: errs.append(f"analyzed comparison {c.get('comparison_id')} is not a visible completed test")
        elif st == "proposed" and (c.get("comparison_id") is not None or not c.get("decision_rule")): errs.append("proposed comparison needs comparison_id null and a decision_rule")
        elif st not in ("analyzed", "proposed"): errs.append("comparison.status must be analyzed or proposed")
    allowed = allowed_source_ids(ev)
    for r in plan["evidence_refs_json"]:
        if r.get("source_id") not in allowed: errs.append(f"evidence source_id {r.get('source_id')} was not in the retrieved evidence")
        if not r.get("detail"): errs.append("evidence ref needs a detail")
    return errs, warns
