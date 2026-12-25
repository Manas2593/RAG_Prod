def build_prompt(query: str, context: str) -> str:

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if not context.strip():
        raise ValueError("Context cannot be empty.")

    prompt = f"""
You are a helpful assistant answering questions using the provided context.

Instructions:
1. Answer using only the information provided in the context.
2. Do not introduce facts from your own knowledge.
3. If the context does not contain the answer, clearly say that you don't have enough information.
4. Give a clear and concise answer.
5. Do not invent information.

Context:
{context}

Question:
{query}

Answer:
"""

    return prompt.strip()