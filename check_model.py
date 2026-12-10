import os

from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)
model_name = os.getenv("GEMINI_MODEL")
print("Model in .env:", repr(model_name))

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
print("Found:", client.models.get(model=model_name).name)