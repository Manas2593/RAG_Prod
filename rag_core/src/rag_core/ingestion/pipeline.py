from __future__ import annotations

from pathlib import Path

from rag_core.embeddings.base import EmbeddingProvider
from rag_core.ingestion.chunkers import Chunker
from rag_core.ingestion.loaders import DocumentLoader
from rag_core.schemas import Chunk, Document
from rag_core.vector_store.base import VectorStore


class IngestionPipeline:
    """Orchestrates loading, chunking, embedding, and vector indexing."""

    def __init__(
        self,
        loader: DocumentLoader,
        chunker: Chunker,
        embedder: EmbeddingProvider,
        vector_store: VectorStore,
    ) -> None:
        self.loader = loader
        self.chunker = chunker
        self.embedder = embedder
        self.vector_store = vector_store

    def ingest_documents(self, documents: list[Document]) -> int:
        chunks: list[Chunk] = []
        for document in documents:
            chunks.extend(self.chunker.split(document))

        if not chunks:
            return 0

        embeddings = self.embedder.embed_documents([chunk.content for chunk in chunks])
        return self.vector_store.upsert(chunks, embeddings)

    def ingest_path(self, path: Path) -> int:
        documents = self.loader.load(path)
        return self.ingest_documents(documents)
