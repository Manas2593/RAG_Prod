from __future__ import annotations

from typing import Protocol

from rag_core.schemas import GenerationResult


class LLMProvider(Protocol):
    """Interface for text generation models."""

    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.0,
    ) -> GenerationResult:
        """Generate an answer given a user prompt and optional system prompt."""
        ...
