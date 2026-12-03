# AI_NOTES

I used Claude as my AI assistant for planning and writing code. Full transcripts are in `/ai-logs`.
Below are real cases from those sessions where the AI was wrong or not good enough, and how I caught them.

## Where the AI was wrong or sub-optimal

### 1. Outdated model name
- **What it did:** suggested `llama-3.3-70b-versatile` and `llama-3.1-8b-instant` as the big and small models, from memory.
- **How I noticed:** my first test call (`test_llm.py`) failed with `404 model_not_found`.
- **Fix:** wrote `list_models.py` to ask the Groq API which models my key can use, then chose
  `openai/gpt-oss-120b` (big) and `openai/gpt-oss-20b` (small) from that real list.
- **Lesson:** model names change; check them against the provider, not the AI's memory.

### 2. Stale prices made the cost 3× too high
- **What it did:** when the models changed, `config.py` kept the old Llama prices (0.59 / 0.79 USD per 1M tokens).
- **How I noticed:** the first results table said the baseline costs ₹62.31 per 1,000 questions. I checked one
  row by hand with the real gpt-oss-120b prices: (1,084 × 0.15 + 86 × 0.60) / 1,000,000 × 88 = ₹0.0189 per
  question = about ₹18.85 per 1,000. The script and my hand calculation did not match.
- **Fix:** updated the prices in `config.py` from Groq's pricing page and re-ran `measure.py`.
- **Lesson:** check at least one number of any table by hand before trusting it.

### 3. Angry customer did not get the support contact
- **What it did:** the first version of retrieval picked the top-3 facts by keyword score only. For Q7 (angry
  customer with a leaking bottle) it picked kb-014 (damaged items) but not kb-017 (support contact), even though
  my answer key requires the support contact for angry customers.
- **How I noticed:** I added a free `--check` mode that prints the route and the chosen fact IDs for every
  question without calling the AI, and compared each line with `eval/expected.md`.
- **Fix:** angry questions now always include kb-017, the same way medical questions always include kb-003
  (the health rule).

### Smaller catches
- `call_llm` retried on every error, so a wrong model name was retried 3 times with waits. Now it retries only
  on rate-limit, connection and server errors.
- The first `llm.py` used `max_tokens=300`, written for normal chat models. gpt-oss models "think" first and
  that thinking counts toward the limit, so answers could come back empty. Fixed with `reasoning_effort="low"`,
  `include_reasoning=False` and a 1,024-token limit.
- While editing `decide()` the `return` line was lost, which caused `cannot unpack non-iterable NoneType`.
  Found from the error message and fixed by restoring the full function.

## A decision I made against the AI's suggestion

- **AI suggested:** moving `call_llm` out of `baseline.py` into a separate import and adding a `"model"` field
  to the baseline results.
- **I chose:** to re-read the assignment, which says to *plug a provider into `call_llm`* and *build on the
  starter code, don't throw it away*. I put `call_llm` back inside `baseline.py` (it now calls my shared Groq
  code) and kept the result fields exactly as given.
- **Why:** the baseline is the reference point for every number in my table. The closer it stays to the
  starter code, the more trustworthy the comparison. The only change I kept is `encoding="utf-8"` in the
  `json.dump` line, because the original crashes on Windows when an answer contains ₹.
