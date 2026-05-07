from app.search_pipeline.generator import get_llm


def rewrite_query(
    original_query: str,
    previous_response: str,
    reflection: dict = None
):
    """
    Rewrites the user's query to improve retrieval quality
    during Self-RAG retries.
    """

    llm = get_llm()

    reflection_text = ""

    if reflection:
        reflection_text = f"""
Reflection Signals:
- Supported: {reflection.get("supported")}
- Relevant: {reflection.get("relevant")}
- Confidence: {reflection.get("confidence")}
"""

    prompt = f"""
You are a query rewriting assistant for an HR Policy RAG system.

Your task:
Rewrite the user query to improve semantic retrieval from HR policy documents.

Guidelines:
- Keep the meaning same
- Expand HR-related terminology
- Add likely policy-related keywords
- Make the query more specific and retrieval-friendly
- DO NOT answer the question
- Return ONLY the rewritten query

Original Query:
{original_query}

Previous Model Response:
{previous_response}

{reflection_text}

Better Search Query:
"""

    try:
        response = llm.invoke(prompt)

        rewritten_query = response.content.strip()

        # Safety fallback
        if not rewritten_query:
            return original_query

        return rewritten_query

    except Exception as e:
        print(f"Query rewriting failed: {e}")

        return original_query