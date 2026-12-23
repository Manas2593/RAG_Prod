from __future__ import annotations

import pytest

from rag_core.ingestion.chunkers import SlidingWindowChunker
from rag_core.schemas import Document


def test_sliding_window_chunker_splits_with_overlap() -> None:
    doc = Document(id="doc-1", content="abcdefghij", metadata={"filename": "sample.txt"})
    chunker = SlidingWindowChunker(chunk_size=4, chunk_overlap=2)

    chunks = chunker.split(doc)

    assert [c.content for c in chunks] == ["abcd", "cdef", "efgh", "ghij"]
    assert all(c.document_id == "doc-1" for c in chunks)
    assert [c.chunk_index for c in chunks] == [0, 1, 2, 3]
    assert chunks[0].metadata["filename"] == "sample.txt"


def test_sliding_window_chunker_handles_blank_content() -> None:
    doc = Document(content="   \n\t  ")
    assert SlidingWindowChunker(chunk_size=10, chunk_overlap=2).split(doc) == []


def test_sliding_window_chunker_validates_params() -> None:
    with pytest.raises(ValueError):
        SlidingWindowChunker(chunk_size=0, chunk_overlap=0)
    with pytest.raises(ValueError):
        SlidingWindowChunker(chunk_size=10, chunk_overlap=10)
