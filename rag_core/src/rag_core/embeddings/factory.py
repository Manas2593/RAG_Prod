from __future__ import annotations

from rag_core.config import RAGConfig
from rag_core.embeddings.base import EmbeddingProvider


def create_embedding_provider(config: RAGConfig) -> EmbeddingProvider:
    """Instantiate the configured embedding provider.

    Implementations should lazily import heavy provider SDKs so `rag_core`
    stays lightweight when only a subset of providers is installed.
    """
    if config.embedding_provider == "huggingface":
        raise NotImplementedError(
            "Implement HuggingFaceEmbeddings adapter for model: "
            f"{config.embedding_model}"
        )
    if config.embedding_provider == "openai":
        raise NotImplementedError(
            "Implement OpenAIEmbeddings adapter for model: "
            f"{config.openai_embedding_model}"
        )
    raise ValueError(f"Unsupported embedding provider: {config.embedding_provider}")
