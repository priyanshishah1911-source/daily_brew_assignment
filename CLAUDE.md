# Daily Brew – project notes for the AI assistant

## What this project is
1. Part B: make the "Brew Buddy" coffee chatbot cheaper without worse answers, and measure it.
2. Part C: a small website for the support team to look up orders.

## How to run
pip install -r requirements.txt
Copy .env.example to .env and add GROQ_API_KEY
python baseline.py     (old expensive version)
python brewbuddy.py    (my cheaper version)
python measure.py      (prints the results table)

## Rules
- All AI calls go through llm.py.
- Token counts must come from the API response, never guessed.
- Do not change the logic of baseline.py, only fill in call_llm.
- Do not change the test questions to make results look better.
- Never upload .env.
- Keep it simple: no LangChain, no vector databases.
- Never give medical advice in any reply.