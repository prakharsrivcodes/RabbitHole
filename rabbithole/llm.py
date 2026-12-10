import os

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()

_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL")


def ask(prompt: str, system_instruction: str | None = None) -> str:
    try:
        response = _client.models.generate_content(
            model=MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
            ),
        )
    except errors.APIError as e:
        raise RuntimeError(f"Gemini API error {e.code}: {e.message}") from e
    return response.text or ""