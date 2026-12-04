# Daily Brew – cheaper Brew Buddy (Part B) + "Where is my order?" tool (Part C)

Take-home assignment. **Part B:** I made the Brew Buddy assistant cheaper and measured it against the given
baseline on 15 test questions. **Part C:** a small web tool that helps the support team answer
"Where is my order?" messages.

Video walkthrough:https://www.loom.com/share/3d9e0cefa6fa48c1ae3861b71754edc5

## Results (Part B)

**About 77% cheaper (₹18.88 → ₹4.30 per 1,000 questions), with 14/15 good answers vs 12/15 for the baseline.**

| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (₹) | Avg latency (s) | Good answers (out of 15) |
| --- | --- | --- | --- | --- | --- |
| Baseline | 1,084 | 86 | 18.88 | 1.85 | 12 |
| Mine | 269 | 48 | 4.30 | 0.88 | 14 |

My version, split by route:

| Route | Questions | Avg input tokens | Avg output tokens | Est. cost per 1,000 (₹) |
| --- | --- | --- | --- | --- |
| Fixed reply (no LLM) | 2 | 0 | 0 | 0.00 |
| Small model (gpt-oss-20b) | 8 | 314 | 49 | 3.36 |
| Big model (gpt-oss-120b) | 5 | 304 | 67 | 7.52 |

**Reading these numbers honestly**
- **Where my version lost:** Q2 (cold brew after opening). The small model said "7 days if refrigerated" but
  left out the 2–6°C temperature from my answer key, so I marked it bad. The baseline got it right.
- **Where the baseline lost:** Q6 (IPL) offered the support team instead of saying it only helps with Daily
  Brew; Q8 (Hinglish) invented "home-made cold brew lasts 7–10 days", which is not in the knowledge base;
  Q13 (cancel) never said cancelling is only possible before shipping.
- **Latency is not a clean win.** The baseline average includes two answers slowed by the free tier's rate
  limit (7.6 s and 8.6 s). The median is 0.63 s for the baseline and 0.82 s for mine. My lower average comes
  mostly from the two fixed replies (0 s). On a paid plan without rate limits I would expect similar speed for
  questions that go to the LLM.
- Every verdict, with a one-line reason, is in `eval/scores.csv`.

Prices: Groq, `openai/gpt-oss-120b` $0.15 / $0.60 and `openai/gpt-oss-20b` $0.075 / $0.30 per 1M input / output
tokens, checked 3 Dec 2026. Exchange rate ₹88 = $1.

## Run it in under 5 minutes

You need Python 3.10+ and a free Groq API key (console.groq.com).

```
git clone <this repo>
cd daily_brew_assignment
pip install -r requirements.txt
copy .env.example .env          (Mac/Linux: cp .env.example .env) then put your key in .env
```

**Part B**
```
python baseline.py              # old version  -> results_baseline.json
python brewbuddy.py --check     # shows how each question is routed (free, no API calls)
python brewbuddy.py             # my version   -> results_mine.json
python measure.py               # prints the results table
```

**Part C**
```
python wismo/generate_data.py   # grows the sample to 1,000 orders and ~170 tickets
python wismo/build_db.py        # loads them into SQLite (wismo/wismo.db)
python wismo/app.py             # open http://127.0.0.1:5000
```

## What I changed and why (Part B)

The baseline sends all 17 knowledge-base facts to the big model for every question. My version
(`brewbuddy.py`) checks each question in this order:

1. **Skip the LLM for order questions.** "Where is my order" and "cancel my order" always need the same answer:
   ask for the order number and hand over to support. A regex catches them and returns a fixed reply. Cost ₹0.
2. **Retrieval (BM25).** Only the 3 best-matching facts are sent instead of all 17. I chose BM25 over
   embeddings because the knowledge base is small and keyword-heavy ("cold brew", "caffeine", "BREW15"): BM25
   costs nothing, needs no extra API call, and I can explain every match. A small Hinglish word map
   ("kitne din chalega" → "how many days last") makes Hinglish questions match too.
3. **Model routing.** Easy questions go to the small model. Medical questions, angry customers, and questions
   where no fact matches well (BM25 score below 2.0) go to the big model. I pay more on risky questions on purpose.
4. **Safety rules in retrieval.** Medical questions always get kb-003 (the "consult your doctor" rule). Angry
   customers always get kb-017 (the support contact).
5. **Cache (optional).** `python brewbuddy.py --cache` saves answers in `cache.json`. It is **off** in the
   measured run, so it does not make the numbers look better than they are.

Why these together: cost = tokens × price. Retrieval cuts the tokens, routing cuts the price, and fixed replies
cut both to zero. They multiply, so combining them beats any single one.

## How I measured

