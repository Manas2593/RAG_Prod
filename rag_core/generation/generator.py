from rag_core.generation.llm import get_llm
from rag_core.generation.context_builder import build_context
from rag_core.generation.prompt import build_prompt


def generate_answer(query: str, retrieved_documents: list) -> str:

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    # Step 1: Build context from retrieved documents
    context = build_context(retrieved_documents)

    if not context:
        return "I don't have enough information to answer this question."

    # Step 2: Construct the prompt
    prompt = build_prompt(
        query=query,
        context=context
    )

    # Step 3: Load the LLM
    llm = get_llm()

    # Step 4: Generate response
    response = llm.create_completion(
        prompt=prompt,
        max_tokens=512,
        temperature=0.2,
        stop=["Question:", "Context:"]
    )

    # Step 5: Extract generated text
    answer = response["choices"][0]["text"].strip()

    return answer