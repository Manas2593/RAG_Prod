from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class DocumentSummary(BaseModel):
    id: str
    filename: str
    chunk_count: int = 0
    metadata: dict[str, Any] = Field(default_factory=dict)


class DocumentListResponse(BaseModel):
    documents: list[DocumentSummary] = Field(default_factory=list)


class DocumentUploadResponse(BaseModel):
    document_id: str
    filename: str
    chunks_indexed: int
