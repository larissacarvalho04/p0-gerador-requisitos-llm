import httpx
from google import genai
from google.genai import errors

from src.config import load_config


def generate_response(prompt):
    api_key, model = load_config()

    try:
        client = genai.Client(api_key=api_key)

        response = client.interactions.create(
            model=model,
            input=prompt
        )

        return response.output_text

    except httpx.TimeoutException as error:
        raise RuntimeError(
            "A requisição ao Gemini excedeu o tempo limite."
        ) from error

    except httpx.RequestError as error:
        raise RuntimeError(
            "Não foi possível estabelecer comunicação com o Gemini."
        ) from error

    except errors.APIError as error:
        if error.code in (401, 403):
            message = "Credencial inválida ou sem autorização para acessar a API."

        elif error.code == 429:
            message = "Limite de requisições da API atingido. Tente novamente mais tarde."

        elif error.code >= 500:
            message = "O serviço do Gemini está temporariamente indisponível."

        else:
            message = f"A API do Gemini retornou um erro (código {error.code})."

        raise RuntimeError(message) from error
