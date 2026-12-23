from __future__ import annotations

from typing import Any

from rag_core.embeddings.base import EmbeddingProvider
from rag_core.schemas import RetrievedChunk
from rag_core.vector_store.base import VectorStore


class VectorRetriever:
    """Dense vector similarity retriever backed by a VectorStore."""

    def __init__(
        self,
        embedder: EmbeddingProvider,
        vector_store: VectorStore,
        min_score: float | None = None,
    ) -> None:
        self.embedder = embedder
        self.vector_store = vector_store
        self.min_score = min_score

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        filters: dict[str, Any] | None = None,
    ) -> list[RetrievedChunk]:
        query_embedding = self.embedder.embed_query(query)
        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k,
            filters=filters,
        )
        if self.min_score is not None:
            results = [item for item in results if item.score >= self.min_score]
        return results
