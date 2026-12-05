import logging

import httpx
from google import genai
from google.genai import errors, interactions

from src.config import load_config


logger = logging.getLogger(__name__)


def generate_response(prompt):
    api_key, model, max_output_tokens = load_config()

    logger.info("Iniciando solicitação ao Gemini.")

    try:
        client = genai.Client(api_key=api_key)

        request_config = {}

        if max_output_tokens is not None:
            request_config["generation_config"] = interactions.GenerationConfig(
                max_output_tokens=max_output_tokens
            )

        response = client.interactions.create(
            model=model,
            input=prompt,
            **request_config
        )

        if response.status != "completed":
            logger.warning(
                "Interação com Gemini não concluída (status: %s).",
                response.status
            )

            if response.status == "incomplete":
                message = "A geração foi interrompida antes de ser concluída."

            elif response.status == "failed":
                message = "O Gemini não conseguiu concluir a geração."

            elif response.status == "cancelled":
                message = "A geração foi cancelada."

            else:
                message = (
                    f"A interação com o Gemini não foi concluída "
                    f"(status: {response.status})."
                )

            raise RuntimeError(message)

        if not isinstance(response.output_text, str) or not response.output_text.strip():
            logger.warning("O Gemini retornou uma resposta inválida.")
            raise RuntimeError("O Gemini não retornou uma resposta válida.")

        logger.info("Solicitação ao Gemini concluída com sucesso.")

        return response.output_text.strip()

    except httpx.TimeoutException as error:
        logger.warning("Tempo limite de comunicação com o Gemini excedido.")
        raise RuntimeError(
            "A requisição ao Gemini excedeu o tempo limite."
        ) from error

    except httpx.RequestError as error:
        logger.warning("Falha de comunicação com o Gemini.")
        raise RuntimeError(
            "Não foi possível estabelecer comunicação com o Gemini."
        ) from error

    except errors.APIError as error:
        logger.error(
            "A API do Gemini retornou um erro (código %s).",
            error.code
        )

        if error.code in (401, 403):
            message = "Credencial inválida ou sem autorização para acessar a API."

        elif error.code == 429:
            message = "Limite de requisições da API atingido. Tente novamente mais tarde."

        elif error.code >= 500:
            message = "O serviço do Gemini está temporariamente indisponível."

        else:
            message = f"A API do Gemini retornou um erro (código {error.code})."

        raise RuntimeError(message) from error