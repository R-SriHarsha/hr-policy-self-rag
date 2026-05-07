from app.ingestion_pipeline.loader import load_documents
from app.ingestion_pipeline.chunker import split_chunks
from app.ingestion_pipeline.embeddings import get_embeddings
from app.ingestion_pipeline.mongodb_store import store_embeddings


def run_ingestion():
    print(" Starting ingestion pipeline...")

    # Step 1: Load PDFs
    docs = load_documents()

    # Step 2: Chunk
    chunks = split_chunks(docs)

    # Step 3: Load embedding model
    embedding_model = get_embeddings()

    # Step 4: Store in MongoDB
    store_embeddings(chunks, embedding_model)

    print(" Ingestion completed successfully")


if __name__ == "__main__":
    run_ingestion()