from __future__ import annotations

from rag_core import Document
from rag_core.ingestion import IngestionPipeline

from app.schemas.documents import DocumentUploadResponse


class DocumentService:
    """Handles uploaded documents and delegates indexing to `rag_core`."""

    def __init__(self, ingestion_pipeline: IngestionPipeline) -> None:
        self.ingestion_pipeline = ingestion_pipeline

    def ingest_upload(self, filename: str, content: bytes) -> DocumentUploadResponse:
        text = content.decode("utf-8", errors="replace")
        document = Document(content=text, metadata={"filename": filename})
        chunks_indexed = self.ingestion_pipeline.ingest_documents([document])
        return DocumentUploadResponse(
            document_id=document.id,
            filename=filename,
            chunks_indexed=chunks_indexed,
        )
