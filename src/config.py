import os
from dotenv import load_dotenv


def load_config():
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL") or "gemini-3.5-flash"

    if not api_key or not api_key.strip():
        raise ValueError("GEMINI_API_KEY não foi configurada.")

    return api_key.strip(), model
