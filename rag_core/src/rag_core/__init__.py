"""Standalone, framework-agnostic RAG core library."""

from rag_core.config import RAGConfig, get_rag_config
from rag_core.pipeline import RAGPipeline
from rag_core.schemas import (
    Chunk,
    Document,
    GenerationResult,
    RAGResponse,
    RetrievedChunk,
)

__all__ = [
    "Chunk",
    "Document",
    "GenerationResult",
    "RAGConfig",
    "RAGPipeline",
    "RAGResponse",
    "RetrievedChunk",
    "get_rag_config",
]
