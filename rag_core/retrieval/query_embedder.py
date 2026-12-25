from rag_core.embeddings import create_embeddings

def embed_query(query:str) -> list[float]:

    if not query.strip():
        raise ValueError("Query could not be empty")

    embeddings=create_embeddings()
    query_vec=embeddings.embed_query(query)
    return query_vec