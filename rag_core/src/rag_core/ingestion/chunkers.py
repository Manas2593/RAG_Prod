from __future__ import annotations

from typing import Protocol

from rag_core.schemas import Chunk, Document


class Chunker(Protocol):
    """Interface for splitting Documents into retrievable Chunks."""

    def split(self, document: Document) -> list[Chunk]:
        """Split a document into ordered chunks."""
        ...


class SlidingWindowChunker:
    """Character-based sliding-window chunker with configurable overlap."""

    def __init__(self, chunk_size: int = 800, chunk_overlap: int = 120) -> None:
        if chunk_size <= 0:
            raise ValueError("chunk_size must be positive")
        if chunk_overlap < 0 or chunk_overlap >= chunk_size:
            raise ValueError("chunk_overlap must be >= 0 and < chunk_size")
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def split(self, document: Document) -> list[Chunk]:
        text = document.content.strip()
        if not text:
            return []

        chunks: list[Chunk] = []
        step = self.chunk_size - self.chunk_overlap
        start = 0
        index = 0

        while start < len(text):
            end = start + self.chunk_size
            piece = text[start:end].strip()
            if piece:
                chunks.append(
                    Chunk(
                        document_id=document.id,
                        content=piece,
                        chunk_index=index,
                        metadata={**document.metadata, "chunk_index": index},
                    )
                )
                index += 1
            if end >= len(text):
                break
            start += step

        return chunks
