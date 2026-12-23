from __future__ import annotations

from rag_core import RAGPipeline

from app.schemas.chat import ChatRequest, ChatResponse, SourceCitation


class ChatService:
    """Translates API chat requests into `rag_core` pipeline invocations."""

    def __init__(self, pipeline: RAGPipeline) -> None:
        self.pipeline = pipeline

    def answer(self, request: ChatRequest) -> ChatResponse:
        result = self.pipeline.run(
            query=request.query,
            top_k=request.top_k,
            filters=request.filters,
        )
        return ChatResponse(
            query=result.query,
            answer=result.answer,
            sources=[
                SourceCitation(
                    chunk_id=item.chunk.id,
                    document_id=item.chunk.document_id,
                    content=item.chunk.content,
                    score=item.score,
                    metadata=item.chunk.metadata,
                )
                for item in result.sources
            ],
            model=result.model,
            session_id=request.session_id,
        )
