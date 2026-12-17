"""Central application configuration, loaded from environment variables / .env."""
from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Secrets (required: the app refuses to start without it)
    gemini_api_key: str = Field(min_length=1)

    # Models
    llm_model: str = "gemini-3.5-flash-lite"
   
    embedding_model: str = "gemini-embedding-001"

    # RAG tuning
    chunk_size_chars: int = 2000    # roughly 500 tokens
    chunk_overlap_chars: int = 200
    top_k: int = 5                  # chunks retrieved per question

    # Storage paths
    upload_dir: Path = BASE_DIR / "data" / "uploads"
    chroma_dir: Path = BASE_DIR / "data" / "chroma"


@lru_cache
def get_settings() -> Settings:
    """Create settings once and reuse them everywhere."""
    return Settings()