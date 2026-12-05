import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
mongo = MongoClient(os.getenv("MONGODB_URI"))
docs = list(mongo["GENAI_lab"]["baseline_runs"].find(
    {"run": "2026-11-27T11:34:49", "input_tokens": {"$exists": True}}
))

n = len(docs)
avg_in = sum(d["input_tokens"] for d in docs) / n
avg_out = sum(d["output_tokens"] for d in docs) / n
cost = avg_in * 1 + avg_out * 4  # example prices: 1 unit per input, 4 per output

print("Calls:", n)
print("Average input tokens:", round(avg_in, 1))
print("Average output tokens:", round(avg_out, 1))
print("Cost per call (units):", round(cost, 1))
print("Daily cost for 1,000 calls (units):", round(cost * 1000))