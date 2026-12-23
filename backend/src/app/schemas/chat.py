from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class SourceCitation(BaseModel):
    chunk_id: str
    document_id: str
    content: str
    score: float
    metadata: dict[str, Any] = Field(default_factory=dict)


class ChatRequest(BaseModel):
    query: str = Field(min_length=1)
    top_k: int | None = Field(default=None, ge=1, le=50)
    filters: dict[str, Any] | None = None
    session_id: str | None = None


class ChatResponse(BaseModel):
    query: str
    answer: str
    sources: list[SourceCitation] = Field(default_factory=list)
    model: str
    session_id: str | None = None
