from __future__ import annotations

from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class Document(BaseModel):
    """Raw input document prior to chunking."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    content: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class Chunk(BaseModel):
    """A single chunk derived from a Document."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    document_id: str
    content: str
    chunk_index: int
    metadata: dict[str, Any] = Field(default_factory=dict)


class RetrievedChunk(BaseModel):
    """A chunk paired with its similarity/relevance score."""

    chunk: Chunk
    score: float


class GenerationResult(BaseModel):
    """Raw output from the answer generation layer."""

    answer: str
    model: str
    usage: dict[str, Any] = Field(default_factory=dict)


class RAGResponse(BaseModel):
    """Final response returned by the RAG pipeline."""

    query: str
    answer: str
    sources: list[RetrievedChunk] = Field(default_factory=list)
    model: str
    usage: dict[str, Any] = Field(default_factory=dict)
