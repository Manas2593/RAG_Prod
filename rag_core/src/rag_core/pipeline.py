from __future__ import annotations

from typing import Any

from rag_core.generation.generator import AnswerGenerator
from rag_core.retrieval.base import Retriever
from rag_core.retrieval.reranker import NoOpReranker, Reranker
from rag_core.schemas import RAGResponse


class RAGPipeline:
    """High-level query orchestrator composing retrieval, reranking, and generation."""

    def __init__(
        self,
        retriever: Retriever,
        generator: AnswerGenerator,
        reranker: Reranker | None = None,
        default_top_k: int = 5,
    ) -> None:
        self.retriever = retriever
        self.generator = generator
        self.reranker = reranker or NoOpReranker()
        self.default_top_k = default_top_k

    def run(
        self,
        query: str,
        top_k: int | None = None,
        filters: dict[str, Any] | None = None,
    ) -> RAGResponse:
        k = top_k if top_k is not None else self.default_top_k
        retrieved = self.retriever.retrieve(query=query, top_k=k, filters=filters)
        ranked = self.reranker.rerank(query=query, chunks=retrieved, top_k=k)
        generation = self.generator.generate(query=query, chunks=ranked)
        return RAGResponse(
            query=query,
            answer=generation.answer,
            sources=ranked,
            model=generation.model,
            usage=generation.usage,
        )
