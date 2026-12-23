from __future__ import annotations

from pathlib import Path
from typing import Protocol

from rag_core.schemas import Document


class DocumentLoader(Protocol):
    """Interface for loading a source file into normalized Document objects."""

    def load(self, path: Path) -> list[Document]:
        """Read and parse the file at `path` into one or more Documents."""
        ...


class TextDocumentLoader:
    """Built-in loader for plain-text and Markdown files."""

    SUPPORTED_SUFFIXES = frozenset({".txt", ".md"})

    def load(self, path: Path) -> list[Document]:
        if path.suffix.lower() not in self.SUPPORTED_SUFFIXES:
            raise ValueError(f"Unsupported file type: {path.suffix}")
        content = path.read_text(encoding="utf-8")
        return [
            Document(
                content=content,
                metadata={"source": str(path), "filename": path.name},
            )
        ]
