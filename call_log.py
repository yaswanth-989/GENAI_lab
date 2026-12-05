import os
from datetime import datetime
from dotenv import load_dotenv
from pymongo import MongoClient
from llm_client import ask_gemini, LLMResponse

load_dotenv()
mongo = MongoClient(os.getenv("MONGODB_URI"))
logs = mongo["GENAI_lab"]["llm_calls"]

def save_call(question: str, result: LLMResponse) -> None:
    logs.insert_one({
        "time": datetime.now().isoformat(timespec="seconds"),
        "question": question,
        "answer": result.text,
        "input_tokens": result.input_tokens,
        "output_tokens": result.output_tokens,
        "seconds": round(result.latency_seconds, 2),
        "cost": result.input_tokens * 1 + result.output_tokens * 4,
    })

if __name__ == "__main__":
    question = "In one sentence, what is a token?"
    result = ask_gemini(question)
    save_call(question, result)
    print("Saved:", result.text)