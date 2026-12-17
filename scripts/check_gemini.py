"""Smoke test: verify configuration and connectivity to the Gemini API.

Usage (from project root):
    python -m scripts.check_gemini
"""
import logging
import sys

from google import genai
from google.genai import errors
from pydantic import ValidationError

from app.config import get_settings

logger = logging.getLogger("documind.check_gemini")


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")

    try:
        settings = get_settings()
    except ValidationError:
        logger.error("Invalid configuration. Is GEMINI_API_KEY set in your .env file?")
        return 1

    client = genai.Client(api_key=settings.gemini_api_key)

    try:
        response = client.models.generate_content(
            model=settings.llm_model,
            contents="Say hello in one short sentence.",
        )
    except errors.APIError as exc:
        logger.error("Gemini API error (%s): %s", exc.code, exc.message)
        return 2
    except Exception:
        logger.exception("Unexpected failure while calling Gemini")
        return 3

    logger.info("Model: %s", settings.llm_model)
    logger.info("Response: %s", (response.text or "").strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())