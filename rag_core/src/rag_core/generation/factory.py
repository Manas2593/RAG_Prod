from __future__ import annotations

from rag_core.config import RAGConfig
from rag_core.generation.base import LLMProvider


def create_llm_provider(config: RAGConfig) -> LLMProvider:
    """Instantiate the configured LLM provider.

    Implementations should lazily import provider SDKs so `rag_core`
    stays decoupled from optional LLM clients.
    """
    if config.llm_provider == "ollama":
        raise NotImplementedError(
            f"Implement OllamaLLM adapter for model: {config.ollama_chat_model} "
            f"at {config.ollama_base_url}"
        )
    if config.llm_provider == "openai":
        raise NotImplementedError(
            f"Implement OpenAILLM adapter for model: {config.openai_chat_model}"
        )
    raise ValueError(f"Unsupported LLM provider: {config.llm_provider}")
