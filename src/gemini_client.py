from google import genai
from src.config import GEMINI_API_KEY, GEMINI_MODEL


client = genai.Client(api_key=GEMINI_API_KEY)


def generate_response(prompt):
    response = client.interactions.create(
        model=GEMINI_MODEL,
        input=prompt
    )

    return response.output_text
