from __future__ import annotations

from typing import Any, Protocol

from rag_core.schemas import Chunk, RetrievedChunk


class VectorStore(Protocol):
    """Storage interface for vector indexing and similarity search."""

    def upsert(self, chunks: list[Chunk], embeddings: list[list[float]]) -> int:
        """Store chunks with their corresponding vectors. Returns count stored."""
        ...

    def search(
        self,
        query_embedding: list[float],
        top_k: int = 5,
        filters: dict[str, Any] | None = None,
    ) -> list[RetrievedChunk]:
        """Return the top_k most similar chunks matching optional filters."""
        ...

    def delete_by_document_id(self, document_id: str) -> None:
        """Delete all vectors belonging to a document."""
        ...
