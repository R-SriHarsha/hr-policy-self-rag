from app.search_pipeline.retriever import retrieve
from app.search_pipeline.self_rag.generator_with_reflection import generate_with_reflection
from app.search_pipeline.self_rag.reflection_parser import parse_reflection
from app.search_pipeline.self_rag.query_rewriter import rewrite_query


def run_self_rag(query: str, max_retries: int = 2):
    """
    Self-RAG pipeline with reflection-based correction
    """

    current_query = query

    for attempt in range(max_retries):

        # Step 1: Retrieve
        docs = retrieve(current_query, k=5)

        if not docs:
            return "No relevant information found."

        context = "\n\n".join([d["text"] for d in docs])

        # Step 2: Generate + Reflect
        response = generate_with_reflection(current_query, context)

        # Step 3: Parse Reflection
        reflection = parse_reflection(response)

        print(f"\nAttempt {attempt + 1}")
        print(f"Query Used: {current_query}")
        print(f"Reflection: {reflection}")

        # Clean answer
        clean_answer = response.split("Reflection:")[0].strip()

        # Step 4: Accept if grounded
        if (
            reflection["supported"]
            and reflection["relevant"]
        ):
            return clean_answer

        # Step 5: Reject hallucination
        if not reflection["supported"]:
            return "Not available in policy"

        # Step 6: Rewrite query for retry
        current_query = rewrite_query(
            original_query=current_query,
            previous_response=response,
            reflection=reflection
        )

        print(f"Rewritten Query: {current_query}")

    return clean_answer