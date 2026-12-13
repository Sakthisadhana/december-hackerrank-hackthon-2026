"""As_of-safe data access and deterministic evidence building.

Leakage control: every table is exposed only through a view that hides rows dated after the
request's as_of (delivery_date / reported_on). Nothing downstream can read later data."""
import json, operator, re, sqlite3
from config import DATASET, TABLES

OPS = {"<=": operator.le, "<": operator.lt, ">=": operator.ge, ">": operator.gt}
_num = lambda s: int(re.sub(r"\D", "", s or "0") or 0)

class CaseDB:
    def __init__(self, as_of: str):
        self.as_of = as_of[:10]
        self.con = sqlite3.connect(":memory:", uri=True)
        for t, (fname, datecol) in TABLES.items():
            self.con.execute(f"ATTACH DATABASE 'file:{DATASET / fname}?mode=ro' AS _raw_{t}")
            where = f' WHERE "{datecol}" IS NULL OR substr("{datecol}",1,10) <= \'{self.as_of}\'' if datecol else ""
            self.con.execute(f'CREATE TEMP VIEW "{t}" AS SELECT * FROM _raw_{t}."{t}"{where}')
        self.con.execute("PRAGMA query_only=ON")
        self.con.row_factory = sqlite3.Row

    def rows(self, sql, params=()):
        return [dict(r) for r in self.con.execute(sql, params)]

    def schema(self):
        out = {}
        for t, (_, datecol) in TABLES.items():
            cols = [r[1] for r in self.con.execute(f'PRAGMA table_info("{t}")')]
            n = self.con.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
            out[t] = {"columns": cols, "rows_visible_at_as_of": n,
                      "hidden_after_as_of_by": datecol or "(static table)"}
        return out

    def query(self, sql, limit=200):
        s = sql.strip().rstrip(";")
        if not re.match(r"(?is)^(select|with)\b", s) or ";" in s or "_raw_" in s.lower():
            return {"error": "Only a single SELECT/WITH over the provided views is allowed."}
        try:
            cur = self.con.execute(s); rows = cur.fetchmany(limit + 1)
            return {"columns": [d[0] for d in cur.description], "rows": [list(r) for r in rows[:limit]],
                    "truncated": len(rows) > limit}
        except Exception as e:
            return {"error": str(e)}

def _latest(rows, key):
    """Latest visible snapshot per key (by reported_on, then numeric report id)."""
    best = {}
    for r in rows:
        k = key(r); idn = _num(r.get("report_id") or "")
        if k not in best or (r["reported_on"], idn) > (best[k]["reported_on"], _num(best[k].get("report_id") or "")):
            best[k] = r
    return best

def _pct(n, d):
    return round(100.0 * n / d, 2) if n is not None and d else None

