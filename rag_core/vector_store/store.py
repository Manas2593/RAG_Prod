from functools import lru_cache
from uuid import uuid5, NAMESPACE_URL

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_qdrant import QdrantVectorStore

from rag_core.embeddings import create_embeddings


# links to access
QDRANT_URL= "https://localhost:6333"
COLLECTION_NAME= "rag_documents"

@lru_cache(maxsize=1)
def get_qdrant_client():
    return QdrantClient(url=QDRANT_URL)

# table to store the vectors, need the client
# and the embedding model to know vector size
def create_collections(client: QdrantClient, embeddings: Embeddings):
    # if collection exists
    if client.collection_exists(COLLECTION_NAME):
        return

    vector_size= len(embeddings.embed_query("sample text"))

    client.create_collection(
        collection_name= COLLECTION_NAME,
        vectors_config=VectorParams(
            size=vector_size,
            distance=Distance.COSINE
        )
    )


# table is created
# now to connect our embedding model to client

def get_vector_store(embeddings:Embeddings | None=None):

    if embeddings is None:
        embeddings=create_embeddings()

    client=get_qdrant_client()

    vector_store=QdrantVectorStore(
        client=client,
        collection_name=COLLECTION_NAME,
        embeddingg=embeddings
    )

    return vector_store


def index_documents(
        documents: list[Document],
        vector_store: QdrantVectorStore
):
    ids=[]

    for doc in documents:
        source=doc.metadata.get("source", "")

        unique_id=uuid5(
            NAMESPACE_URL,
            f"{source}:{doc.page_content}"
        )

        ids.append(str(unique_id))


    vector_store.add_documents(
        documents=documents,
        ids=ids
    )