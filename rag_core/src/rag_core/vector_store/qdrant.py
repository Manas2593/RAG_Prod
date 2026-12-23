from __future__ import annotations

from typing import Any

from rag_core.config import RAGConfig
from rag_core.schemas import Chunk, RetrievedChunk


class QdrantVectorStore:
    """Qdrant implementation of the VectorStore protocol.

    Imports `qdrant-client` lazily so unit tests and alternative backends
    can use `rag_core` without installing Qdrant dependencies.
    """

    def __init__(
        self,
        url: str,
        collection_name: str,
        api_key: str | None = None,
    ) -> None:
        self.url = url
        self.collection_name = collection_name
        self.api_key = api_key
        self._client: Any | None = None

    @classmethod
    def from_config(cls, config: RAGConfig) -> QdrantVectorStore:
        return cls(
            url=config.qdrant_url,
            collection_name=config.qdrant_collection,
            api_key=config.qdrant_api_key,
        )

    def _get_client(self) -> Any:
        if self._client is None:
            from qdrant_client import QdrantClient

            self._client = QdrantClient(url=self.url, api_key=self.api_key or None)
        return self._client

    def upsert(self, chunks: list[Chunk], embeddings: list[list[float]]) -> int:
        if len(chunks) != len(embeddings):
            raise ValueError("chunks and embeddings must have the same length")
        if not chunks:
            return 0
        raise NotImplementedError("Implement Qdrant collection creation & upsert logic")

    def search(
        self,
        query_embedding: list[float],
        top_k: int = 5,
        filters: dict[str, Any] | None = None,
    ) -> list[RetrievedChunk]:
        raise NotImplementedError("Implement Qdrant similarity search logic")

    def delete_by_document_id(self, document_id: str) -> None:
        raise NotImplementedError("Implement Qdrant delete-by-filter logic")
