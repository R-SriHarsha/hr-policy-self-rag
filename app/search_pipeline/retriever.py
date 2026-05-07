from app.ingestion_pipeline.mongodb_store import search_similar
from app.ingestion_pipeline.embeddings import get_embeddings


def retrieve(query: str, k: int = 5):

    embeddings = get_embeddings()
    query_vector = embeddings.embed_query(query)

    results = search_similar(query_vector, top_k=k)

    return [{"text": doc} for doc in results]