def build_evidence(db: CaseDB, req: dict) -> dict:
    cid, as_of = req["case_id"], db.as_of
    ev_name, met_name = req["success_event"], req["secondary_metric"]
    op, lim = req["secondary_operator"], float(req["secondary_limit_pct"])
    scopes = db.rows("SELECT * FROM case_scopes WHERE case_id=? ORDER BY scope_id", (cid,))
    sids = [s["scope_id"] for s in scopes]
    ph = ",".join("?" * len(sids)) or "''"
    limits = db.rows(f"SELECT * FROM ad_limits WHERE scope_id IN ({ph}) ORDER BY scope_id, ad_id, effective_on, reported_on", sids)
    peer_ads = db.rows("SELECT ad_id FROM ads WHERE ad_source='peer' AND campaign_id=?", (req["campaign_id"],))
    pids = [a["ad_id"] for a in peer_ads]; pph = ",".join("?" * len(pids)) or "''"
    dels = db.rows(f"""SELECT d.*, a.ad_source, a.campaign_id AS ad_campaign_id, a.cta, a.media_path, a.brand
                       FROM delivery_report d LEFT JOIN ads a USING(ad_id)
                       WHERE d.scope_id IN ({ph}) OR d.ad_id IN ({pph}) ORDER BY d.delivery_id""", sids + pids)
    dids = [d["delivery_id"] for d in dels]; dph = ",".join("?" * len(dids)) or "''"
    outs = db.rows(f"SELECT * FROM outcome_reports WHERE delivery_id IN ({dph})", dids)
    secs = db.rows(f"SELECT * FROM secondary_reports WHERE delivery_id IN ({dph}) AND metric=?", dids + [met_name])
    lo = _latest([o for o in outs], lambda r: (r["delivery_id"], r["event"]))
    ls = _latest(secs, lambda r: (r["delivery_id"], r["metric"]))

    drows = {}
    for d in dels:
        i = d["delivery_id"]
        o = lo.get((i, ev_name)); s = ls.get((i, met_name))
        drows[i] = {
            "delivery_id": i, "scope_id": d["scope_id"], "ad_id": d["ad_id"], "date": d["delivery_date"],
            "ad_source": d["ad_source"], "ad_matches_campaign": d["ad_campaign_id"] == req["campaign_id"] and d["ad_source"] == "campaign",
            "impressions": d["impressions"], "clicks": d["clicks"], "interactions": d["interactions"],
            "video_starts": d["video_starts"], "spend_usd": d["spend_usd"],
            "outcome": None if not o else {"report_id": o["report_id"], "count": o["count"], "reported_on": o["reported_on"],
                                           "settles_on": o["settles_on"], "definition": o["measurement_definition"],
                                           "status": "pending" if o["count"] is None else "confirmed"},
            "secondary": None if not s else {"report_id": s["report_id"], "numerator": s["numerator"], "denominator": s["denominator"],
                                             "window_days": s["window_days"], "reported_on": s["reported_on"], "settles_on": s["settles_on"],
                                             "status": "pending" if s["numerator"] is None else "confirmed"},
            "other_events_latest": [{"event": e, "stage": r["stage"], "count": r["count"], "report_id": r["report_id"],
                                    "definition": r["measurement_definition"]}
                                   for (di, e), r in lo.items() if di == i and e != ev_name],
        }

    def card(ids):
        ds = [drows[i] for i in ids]
        spend = round(sum(d["spend_usd"] or 0 for d in ds), 2)
        if any(d["outcome"] is None for d in ds): ost, oc = "unavailable", None
        elif any(d["outcome"]["status"] == "pending" for d in ds): ost, oc = "pending", None
        else: ost, oc = "confirmed", sum(d["outcome"]["count"] for d in ds)
        if any(d["secondary"] is None for d in ds): sst, rate, num, den = "unavailable", None, None, None
        elif any(d["secondary"]["status"] == "pending" for d in ds): sst, rate, num, den = "pending", None, None, None
        else:
            num = sum(d["secondary"]["numerator"] for d in ds); den = sum(d["secondary"]["denominator"] for d in ds)
            sst = "confirmed" if den else "unavailable"; rate = _pct(num, den)
        meets = None if rate is None else bool(OPS[op](rate, lim))
        return {"delivery_ids": ids, "spend_usd": spend, "qualifying_outcomes": oc, "outcome_status": ost,
                "cost_per_outcome": round(spend / oc, 2) if oc else None,
                "secondary_numerator": num, "secondary_denominator": den, "secondary_rate_pct": rate,
                "secondary_status": sst, "meets_secondary_limit": meets}

    pairs = {}
    for d in dels:
        if d["scope_id"] in sids and d["ad_source"] == "campaign": pairs.setdefault((d["ad_id"], d["scope_id"]), []).append(d["delivery_id"])
    peer_scope = {s["scope_id"]: s for s in db.rows("SELECT * FROM case_scopes WHERE scope_id IN (SELECT scope_id FROM delivery_report WHERE ad_id IN (%s))" % pph, pids)}
    peer_rows = [{**drows[d["delivery_id"]], "scope": peer_scope.get(d["scope_id"]), "metrics": card([d["delivery_id"]])}
                 for d in dels if d["ad_source"] == "peer" and d["ad_id"] in pids]
    ad_ids = sorted({d["ad_id"] for d in dels} | {l["ad_id"] for l in limits})
    cat = db.rows("SELECT ad_id, ad_source, brand, cta, media_path, ad_copy FROM ads WHERE ad_id IN (%s) OR (campaign_id=? AND ad_source='campaign')" % ",".join("?" * len(ad_ids) or "''"), ad_ids + [req["campaign_id"]])
    scorecards = [{"ad_id": a, "scope_id": s, **card(ids), "ad_source": drows[ids[0]]["ad_source"],
                   "ad_matches_campaign": drows[ids[0]]["ad_matches_campaign"]} for (a, s), ids in sorted(pairs.items())]

    # effective ad limits at as_of: latest effective_on <= as_of per (scope, ad); later-effective ones listed separately
    eff, future = {}, []
    for l in limits:
        if l["effective_on"] and l["effective_on"] > as_of: future.append(l); continue
        k = (l["scope_id"], l["ad_id"])
        if k not in eff or (l["effective_on"] or "", l["reported_on"]) >= (eff[k]["effective_on"] or "", eff[k]["reported_on"]): eff[k] = l

    tests = {}
    for t in db.rows(f"SELECT * FROM ab_tests WHERE delivery_id IN ({dph}) ORDER BY comparison_id, arm_id", dids):
        arm = {"arm_id": t["arm_id"], "delivery_id": t["delivery_id"], "assignment_method": t["assignment_method"],
               "changed_element": t["changed_element"], "held_fixed": t["held_fixed"], "reported_on": t["reported_on"]}
        tests.setdefault(t["comparison_id"], []).append(arm)
    for c, arms in tests.items():
        for a in arms: a["metrics"] = card([a["delivery_id"]])
    video = db.rows(f"SELECT * FROM video_segment_metrics WHERE delivery_id IN ({dph}) ORDER BY delivery_id, segment_start_ms", dids)

    return {"as_of": as_of, "request": {k: req[k] for k in req if req[k] != ""},
            "scopes": scopes, "effective_ad_limits": list(eff.values()), "not_yet_effective_ad_limits": future,
            "deliveries": [d for d in drows.values() if d["scope_id"] in sids],
            "peer_benchmarks": peer_rows, "ad_catalog": cat, "scorecards_by_ad_and_scope": scorecards,
            "ab_tests": [{"comparison_id": c, "arms": a} for c, a in tests.items()], "video_segments": video,
            "notes": ["Rows reported after as_of are hidden. Latest visible snapshot per delivery/event is used.",
                      "Scorecards pool all visible deliveries of an ad in a scope; status is pending if any report has a null count.",
                      "Events other than success_event (e.g. planning-deck credits) are NOT qualifying outcomes.",
                      "peer_benchmarks are other brands' ads for this campaign; use as a benchmark only if goal, audience, offer and window are comparable.",
                      "Scope max_spend_usd is a cap on the scope; effective_ad_limits cap an ad within a scope. null cap = not stated."]}

def allowed_source_ids(evidence: dict) -> set:
    ids = {evidence["request"]["case_id"], evidence["request"]["campaign_id"]}
    for s in evidence["scopes"]: ids.add(s["scope_id"])
    for l in evidence["effective_ad_limits"] + evidence["not_yet_effective_ad_limits"]: ids.add(l["limit_id"])
    for a in evidence["ad_catalog"]: ids.add(a["ad_id"])
    for d in evidence["deliveries"] + evidence["peer_benchmarks"]:
        ids |= {d["delivery_id"], d["ad_id"]}
        if d.get("scope"): ids.add(d["scope"]["scope_id"])
        for k in ("outcome", "secondary"):
            if d[k]: ids.add(d[k]["report_id"])
        for o in d["other_events_latest"]: ids.add(o["report_id"])
    for t in evidence["ab_tests"]:
        ids.add(t["comparison_id"]); ids |= {a["arm_id"] for a in t["arms"]}
    for v in evidence["video_segments"]: ids.add(v["segment_report_id"])
    return ids
