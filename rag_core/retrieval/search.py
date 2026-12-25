from langchain_core.documents import Document
from langchain_qdrant import QdrantVectorStore


def search_candidates(
        query_vec: list[float],
        vector_store: QdrantVectorStore,
        k: int=20
) -> list[tuple[Document, float]]:

    results=vector_store.similarity_search_by_vector(
        embedding=query_vec,
        k=k
    )

    return results