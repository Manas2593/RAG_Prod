from langchain_community.document_loaders import TextLoader
from langchain_core.documents import Document

from pathlib import Path

def load_markdown(file_path: str | Path) -> list[Document]:

    '''
        Load a markdown file and return Langchain Documents
    '''

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"No Markdown file present at {file_path}"
        )

    if file_path.suffix.lower() != ".md":
        raise ValueError("Only Markdown files are supported")

    # creating a loder
    loader = TextLoader(
        str(file_path),
        encoding="utf-8"
    )

    # loading documents
    documents=loader.load()

    return documents
