# show_answers.py: puts every question, the expected answer, and both bots' answers side by side.
import json

base = json.load(open("results_baseline.json", encoding="utf-8"))
mine = json.load(open("results_mine.json", encoding="utf-8"))
key_text = open("eval/expected.md", encoding="utf-8").read().split("## Answer key")[1]
expected = [line.split(". ", 1)[1].strip() for line in key_text.splitlines() if line[:1].isdigit()]

with open("review.txt", "w", encoding="utf-8") as out:
    for i, (b, m, e) in enumerate(zip(base, mine, expected), start=1):
        out.write("=" * 80 + "\n")
        out.write(f"Q{i}: {b['question']}\n")
        out.write(f"EXPECTED: {e}\n\n")
        out.write(f"BASELINE:\n{b['answer']}\n\n")
        out.write(f"MINE ({m['route']}):\n{m['answer']}\n\n")
print("Open review.txt")