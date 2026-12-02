from llm import call_llm

answer, tokens_in, tokens_out = call_llm("You are a helpful assistant.", "Say hello in 5 words.")
print("Answer:", answer)
print("Input tokens:", tokens_in, "| Output tokens:", tokens_out)