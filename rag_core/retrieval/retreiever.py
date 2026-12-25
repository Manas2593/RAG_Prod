from langchain_core.documents import Document
from langchain_qdrant import QdrantVectorStore

from rag_core.retrieval.query_embedder import embed_query
from rag_core.retrieval.search import search_candidates
from rag_core.retrieval.reranker import rereank_documents

def retrieve_documents(
        query: str,
        vector_store: QdrantVectorStore,
        initial_k: int=20,
        final_k: int=5,
        reranker=None
) -> list[tuple[Document, float]]:

    query_vec=embed_query(query)

    initial_chunks=search_candidates(
        query_vec=query_vec,
        vector_store=vector_store,
        k=initial_k
    )

    final_chunks=rereank_documents(
        query=query,
        chunks=initial_chunks,
        reranker=reranker,
        top_n=final_k
    )

    return final_chunks
