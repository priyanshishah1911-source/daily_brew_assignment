# AI session logs

Tool: Claude (chat). I'm new to LLM cost optimization, so I asked Claude to guide me step by step
and explain each part in simple language. I ran every step on my own machine and reported the
real output and errors back.

## Where to look
- Model name failed with 404 → I pasted the error; we listed the real models from the Groq API.
- Secret-key push blocked by GitHub → fixed .env vs .env.example.
- I checked baseline.py against the assignment and asked to keep it close to the starter code
  (my decision against the AI, see AI_NOTES.md).
- `--check` routing review → found the angry customer was missing the support contact.
- Cost table showed ₹62.31 → checked by hand, found stale prices in config.py.

## Honest note
Claude wrote most of the code. My role was running it, testing it, checking results against the
assignment and my answer key, and reporting problems. Everything is explained in AI_NOTES.md.