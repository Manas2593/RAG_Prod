from __future__ import annotations

from rag_core.schemas import RetrievedChunk

DEFAULT_SYSTEM_PROMPT = (
    "You are a helpful document-grounded assistant. Answer the question using only "
    "the provided context. If the answer cannot be found in the context, state that "
    "clearly instead of guessing. Cite source numbers like [1], [2] when applicable."
)


def format_context(chunks: list[RetrievedChunk]) -> str:
    """Format retrieved chunks into numbered context blocks."""
    if not chunks:
        return "No relevant context provided."

    blocks: list[str] = []
    for idx, item in enumerate(chunks, start=1):
        source = item.chunk.metadata.get("filename") or item.chunk.metadata.get("source") or "unknown"
        blocks.append(f"[{idx}] (source: {source}, score: {item.score:.4f})\n{item.chunk.content}")
    return "\n\n".join(blocks)


def build_grounded_prompt(query: str, chunks: list[RetrievedChunk]) -> str:
    """Construct the user prompt combining retrieved context and query."""
    context = format_context(chunks)
    return f"Context:\n{context}\n\nQuestion:\n{query}\n\nAnswer:"
