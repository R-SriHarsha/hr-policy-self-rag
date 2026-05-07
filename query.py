from app.search_pipeline.self_rag.pipeline import run_self_rag

if __name__ == "__main__":
    while True:
        query = input("\nAsk a question (or type 'exit'): ")

        if query.lower() == "exit":
            break

        response = run_self_rag(query, max_retries=5)

        print("\n Answer:")
        print(response)