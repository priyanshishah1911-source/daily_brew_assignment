# llm.py: sends a question to the AI and returns the answer plus token counts.
import os
import time
from dotenv import load_dotenv
from groq import Groq, RateLimitError, APIConnectionError, InternalServerError
from config import BIG_MODEL

load_dotenv()                                        # reads your key from .env
client = Groq(api_key=os.environ["GROQ_API_KEY"])

def call_llm(system, user, model=BIG_MODEL, max_tokens=1024):
    """Returns (answer_text, input_tokens, output_tokens)."""
    for attempt in range(5):                         # try up to 5 times
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system},   # the instructions
                    {"role": "user", "content": user},       # the customer's question
                ],
                temperature=0,                       # more repeatable answers
                max_completion_tokens=max_tokens,    # room for thinking + answer
                reasoning_effort="low",              # think briefly = fewer paid tokens
                include_reasoning=False,             # give us only the final answer
            )
            answer = response.choices[0].message.content
            usage = response.usage                   # real token counts from Groq
            return answer, usage.prompt_tokens, usage.completion_tokens
        except (RateLimitError, APIConnectionError, InternalServerError) as error:
            if attempt == 4:
                raise                                # failed 5 times: show the error
            print("Busy, waiting 20 seconds... (", type(error).__name__, ")")
            time.sleep(20)