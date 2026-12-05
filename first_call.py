import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

for attempt in range(3):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="In one sentence, what is a token in an LLM?",
        )
        print(response.text)
        print("Input tokens:", response.usage_metadata.prompt_token_count)
        print("Output tokens:", response.usage_metadata.candidates_token_count)
        break
    except Exception as e:
        print(f"Attempt {attempt + 1} failed: {e}")
        time.sleep(15)