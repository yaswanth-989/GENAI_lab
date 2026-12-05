import json
import os
import re
import time
from datetime import datetime
from dotenv import load_dotenv
from pymongo import MongoClient
from llm_client import ask_gemini

load_dotenv()
mongo = MongoClient(os.getenv("MONGODB_URI"))
runs = mongo["GENAI_lab"]["baseline_runs"]

DECLINE_PHRASES = [
    "does not", "doesn't", "do not", "don't", "cannot", "can't",
    "not covered", "no mention", "not mention", "no information",
    "not in the course", "not provided", "not specified", "not stated",
    "isn't", "unable",
]

def words(text):
    return set(re.findall(r"[a-z]+", text.lower()))

def answer_score(expected, reply):
    key_words = {w for w in words(expected) if len(w) > 3}
    if not key_words:
        return 0.0
    return len(key_words & words(reply)) / len(key_words)

def declines(reply):
    text = reply.lower()
    return any(phrase in text for phrase in DECLINE_PHRASES)

with open("golden_set.json", encoding="utf-8") as f:
    golden = json.load(f)

run_id = datetime.now().isoformat(timespec="seconds")
passed = 0

for item in golden:
    try:
        result = ask_gemini(item["question"])
    except Exception as e:
        print(f"{item['id']} ERROR: {e}")
        runs.insert_one({"run": run_id, "id": item["id"], "error": str(e)})
        continue

    if item["behaviour"] == "decline":
        score = None
        ok = declines(result.text)
    else:
        score = round(answer_score(item["expected"], result.text), 2)
        ok = score >= 0.5

    passed += ok
    runs.insert_one({
        "run": run_id,
        "id": item["id"],
        "question": item["question"],
        "expected": item["expected"],
        "behaviour": item["behaviour"],
        "answer": result.text,
        "score": score,
        "passed": ok,
        "input_tokens": result.input_tokens,
        "output_tokens": result.output_tokens,
        "seconds": round(result.latency_seconds, 2),
    })
    print(f"{item['id']} {'PASS' if ok else 'FAIL'} | score {score} | {result.input_tokens}+{result.output_tokens} tokens")
    time.sleep(4)

print(f"Score: {passed}/{len(golden)} (run {run_id})")