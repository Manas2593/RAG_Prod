"""Embedding provider abstractions and factory."""

from rag_core.embeddings.base import EmbeddingProvider
from rag_core.embeddings.factory import create_embedding_provider

__all__ = ["EmbeddingProvider", "create_embedding_provider"]
