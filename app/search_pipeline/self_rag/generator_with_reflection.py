from app.search_pipeline.generator import get_llm


def generate_with_reflection(query: str, context: str):
    """
    Generate answer along with self-evaluation signals
    """
    
    llm = get_llm()

    prompt = f"""
You are an HR Policy Assistant.

You MUST:
1. Answer using ONLY the context
2. Avoid hallucination
3. Evaluate your own answer
4. Highlight the key points in your answer with bullet points.

Context:
{context}

Question:
{query}

Output format STRICTLY:

Answer:
<your answer>

Reflection:
IsSupported: Yes/No
IsRelevant: Yes/No
Confidence: High/Medium/Low
"""

    response = llm.invoke(prompt)

    return response.content