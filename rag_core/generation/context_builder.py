from langchain_core.documents import Document


def build_context(documents: list[tuple[Document, float]]) -> str:
    if not documents:
        return ""

    context_parts = []

    for index, (document, score) in enumerate(documents, start=1):
        context_parts.append(
            f"""
            Source {index}:
            {document.page_content}
            """
        )

    context = "\n\n".join(context_parts)

    return context