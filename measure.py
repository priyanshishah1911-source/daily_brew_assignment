# measure.py: builds the README results table from the two result files and the hand scores.
#
# Cost of one question (₹) = (input_tokens x input_price + output_tokens x output_price) / 1,000,000 x USD_TO_INR
# Cost per 1,000 questions = average cost per question x 1,000
# Prices are USD per 1M tokens from config.py. Fixed replies (no LLM call) cost ₹0 and still count.
import csv
import json
import statistics
from collections import defaultdict

from config import BIG_MODEL, PRICES, USD_TO_INR


def cost_inr(row):
    model = row.get("model", BIG_MODEL)   # baseline rows store no model: the baseline always uses the big one
    if model is None:                     # fixed reply or cache hit: no AI call
        return 0.0
    price_in, price_out = PRICES[model]
    return (row["input_tokens"] * price_in + row["output_tokens"] * price_out) / 1_000_000 * USD_TO_INR


def good_answers(version):
    with open("eval/scores.csv", encoding="utf-8") as f:
        return sum(1 for r in csv.DictReader(f) if r["version"] == version and r["good"].strip() == "1")


def line(name, rows, good="-"):
    avg_in = statistics.mean(r["input_tokens"] for r in rows)
    avg_out = statistics.mean(r["output_tokens"] for r in rows)
    per_1000 = statistics.mean(cost_inr(r) for r in rows) * 1000
    latency = statistics.mean(r["latency_s"] for r in rows)
    return f"| {name} | {len(rows)} | {avg_in:.0f} | {avg_out:.0f} | {per_1000:.2f} | {latency:.2f} | {good} |"


header = ("| Version | Questions | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (₹) "
          "| Avg latency (s) | Good answers |\n| --- | --- | --- | --- | --- | --- | --- |")

baseline = json.load(open("results_baseline.json", encoding="utf-8"))
mine = json.load(open("results_mine.json", encoding="utf-8"))

print("## Main table\n")
print(header)
print(line("Baseline", baseline, f"{good_answers('baseline')} / 15"))
print(line("Mine", mine, f"{good_answers('mine')} / 15"))

print("\n## My version, split by route\n")
print(header)
by_route = defaultdict(list)
for row in mine:
    by_route[row["route"]].append(row)
for route, rows in sorted(by_route.items()):
    print(line(route, rows))
