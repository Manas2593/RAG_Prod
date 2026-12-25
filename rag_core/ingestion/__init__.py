from .loader import load_markdown
from .chunker import (
    semantic_chunk_documents
)

def ingest_markdown(file_path: str):

    documents=load_markdown(file_path)

    chunks=semantic_chunk_documents(
        documents=documents
    )

    return chunks