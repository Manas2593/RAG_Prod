# SEMANTIC CHUNKING

from langchain_experimental.text_splitter import SemanticChunker
from langchain_core.documents import Document
from rag_core.embeddings import create_embeddings
from langchain_core.embeddings import Embeddings


def semantic_chunk_documents(
        documents: list[Document],
        embeddings: Embeddings | None = None
) -> list[Document]:

    '''
        split documnets using semantic boundary
    '''

    if embeddings is None:
        embeddings=create_embeddings()

    text_splitter = SemanticChunker(
        embeddings=embeddings,
        breakpoint_threshold_type="percentile",
        breakpoint_threshold_amount=95
    )

    chunks = text_splitter.split_documents(documents)

    return chunks