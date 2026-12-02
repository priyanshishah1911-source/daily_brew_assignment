# AI_NOTES

## Where the AI was wrong or sub-optimal

### 1. Outdated model name
- What it did: the AI suggested `llama-3.3-70b-versatile`, a model Groq no longer serves.
- How I noticed: my first test call failed with "404 model_not_found".
- Fix: I wrote list_models.py to get the real model list from the Groq API and chose models from it.
  Lesson: check model names against the provider, not the AI's memory.

### 2. Retrying errors that can never succeed
- What it did: call_llm retried on every error, so a wrong model name was retried 3 times with 5-second waits.
- How I noticed: the output showed "Retrying after error" twice for the same 404.
- Fix: retry only on rate-limit, connection and server errors.

### 3. Reasoning tokens were not considered
- What it did: the first llm.py used max_tokens=300, written for a normal chat model.
- How I noticed: the available models (gpt-oss) are reasoning models; their hidden thinking
  counts toward max_tokens and is billed as output tokens.
- Fix: set reasoning_effort="low", include_reasoning=False, and raised the limit to 1024.