- Both versions answered the same 15 questions (`eval/questions.txt`). I wrote the questions and the answer
  key (`eval/expected.md`) **before** building my version and committed them first.
- Token counts come from Groq's API response (`usage`), never estimated.
- **Cost formula:** cost per question (₹) = (input tokens × input price + output tokens × output price)
  ÷ 1,000,000 × 88. Cost per 1,000 questions = average cost per question × 1,000. Fixed replies count as ₹0.
- **Good answers:** I marked each of the 30 answers by hand, 1 or 0, with a reason (`eval/scores.csv`).
  An answer is good only if it has every required fact, invents nothing, gives no medical advice and has a
  suitable tone.
- temperature = 0 and the same answer-length limit for both versions.
- gpt-oss models "think" before answering. Those thinking tokens are billed as output tokens and are included
  in the numbers. I used `reasoning_effort="low"` for both versions.
- **Limits of this test:** it is a single run of 15 questions, so it shows the direction, not a precise
  number. Latency includes some waiting caused by the free tier's rate limit, mostly in the baseline. The
  BM25 cut-off of 2.0 was chosen by looking at these same 15 questions.
- **Starter code:** the only change to the given `baseline.py` (besides plugging in `call_llm`) is
  `encoding="utf-8"` in `json.dump`. Without it, Windows can crash when an answer contains ₹.

## Part C: "Where is my order?" tool

![Search](docs/search.png)

- **Search:** by phone number (with or without +91), order ID or AWB. Shows all of that customer's orders,
  newest first.
- **Open tickets:** each open ticket shows the customer's latest order and a suggested reply based on its
  status (packed / shipped / delivered / returned). The reply is in an editable box with a "Copy reply" button,
  so support can change it before pasting into WhatsApp or email.
- **Flags:** orders shipped more than 7 days ago and still not delivered (highlighted in red everywhere), and
  customers with more than 1 open ticket.

Decisions:
- **No ship date in the data.** Orders ship 1–2 days after ordering, so I assume ~1 day: "shipped more than
  7 days ago" = placed more than 8 days ago and still `shipped`. A real system would use the courier's pickup time.
- **Latest order before the ticket.** The suggested reply uses the latest order placed *before* the ticket, so
  an order placed after the complaint does not change the reply.
- **Fixed "today" (28 Nov 2026)** so the data and flags are the same on every machine.
- **Realistic data:** fixed random seed, about 400 customers for 1,000 orders, packed orders have no courier
  or AWB (like the sample), unique AWBs, and order age matches status.
- **Safe HTML:** pages use Jinja templates, which escape customer-typed text in ticket messages.

### If we had 1 lakh orders, would search still be fast?

Yes. Each search uses a database index instead of reading every row. An index works like the index at the back
of a book: it jumps straight to the right rows. SQLite indexes are B-trees, so finding a phone number among
100,000 orders takes about 17 steps (log₂ 100,000) instead of 100,000.

- `order_id` is the primary key, so it is indexed automatically.
- `(customer_phone, created_at DESC)` finds a customer's orders already sorted newest first, so no sorting step.
- `awb` has its own index.
- A partial index on shipped orders keeps the "stuck" flag fast.

Measured with `python wismo/bench_100k.py` on 100,000 orders: **about 3.3 ms per search without the index and
about 0.004 ms with it**. `EXPLAIN QUERY PLAN` confirms the search uses `idx_orders_phone_created`. At millions
of orders and many agents at once, I would move to PostgreSQL with the same indexes.

## Bonus: launching in Dubai

I would split the knowledge base into **shared facts** (brewing, storage, caffeine, the health rule) and
**market facts** (prices, delivery times, offers, support hours), and pick the market with one setting.
`kb/shared/` stays as one copy; `kb/markets/in/` and `kb/markets/ae/` hold only what differs (₹ vs AED, 3–7 day
vs 1–2 day delivery, different offers). A small `locales/ae.yaml` file would list the folders to load, the
currency, the languages (English and Arabic), and the fixed replies in both languages. The code would only
change in two places: load facts from the market's folders, and add "reply in the customer's language, quote
prices in AED" to the prompt. BM25 with English words will not match Arabic questions, so for Dubai I would add
an Arabic tokenizer or switch retrieval to multilingual embeddings, and add Arabic and AED questions to the
test set before launch.

## What I would do next with another week

- A bigger test set (50+ questions, ideally from real support chats) and an LLM-as-judge to score it
  automatically, checked against my hand scores.
- A "semantic" cache that also matches reworded questions, with an expiry time so old offers are not repeated.
- Replace the regex routing with a small intent classifier and log questions that get routed wrongly.
- Connect Brew Buddy's order handover to the Part C tool, so it can answer "where is my order" with the real status.
- Run each version several times and report averages, to remove rate-limit noise from latency.
