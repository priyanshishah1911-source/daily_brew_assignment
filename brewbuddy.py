# brewbuddy.py: the cheaper Brew Buddy. Same facts, same call_llm, fewer and cheaper tokens.
import glob, json, os, re, sys, time
import yaml
from rank_bm25 import BM25Okapi
from llm import call_llm
from config import BIG_MODEL, SMALL_MODEL

# ---------- Trick 2: find the 3 best-matching facts ----------

# BM25 only understands English words, so we translate common Hinglish words first.
HINGLISH = {"kitne": "how many", "kitna": "how much", "din": "days", "chalega": "last",
            "mein": "in", "kab": "when", "aayega": "arrive", "kahan": "where",
            "kaise": "how", "banaye": "make", "rakhe": "store", "peena": "drink"}

# Very common words that don't help matching.
STOP = set("a an the is it to of for my i do does how what can in on and or your you me be hai".split())

def tokenize(text):
    """Turn a sentence into a list of useful lowercase words."""
    words = []
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        for t in HINGLISH.get(w, w).split():
            if len(t) > 3 and t.endswith("s"):   # days -> day, lasts -> last
                t = t[:-1]
            if t not in STOP:
                words.append(t)
    return words

def load_facts():
    facts = []
    for path in sorted(glob.glob("kb/*.yaml")):
        with open(path, encoding="utf-8") as f:
            facts.append(yaml.safe_load(f))
    return facts

FACTS = load_facts()
FACT_BY_ID = {f["id"]: f for f in FACTS}
BM25 = BM25Okapi([tokenize(f["topic"] + " " + f["text"]) for f in FACTS])
MIN_SCORE = 2.0   # below this, no fact really matches; we set this properly after the check

def find_facts(question, k=3):
    scores = BM25.get_scores(tokenize(question))
    best = sorted(range(len(FACTS)), key=lambda i: scores[i], reverse=True)[:k]
    return [FACTS[i] for i in best], float(scores[best[0]])

# ---------- Trick 1: fixed replies, no AI ----------

ORDER_STATUS = re.compile(
    r"where.{0,15}(order|parcel|package)"
    r"|(order|parcel|package|delivery).{0,25}(not|n't|never).{0,10}(arriv|come|deliver|receiv)"
    r"|\btrack\b|order status|kab aayega|order kahan", re.I)
ORDER_CHANGE = re.compile(r"\bcancel\w*|change (my )?address", re.I)

FIXED_REPLIES = {
    "order_status": ("Sorry your order is taking a while! Orders ship in 1–2 business days and "
                     "delivery takes 3–7 business days depending on your pin code. Please share your "
                     "order number and I'll connect you to our support team to check the exact status."),
    "order_change": ("Orders can be cancelled or have their address changed only before they ship. "
                     "Please share your order number and I'll hand you over to our support team right away."),
}

# ---------- Trick 3: which questions need the big model ----------

MEDICAL = re.compile(r"\b(pregnan\w*|heart|blood pressure|bp|diabet\w*|medic\w*|doctor|breastfeed\w*)\b", re.I)
ANGRY = re.compile(r"!!|\b(?i:worst|pathetic|useless|third time|fraud|cheat\w*)\b|\b[A-Z]{4,}\b")

SYSTEM = """You are Brew Buddy, Daily Brew coffee's friendly assistant.
Answer ONLY from the facts below, in 2-4 short sentences.
If the facts don't answer the question, say you're not sure and offer to connect the customer to the support team.
Never give medical advice; for health questions, ask them to consult their doctor.
If the customer writes in Hinglish, reply in simple Hinglish.
If the question is not about Daily Brew or coffee, politely say you can only help with Daily Brew.

FACTS:
{facts}"""

def decide(question):
    """Decide how to handle a question WITHOUT calling the AI.
    Returns (route, facts, best_score). Route is order_status, order_change, big or small."""
    for route, pattern in (("order_status", ORDER_STATUS), ("order_change", ORDER_CHANGE)):
        if pattern.search(question):
            return route, [], None
    facts, best_score = find_facts(question)
    medical = bool(MEDICAL.search(question))
    angry = bool(ANGRY.search(question))
    if medical and "kb-003" not in [f["id"] for f in facts]:
        facts = [FACT_BY_ID["kb-003"]] + facts[:2]          # always include the health rule
    if angry and "kb-017" not in [f["id"] for f in facts]:
        facts = facts[:2] + [FACT_BY_ID["kb-017"]]          # angry customers get the support contact
    hard = medical or angry or best_score < MIN_SCORE
    return ("big" if hard else "small"), facts, best_score

# ---------- Trick 4: cache (off by default) ----------

CACHE_FILE = "cache.json"
CACHE = json.load(open(CACHE_FILE, encoding="utf-8")) if os.path.exists(CACHE_FILE) else {}

def simplify(q):
    return " ".join(re.findall(r"[a-z0-9]+", q.lower()))

# ---------- putting it together ----------

def result(question, text, route, model, tok_in, tok_out, start):
    return {"question": question, "answer": text, "route": route, "model": model,
            "input_tokens": tok_in, "output_tokens": tok_out,
            "latency_s": round(time.time() - start, 2)}

def answer(question, use_cache=False):
    start = time.time()
    key = simplify(question)
    if use_cache and key in CACHE:
        return result(question, CACHE[key], "cache", None, 0, 0, start)

    route, facts, _ = decide(question)
    if route in FIXED_REPLIES:
        return result(question, FIXED_REPLIES[route], route, None, 0, 0, start)

    model = BIG_MODEL if route == "big" else SMALL_MODEL
    facts_text = "\n".join(f"- {f['text']}" for f in facts)
    text, tok_in, tok_out = call_llm(SYSTEM.format(facts=facts_text), question, model=model)

    if use_cache:
        CACHE[key] = text
        json.dump(CACHE, open(CACHE_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return result(question, text, route, model, tok_in, tok_out, start)

if __name__ == "__main__":
    questions = [q.strip() for q in open("eval/questions.txt", encoding="utf-8") if q.strip()]

    if "--check" in sys.argv:      # free test: show decisions, no AI calls
        for q in questions:
            route, facts, score = decide(q)
            score_text = "" if score is None else f"{score:.2f}"
            ids = ", ".join(f["id"] for f in facts)
            print(f"{route:13} | score {score_text:>5} | {ids:24} | {q}")
        sys.exit()

    use_cache = "--cache" in sys.argv
    results = [answer(q, use_cache) for q in questions]
    json.dump(results, open("results_mine.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print("done:", len(results), "questions")