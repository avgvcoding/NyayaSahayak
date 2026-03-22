from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BACKEND_DIR = Path(__file__).resolve().parents[1]
ROOT_DIR = BACKEND_DIR.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "NyayaSahayak API"
    app_env: str = "development"
    cors_origins: str = "http://localhost:3000"

    documents_dir: Path = BACKEND_DIR / "data" / "documents"
    chroma_dir: Path = BACKEND_DIR / "data" / "chroma"
    manifest_path: Path = BACKEND_DIR / "data" / "ingested_manifest.json"
    chroma_collection: str = "nyaya_sahayak"

    ollama_base_url: str = "http://127.0.0.1:11434"
    ollama_chat_model: str = "qwen2.5:1.5b"
    ollama_embed_model: str = "nomic-embed-text-v2-moe"
    ollama_num_ctx: int = 2048
    ollama_num_predict: int = 512
    ollama_chat_keep_alive: str = "3m"
    ollama_embed_keep_alive: str = "0"

    retrieval_top_k: int = 4
    conversation_history_limit: int = 6
    retrieval_snippet_chars: int = 600
    hybrid_dense_weight: float = 0.65
    hybrid_keyword_weight: float = 0.35

    legal_disclaimer: str = (
        "This chatbot provides general legal information and is not a substitute for a professional lawyer."
    )

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    settings.documents_dir.mkdir(parents=True, exist_ok=True)
    settings.chroma_dir.mkdir(parents=True, exist_ok=True)
    return settings
