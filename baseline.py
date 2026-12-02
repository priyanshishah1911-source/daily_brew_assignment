# baseline.py: the naive version. Sends the WHOLE knowledge base every time.
import glob, time, json
import llm   # my shared Groq connection (llm.py)

def load_kb():
    text = ""
    for path in sorted(glob.glob("kb/*")):
        text += open(path, encoding="utf-8").read() + "\n"
    return text

SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you
are not sure and offer to connect the customer to the support team.
Never give medical advice.

KNOWLEDGE BASE:
{kb}
"""

def call_llm(system, user):
    """Plugged in: Groq, big model (openai/gpt-oss-120b), via llm.py.
    Returns (answer_text, input_tokens, output_tokens) using Groq's real token usage."""
    return llm.call_llm(system, user)

def answer(question):
    kb = load_kb()
    start = time.time()
    text, tok_in, tok_out = call_llm(SYSTEM_PROMPT.format(kb=kb), question)
    return {"question": question, "answer": text,
            "input_tokens": tok_in, "output_tokens": tok_out,
            "latency_s": round(time.time() - start, 2)}

if __name__ == "__main__":
    questions = [q.strip() for q in open("eval/questions.txt", encoding="utf-8")
                 if q.strip()]
    results = [answer(q) for q in questions]
    # Changed from the starter: added encoding="utf-8" so ₹ and Hindi text don't crash on Windows
    json.dump(results, open("results_baseline.json", "w", encoding="utf-8"), indent=2,
              ensure_ascii=False)
    print("done:", len(results), "questions")