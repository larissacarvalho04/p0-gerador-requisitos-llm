import os
from dotenv import load_dotenv


def load_config():
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL") or "gemini-3.5-flash"
    max_output_tokens = os.getenv("GEMINI_MAX_OUTPUT_TOKENS")

    if not api_key or not api_key.strip():
        raise ValueError("GEMINI_API_KEY não foi configurada.")

    if max_output_tokens:
        try:
            max_output_tokens = int(max_output_tokens)
        except ValueError:
            raise ValueError(
                "GEMINI_MAX_OUTPUT_TOKENS deve ser um número inteiro."
            )

        if max_output_tokens <= 0:
            raise ValueError(
                "GEMINI_MAX_OUTPUT_TOKENS deve ser maior que zero."
            )
    else:
        max_output_tokens = None

    return api_key.strip(), model, max_output_tokens
