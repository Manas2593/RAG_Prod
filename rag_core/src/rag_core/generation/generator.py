from __future__ import annotations

from rag_core.generation.base import LLMProvider
from rag_core.generation.prompts import DEFAULT_SYSTEM_PROMPT, build_grounded_prompt
from rag_core.schemas import GenerationResult, RetrievedChunk


class AnswerGenerator:
    """Generates grounded answers from a query and retrieved context chunks."""

    def __init__(
        self,
        llm: LLMProvider,
        system_prompt: str = DEFAULT_SYSTEM_PROMPT,
        temperature: float = 0.0,
    ) -> None:
        self.llm = llm
        self.system_prompt = system_prompt
        self.temperature = temperature

    def generate(self, query: str, chunks: list[RetrievedChunk]) -> GenerationResult:
        prompt = build_grounded_prompt(query, chunks)
        return self.llm.generate(
            prompt=prompt,
            system_prompt=self.system_prompt,
            temperature=self.temperature,
        )
