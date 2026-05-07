from app.search_pipeline.retriever import retrieve
from app.search_pipeline.generator import generate_answer


def run_query(query: str):
    docs = retrieve(query, k=5)

    if not docs:
        return "No relevant information found."

    context = "\n\n".join([d["text"] for d in docs])

    answer = generate_answer(query, context)

    return answer