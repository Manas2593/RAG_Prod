from __future__ import annotations

from functools import lru_cache

from rag_core import RAGConfig, RAGPipeline, get_rag_config
from rag_core.embeddings import create_embedding_provider
from rag_core.generation import AnswerGenerator, create_llm_provider
from rag_core.ingestion import IngestionPipeline, SlidingWindowChunker, TextDocumentLoader
from rag_core.retrieval import NoOpReranker, VectorRetriever
from rag_core.vector_store import QdrantVectorStore

from app.services.chat_service import ChatService
from app.services.document_service import DocumentService


@lru_cache
def get_rag_settings() -> RAGConfig:
    return get_rag_config()


def build_rag_pipeline() -> RAGPipeline:
    """Wire the standalone `rag_core` query pipeline from config."""
    config = get_rag_settings()
    embedder = create_embedding_provider(config)
    store = QdrantVectorStore.from_config(config)
    llm = create_llm_provider(config)

    return RAGPipeline(
        retriever=VectorRetriever(
            embedder=embedder,
            vector_store=store,
            min_score=config.min_score,
        ),
        reranker=NoOpReranker(),
        generator=AnswerGenerator(llm=llm, temperature=config.llm_temperature),
        default_top_k=config.retrieval_top_k,
    )


def build_ingestion_pipeline() -> IngestionPipeline:
    """Wire the standalone `rag_core` ingestion pipeline from config."""
    config = get_rag_settings()
    embedder = create_embedding_provider(config)
    store = QdrantVectorStore.from_config(config)

    return IngestionPipeline(
        loader=TextDocumentLoader(),
        chunker=SlidingWindowChunker(
            chunk_size=config.chunk_size,
            chunk_overlap=config.chunk_overlap,
        ),
        embedder=embedder,
        vector_store=store,
    )


def get_chat_service() -> ChatService:
    return ChatService(pipeline=build_rag_pipeline())


def get_document_service() -> DocumentService:
    return DocumentService(ingestion_pipeline=build_ingestion_pipeline())
