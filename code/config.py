import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("REPO_ROOT", HERE.parent))
DATASET = ROOT / "dataset"
TRACE_DIR = HERE / "traces"

MODEL = os.environ.get("ORCH_MODEL", "gemini-flash-lite-latest")  # check_gemini.py lists the models your key can use
JUDGE_MODEL = os.environ.get("ORCH_JUDGE_MODEL", MODEL)
# USD per 1M tokens (input, output). Default 0 = Gemini free tier. For a paid model set ORCH_PRICE_IN / ORCH_PRICE_OUT to current rates.
PRICE_IN = float(os.environ.get("ORCH_PRICE_IN", "0"))
PRICE_OUT = float(os.environ.get("ORCH_PRICE_OUT", "0"))

# table -> (sqlite file, date column hidden after as_of). None = static table.
TABLES = {
    "ads": ("ads.sqlite", None),
    "case_scopes": ("case_scopes.sqlite", None),
    "delivery_report": ("delivery_report.sqlite", "delivery_date"),
    "outcome_reports": ("outcome_reports.sqlite", "reported_on"),
    "secondary_reports": ("secondary_reports.sqlite", "reported_on"),
    "video_segment_metrics": ("video_segment_metrics.sqlite", "reported_on"),
    "ab_tests": ("ab_tests.sqlite", "reported_on"),
    "ad_limits": ("ad_limits.sqlite", "reported_on"),
}

OUTPUT_COLUMNS = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
                  "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]
JSON_COLUMNS = [c for c in OUTPUT_COLUMNS if c.endswith("_json")]
