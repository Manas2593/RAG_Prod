from __future__ import annotations

from typing import Protocol

from rag_core.schemas import RetrievedChunk


class Reranker(Protocol):
    """Interface for re-scoring and reordering retrieved chunks."""

    def rerank(
        self,
        query: str,
        chunks: list[RetrievedChunk],
        top_k: int | None = None,
    ) -> list[RetrievedChunk]:
        """Reorder `chunks` by relevance to `query`."""
        ...


class NoOpReranker:
    """Default pass-through reranker that preserves vector store order."""

    def rerank(
        self,
        query: str,
        chunks: list[RetrievedChunk],
        top_k: int | None = None,
    ) -> list[RetrievedChunk]:
        if top_k is not None:
            return chunks[:top_k]
        return chunks
