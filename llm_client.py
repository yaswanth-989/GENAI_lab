from dataclasses import dataclass

@dataclass
class LLMResponse:
    text: str
    input_tokens: int
    output_tokens: int
    latency_seconds: float
import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()
_gemini = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def ask_gemini(question: str) -> LLMResponse:
    start = time.time()
    response = _gemini.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
    )
    return LLMResponse(
        text=response.text,
        input_tokens=response.usage_metadata.prompt_token_count,
        output_tokens=response.usage_metadata.candidates_token_count,
        latency_seconds=time.time() - start,
    )
if __name__ == "__main__":
    result = ask_gemini("In one sentence, what is a token?")
    print(result.text)
    print("Input:", result.input_tokens, "Output:", result.output_tokens)
    print("Seconds:", round(result.latency_seconds, 2))