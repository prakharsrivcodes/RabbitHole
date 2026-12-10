import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()

_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL")
MAX_RETRIES = 3


def ask(prompt: str, system_instruction: str | None = None) -> str:
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = _client.models.generate_content(
                model=MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                ),
            )
            return response.text or ""
        except errors.APIError as e:
            if e.code == 503 and attempt < MAX_RETRIES:
                wait = 2**attempt
                print(f"[retry] 503, {wait}s baad dobara ({attempt}/{MAX_RETRIES})")
                time.sleep(wait)
                continue
            raise RuntimeError(f"Gemini API error {e.code}: {e.message}") from e