from __future__ import annotations

from typing import Any

from rag_core.generation.generator import AnswerGenerator
from rag_core.ingestion.chunkers import SlidingWindowChunker
from rag_core.ingestion.loaders import TextDocumentLoader
from rag_core.ingestion.pipeline import IngestionPipeline
from rag_core.pipeline import RAGPipeline
from rag_core.retrieval.vector import VectorRetriever
from rag_core.schemas import Chunk, Document, GenerationResult, RetrievedChunk


class FakeEmbedder:
    dimension = 2

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [[float(len(t)), 1.0] for t in texts]

    def embed_query(self, query: str) -> list[float]:
        return [float(len(query)), 1.0]


class InMemoryVectorStore:
    def __init__(self) -> None:
        self.items: list[tuple[Chunk, list[float]]] = []

    def upsert(self, chunks: list[Chunk], embeddings: list[list[float]]) -> int:
        self.items.extend(zip(chunks, embeddings))
        return len(chunks)

    def search(
        self,
        query_embedding: list[float],
        top_k: int = 5,
        filters: dict[str, Any] | None = None,
    ) -> list[RetrievedChunk]:
        results = [RetrievedChunk(chunk=chunk, score=0.95) for chunk, _ in self.items]
        return results[:top_k]

    def delete_by_document_id(self, document_id: str) -> None:
        self.items = [(c, e) for c, e in self.items if c.document_id != document_id]


class FakeLLM:
    def __init__(self) -> None:
        self.last_prompt = ""

    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.0,
    ) -> GenerationResult:
        self.last_prompt = prompt
        return GenerationResult(answer="Grounded answer [1]", model="fake-llm")


def test_end_to_end_pipeline_with_fakes() -> None:
    embedder = FakeEmbedder()
    store = InMemoryVectorStore()
    llm = FakeLLM()

    ingestion = IngestionPipeline(
        loader=TextDocumentLoader(),
        chunker=SlidingWindowChunker(chunk_size=100, chunk_overlap=10),
        embedder=embedder,
        vector_store=store,
    )
    stored = ingestion.ingest_documents(
        [Document(content="FastAPI orchestrates requests while rag_core handles RAG.")]
    )
    assert stored == 1

    rag = RAGPipeline(
        retriever=VectorRetriever(embedder=embedder, vector_store=store, min_score=0.5),
        generator=AnswerGenerator(llm=llm),
    )
    response = rag.run("What does rag_core handle?", top_k=3)

    assert response.answer == "Grounded answer [1]"
    assert response.model == "fake-llm"
    assert len(response.sources) == 1
    assert "rag_core handles RAG" in llm.last_prompt
