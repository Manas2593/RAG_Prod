from __future__ import annotations

from typing import Any, Protocol

from rag_core.schemas import RetrievedChunk


class Retriever(Protocol):
    """Interface for fetching relevant chunks for a user query."""

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        filters: dict[str, Any] | None = None,
    ) -> list[RetrievedChunk]:
        """Return ranked chunks relevant to `query`."""
        ...
