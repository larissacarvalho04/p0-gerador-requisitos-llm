import httpx
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from google.genai import interactions

from src.gemini_client import generate_response


class FakeAPIError(Exception):
    def __init__(self, code):
        self.code = code


class TestGenerateResponse(unittest.TestCase):

    @patch("src.gemini_client.genai.Client")
    @patch(
        "src.gemini_client.load_config",
        return_value=("fake-key", "gemini-3.5-flash", None)
    )
    def test_generates_response_with_default_config(
        self,
        mock_load_config,
        mock_client_class
    ):
        mock_client = mock_client_class.return_value

        mock_client.interactions.create.return_value = SimpleNamespace(
            status="completed",
            output_text="  Requisitos identificados.  "
        )

        result = generate_response("Descrição do projeto")

        self.assertEqual(result, "Requisitos identificados.")

        mock_client.interactions.create.assert_called_once_with(
            model="gemini-3.5-flash",
            input="Descrição do projeto"
        )

    @patch("src.gemini_client.genai.Client")
    @patch(
        "src.gemini_client.load_config",
        return_value=("fake-key", "gemini-3.5-flash", 8192)
    )
    def test_generates_response_with_custom_max_output_tokens(
        self,
        mock_load_config,
        mock_client_class
    ):
        mock_client = mock_client_class.return_value

        mock_client.interactions.create.return_value = SimpleNamespace(
            status="completed",
            output_text="Requisitos identificados."
        )

        generate_response("Descrição do projeto")

        call_kwargs = mock_client.interactions.create.call_args.kwargs

        self.assertIsInstance(
            call_kwargs["generation_config"],
            interactions.GenerationConfig
        )

        self.assertEqual(
            call_kwargs["generation_config"].max_output_tokens,
            8192
        )

    @patch("src.gemini_client.genai.Client")
    @patch(
        "src.gemini_client.load_config",
        return_value=("fake-key", "gemini-3.5-flash", None)
    )
    def test_rejects_incomplete_response(
        self,
        mock_load_config,
        mock_client_class
    ):
        mock_client = mock_client_class.return_value

        mock_client.interactions.create.return_value = SimpleNamespace(
            status="incomplete",
            output_text="Resposta parcial."
        )

        with self.assertRaisesRegex(
            RuntimeError,
            "A geração foi interrompida"
        ):
            generate_response("Descrição do projeto")

    @patch("src.gemini_client.genai.Client")
    @patch(
        "src.gemini_client.load_config",
        return_value=("fake-key", "gemini-3.5-flash", None)
    )
    def test_rejects_empty_response(
        self,
        mock_load_config,
        mock_client_class
    ):
        mock_client = mock_client_class.return_value

        mock_client.interactions.create.return_value = SimpleNamespace(
            status="completed",
            output_text="   "
        )

        with self.assertRaisesRegex(
            RuntimeError,
            "resposta válida"
        ):
            generate_response("Descrição do projeto")

    @patch("src.gemini_client.genai.Client")
    @patch(
        "src.gemini_client.load_config",
        return_value=("fake-key", "gemini-3.5-flash", None)
    )
    def test_handles_authentication_errors(
        self,
        mock_load_config,
        mock_client_class
    ):
        mock_client = mock_client_class.return_value

        for code in (401, 403):
            with self.subTest(code=code):
                mock_client.interactions.create.side_effect = FakeAPIError(code)

                with patch("src.gemini_client.errors.APIError", FakeAPIError):
                    with self.assertRaisesRegex(
                        RuntimeError,
                        "Credencial inválida"
                    ):
                        generate_response("Descrição do projeto")

    @patch("src.gemini_client.genai.Client")
    @patch(
        "src.gemini_client.load_config",
        return_value=("fake-key", "gemini-3.5-flash", None)
    )
    def test_handles_rate_limit_error(
        self,
        mock_load_config,
        mock_client_class
    ):
        mock_client = mock_client_class.return_value
        mock_client.interactions.create.side_effect = FakeAPIError(429)

        with patch("src.gemini_client.errors.APIError", FakeAPIError):
            with self.assertRaisesRegex(
                RuntimeError,
                "Limite de requisições"
            ):
                generate_response("Descrição do projeto")

    @patch("src.gemini_client.genai.Client")
    @patch(
        "src.gemini_client.load_config",
        return_value=("fake-key", "gemini-3.5-flash", None)
    )
    def test_handles_service_unavailable_error(
        self,
        mock_load_config,
        mock_client_class
    ):
        mock_client = mock_client_class.return_value
        mock_client.interactions.create.side_effect = FakeAPIError(503)

        with patch("src.gemini_client.errors.APIError", FakeAPIError):
            with self.assertRaisesRegex(
                RuntimeError,
                "temporariamente indisponível"
            ):
                generate_response("Descrição do projeto")

    @patch("src.gemini_client.genai.Client")
    @patch(
        "src.gemini_client.load_config",
        return_value=("fake-key", "gemini-3.5-flash", None)
    )
    def test_handles_connection_error(
        self,
        mock_load_config,
        mock_client_class
    ):
        mock_client = mock_client_class.return_value
        request = httpx.Request("GET", "https://example.com")

        mock_client.interactions.create.side_effect = httpx.RequestError(
            "Connection failed",
            request=request
        )

        with self.assertRaisesRegex(
            RuntimeError,
            "Não foi possível estabelecer comunicação"
        ):
            generate_response("Descrição do projeto")

    @patch("src.gemini_client.genai.Client")
    @patch(
        "src.gemini_client.load_config",
        return_value=("fake-key", "gemini-3.5-flash", None)
    )
    def test_handles_timeout_error(
        self,
        mock_load_config,
        mock_client_class
    ):
        mock_client = mock_client_class.return_value
        request = httpx.Request("GET", "https://example.com")

        mock_client.interactions.create.side_effect = httpx.TimeoutException(
            "Request timed out",
            request=request
        )

        with self.assertRaisesRegex(
            RuntimeError,
            "excedeu o tempo limite"
        ):
            generate_response("Descrição do projeto")

    @patch("src.gemini_client.genai.Client")
    @patch(
        "src.gemini_client.load_config",
        return_value=("fake-key", "gemini-3.5-flash", None)
    )
    def test_rejects_failed_response(
        self,
        mock_load_config,
        mock_client_class
    ):
        mock_client = mock_client_class.return_value

        mock_client.interactions.create.return_value = SimpleNamespace(
            status="failed",
            output_text=""
        )

        with self.assertRaisesRegex(
            RuntimeError,
            "não conseguiu concluir"
        ):
            generate_response("Descrição do projeto")

    @patch("src.gemini_client.genai.Client")
    @patch(
        "src.gemini_client.load_config",
        return_value=("fake-key", "gemini-3.5-flash", None)
    )
    def test_rejects_cancelled_response(
        self,
        mock_load_config,
        mock_client_class
    ):
        mock_client = mock_client_class.return_value

        mock_client.interactions.create.return_value = SimpleNamespace(
            status="cancelled",
            output_text=""
        )

        with self.assertRaisesRegex(
            RuntimeError,
            "A geração foi cancelada"
        ):
            generate_response("Descrição do projeto")


if __name__ == "__main__":
    unittest.main()