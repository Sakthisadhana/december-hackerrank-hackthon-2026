# Are the Campaigns Working? — budget-planning agent

## Setup
    pip install -r code/requirements.txt
    export GEMINI_API_KEY=...             # free key from aistudio.google.com (optional: ORCH_MODEL, ORCH_RPM)
    python3 code/check_gemini.py

## Reproduce output.csv and the evaluation (from the repository root)
    python3 code/main.py && python3 code/evaluation/main.py
`main.py` writes `output.csv` (500 rows) at the repo root and caches one trace per case in `code/traces/` (resumable;
`--fresh` re-runs). The evaluator writes `code/evaluation/evaluation.md` (one verdict per case_id) and
`code/evaluation/usage_report.md` (models, calls, tokens, estimated cost).
Quick checks: `python3 code/main.py --sample --limit 3`, `python3 code/evaluation/main.py --sample --gold`, `python3 -m pytest code/tests`.

## How it works
1. **Evidence layer (`evidence.py`)** exposes every SQLite table only through views that hide rows dated after the request's
   `as_of` (`delivery_date` / `reported_on`), so no later result can leak. It rebuilds, deterministically, the latest visible
   outcome and secondary snapshot per delivery, pools deliveries per (ad, scope), flags pending (null count) and unavailable
   results, applies scope caps and effective ad limits, lists completed A/B tests with their arms, video segments, peer
   benchmarks and the campaign's ad catalog. Scorecards reproduce all 270 metric records in the worked sample plans.
2. **Agent (`agent.py`)**: an LLM tool-calling loop (Gemini). Tools: `sql_query`
   (read-only, as_of-safe), `inspect_creative` (copy + image, or video frames at chosen timestamps, via the model's vision),
   `compare_rates` (two-proportion test), `calc`, `submit_plan`. The model reasons over the question (its traps: decoy
   attributions, city-only matching, peer comparability, pending reports, test cost and timing) and writes the plan.
3. **Verification (`validator.py`)** runs inside `submit_plan`; the agent must fix and resubmit until: scopes are eligible, ads are the
   client's own, caps and ad limits hold, no allocation fails the secondary limit, allocations + unallocated = budget, metric records
   are consistent, comparisons follow the contract, and every `source_id` exists in the retrieved evidence.
4. **Comparisons**: completed A/B tests are reported as `analyzed` using their recorded arm ids and both arms' primary and
   secondary results; no element gets credit unless the test isolates it. When evidence is thin or pending the agent proposes a test
   (arms, varied, held fixed, decision rule, plus cost/fit/deadline when the request gives prices or a date). Unsupported
   spend is left unallocated.
5. **Evaluator (`evaluation/main.py`)** re-derives evidence independently and reviews each case from retrieval to decision:
   process checks from the trace (brief read, evidence retrieved, creative inspected for creative claims), recomputed metrics vs reported,
   eligibility/caps/limit/budget, citation grounding, leftover budget with feasible headroom, date leakage; optional `--judge` adds an LLM
   faithfulness score; `--gold` compares with the worked sample plans. Verdicts: PASS / REVIEW / FAIL.

## Reproducibility, nondeterminism, cost
- Model sampling is nondeterministic, so reruns can differ slightly; traces are cached so the submitted CSV is reproducible from them.
- No answers are hardcoded: no case IDs, labels or sample outputs are used by the agent (sample plans appear only in tests and `--gold`).
- Cost scales with ~6 K tokens of evidence per request plus tool turns; the brief and evidence are sent in the first message so most cases need 1-3 model calls (fits free-tier quotas). See `usage_report.md`.
- If a case yields no validated plan after 3 attempts, `output.csv` gets a safe row (nothing funded, full budget unallocated) and the evaluator marks it.

Model note: the free Gemini tier has a daily limit per model, so the submitted run used several Gemini models (gemini-3.5-flash-lite, gemini-3.1-flash-lite, gemini-2.5-flash-lite). usage_report.md lists each model separately.
Cases that could not be finished within the free limits are written as safe fallback rows (nothing funded, full budget unallocated).