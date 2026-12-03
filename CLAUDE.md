# Daily Brew – project notes for the AI assistant

## What this project is
Take-home assignment for a made-up coffee brand, Daily Brew.
1. Part B: make the "Brew Buddy" chatbot cheaper without worse answers, and measure it honestly.
2. Part C: a small "Where is my order?" web tool for the support team (folder `wismo/`).

## Structure
- `kb/` – 17 knowledge-base facts, one YAML file each (`make_kb.py` creates them)
- `llm.py` – the only place that calls the Groq API; returns (text, input_tokens, output_tokens)
- `config.py` – model names, prices (USD per 1M tokens), USD→INR rate
- `baseline.py` – the given starter code; only `call_llm` was plugged in
- `brewbuddy.py` – my cheaper version: fixed replies → BM25 top-3 facts → small/big model routing → optional cache
- `measure.py` – prints the results table from `results_*.json` and `eval/scores.csv`
- `eval/` – `questions.txt` (15 questions), `expected.md` (answer key), `scores.csv` (hand scores)
- `wismo/` – Part C: `generate_data.py`, `build_db.py`, `app.py` (Flask + SQLite), `bench_100k.py`

## How to run
pip install -r requirements.txt
copy .env.example to .env and add GROQ_API_KEY
python baseline.py            -> results_baseline.json
python brewbuddy.py --check   -> shows routing decisions, no API calls
python brewbuddy.py           -> results_mine.json
python measure.py             -> results table
python wismo/generate_data.py && python wismo/build_db.py && python wismo/app.py

## Rules
- All LLM calls go through llm.py. Token counts come ONLY from the API usage field, never estimated.
- Prices live only in config.py. Check them against the provider's pricing page, not memory.
- Model names must come from the provider's model list (see list_models.py), not memory.
- Do not change baseline.py logic (prompt, KB loading). Only call_llm is plugged in.
- Do not edit eval/questions.txt or eval/expected.md to make results look better.
- The measured run of brewbuddy.py keeps the cache OFF.
- Never commit .env, cache.json or *.db.
- Keep it simple: no LangChain, no vector databases, no new dependencies without asking.
- Never give medical advice in any prompt or fixed reply.
- HTML must be rendered with Jinja templates (auto-escaping), never built with f-strings.
