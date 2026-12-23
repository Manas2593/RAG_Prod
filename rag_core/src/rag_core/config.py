from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class RAGConfig(BaseSettings):
    """Configuration for the standalone RAG pipeline."""

    # Vector store (Qdrant)
    qdrant_url: str = "http://localhost:6333"
    qdrant_api_key: str | None = None
    qdrant_collection: str = "documents"

    # Embeddings
    embedding_provider: Literal["huggingface", "openai"] = "huggingface"
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    openai_embedding_model: str = "text-embedding-3-small"

    # LLM generation
    llm_provider: Literal["ollama", "openai"] = "ollama"
    ollama_base_url: str = "http://localhost:11434"
    ollama_chat_model: str = "llama3.2"
    openai_api_key: str | None = None
    openai_chat_model: str = "gpt-4o-mini"
    llm_temperature: float = 0.0

    # Chunking & retrieval
    chunk_size: int = 800
    chunk_overlap: int = 120
    retrieval_top_k: int = 5
    min_score: float | None = None

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False, extra="ignore")

    @field_validator("min_score", "qdrant_api_key", "openai_api_key", mode="before")
    @classmethod
    def _empty_str_to_none(cls, value: object) -> object:
        if value == "":
            return None
        return value


@lru_cache
def get_rag_config() -> RAGConfig:
    return RAGConfig()
