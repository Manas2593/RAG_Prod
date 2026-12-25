from functools import lru_cache

from sentence_transformers import CrossEncoder
from langchain_core.documents import Document


# model to be used for re-ranking

MODEL_NAME = "BAAI/bge-reranker-base"

@lru_cache(maxsize=1)
def get_reranker():
    return CrossEncoder(MODEL_NAME)

def rereank_documents(
        query:str,
        chunks:list[tuple[Document, float]],
        reranker=None,
        top_n: int=5
) -> list[tuple[Document, float]]:

    if not chunks:
        return []

    if reranker is None:
        reranker=get_reranker()

    # preaparing query-chunk pairs

    pairs=[
        (query, chunk.page_content)
        for chunk, _ in chunks
    ]

    # generating relevance score
    scores=reranker.predict(pairs)

    results=[
        (document, float(score))
        for (document, _), score in zip(chunks, scores)
    ]

    results.sort(
        key=lambda item: item[1],
        reverse=True
    )

    return results[:top_n]