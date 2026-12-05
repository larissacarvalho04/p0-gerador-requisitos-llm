import os
import unittest
from unittest.mock import patch

from src.config import load_config


class TestLoadConfig(unittest.TestCase):

    def test_loads_default_config(self):
        with patch("src.config.load_dotenv"), patch.dict(
            os.environ,
            {"GEMINI_API_KEY": "test-key"},
            clear=True
        ):
            api_key, model, max_output_tokens = load_config()

        self.assertEqual(api_key, "test-key")
        self.assertEqual(model, "gemini-3.5-flash")
        self.assertIsNone(max_output_tokens)

    def test_loads_custom_max_output_tokens(self):
        with patch("src.config.load_dotenv"), patch.dict(
            os.environ,
            {
                "GEMINI_API_KEY": "test-key",
                "GEMINI_MAX_OUTPUT_TOKENS": "8192"
            },
            clear=True
        ):
            _, _, max_output_tokens = load_config()

        self.assertEqual(max_output_tokens, 8192)

    def test_rejects_non_integer_max_output_tokens(self):
        with patch("src.config.load_dotenv"), patch.dict(
            os.environ,
            {
                "GEMINI_API_KEY": "test-key",
                "GEMINI_MAX_OUTPUT_TOKENS": "abc"
            },
            clear=True
        ):
            with self.assertRaisesRegex(
                ValueError,
                "deve ser um número inteiro"
            ):
                load_config()

    def test_rejects_non_positive_max_output_tokens(self):
        for value in ("0", "-10"):
            with self.subTest(value=value):
                with patch("src.config.load_dotenv"), patch.dict(
                    os.environ,
                    {
                        "GEMINI_API_KEY": "test-key",
                        "GEMINI_MAX_OUTPUT_TOKENS": value
                    },
                    clear=True
                ):
                    with self.assertRaisesRegex(
                        ValueError,
                        "deve ser maior que zero"
                    ):
                        load_config()

    def test_rejects_missing_api_key(self):
        with patch("src.config.load_dotenv"), patch.dict(
            os.environ,
            {},
            clear=True
        ):
            with self.assertRaisesRegex(
                ValueError,
                "GEMINI_API_KEY não foi configurada"
            ):
                load_config()


if __name__ == "__main__":
    unittest.main()