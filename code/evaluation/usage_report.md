# Token usage and cost

Run: the full-dataset run that produced the submitted output.csv (from code/traces).

Provider: Google Gemini (free tier by default, so cost is 0 unless prices are set). Cost is an ESTIMATE from the per-million-token rates in config.py (input $0.0, output $0.0; cache reads 0.1x and cache writes 1.25x input). Update ORCH_PRICE_IN/OUT for current prices.

| model | requests | model calls | input | cache read | cache write | output | total tokens | est. cost USD |
|---|---|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | 150 | 499 | 2391848 | 2423335 | 0 | 197354 | 5012537 | 0.00 |
| gemini-3.1-flash-lite | 155 | 485 | 2138097 | 2623042 | 0 | 161219 | 4922358 | 0.00 |

Totals: 984 model calls, 4529945 input, 5046377 cache-read, 0 cache-write, 358573 output tokens = 9934895 tokens.
Requests in the run: 500. Average per request: 19870 tokens, 2.0 model calls, estimated $0.0000. Estimated total cost: $0.00.
