# Interview notes (simple words)

## The big idea
For each marketing request the agent gets the real numbers (already checked by code), thinks like an analyst, proposes how to split the budget, and a validator rejects anything that breaks the rules. The model reasons; code guards the facts and the limits.

## 1. Why future data cannot leak (evidence.py)
Every database table is only reachable through a view that hides rows dated after the request's as_of date. Raw tables are blocked and only one read-only SELECT is allowed. So even if the model writes its own SQL, it cannot see the future.

## 2. What the validator rejects (validator.py)
- Scopes that are not eligible, or ads that belong to a peer, not the client
- Spend above a scope cap or an ad limit
- Allocations that fail the secondary-metric limit (for example returns above 8%)
- Allocations plus unallocated budget not equal to the request budget
- Citations (source_id) that are not in the evidence the agent retrieved
If any check fails, the errors go back to the model and it must fix and resubmit.

## 3. Weak or pending evidence
A pending result counts as unknown (null), not zero, and cannot prove a limit is met. The agent leaves that money unallocated and proposes a test with a decision rule instead of guessing. Tests are only called "analyzed" when a completed A/B test exists by the cutoff.

## 4. How the evaluator checks the agent (evaluation/main.py)
It recomputes the numbers itself from the database and compares. It checks: brief and evidence were retrieved, limits and caps hold, citations exist, no date after as_of appears in the text, budget adds up. Optional LLM judge scores whether the explanation is supported. It writes one verdict per case.

## 5. Why Gemini and why these choices
- Free key, so I switched the model call to Gemini and kept all logic the same.
- Brief and evidence go in the first message, so most cases need 1 to 3 model calls (fits free daily limits).
- A rate limiter keeps requests per minute under the free limit; on daily quota the run stops cleanly and resumes later.
- Only finished cases are cached; unfinished ones get a safe row (nothing funded, full budget unallocated) so the CSV always has 500 rows.

## 6. Honest limits to mention
- The model choice (a Lite model) is weaker than larger ones; quality is checked by the evaluator, not guaranteed.
- AI wrote most of the code; I should be able to read agent.py, evidence.py and validator.py and explain them.
- No answers are hardcoded; the worked sample plans are used only for checking (--gold) and tests.
