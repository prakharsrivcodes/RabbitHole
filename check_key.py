import os
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY")

if key:
    print("Key load ho gayi")
else:
    print("Key nahi mili")