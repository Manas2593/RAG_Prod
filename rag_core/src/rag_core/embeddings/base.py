from __future__ import annotations

from typing import Protocol


class EmbeddingProvider(Protocol):
    """Interface for converting text into dense vectors."""

    @property
    def dimension(self) -> int:
        """Dimensionality of output vectors."""
        ...

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        """Embed a batch of document chunks."""
        ...

    def embed_query(self, query: str) -> list[float]:
        """Embed a single search query."""
        ...
