import os

from dotenv import dotenv_values

env_key = dotenv_values(".env").get("GEMINI_API_KEY")
system_key = os.environ.get("GEMINI_API_KEY")


def info(label, key):
    if not key:
        print(label, "-> NOT SET")
        return
    print(
        label,
        "-> length:", len(key),
        "| starts with AIza:", key.startswith("AIza"),
        "| has space or quote:", any(c in key for c in " \"'"),
    )


info(".env file", env_key)
info("system env", system_key)
print("Same key:", env_key == system_key)