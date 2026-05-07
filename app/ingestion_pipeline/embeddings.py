from langchain_huggingface import HuggingFaceEmbeddings


EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def get_embeddings():
    
    print(f"Loading embedding model: {EMBEDDING_MODEL_NAME}")

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL_NAME
    )

    return embeddings


def embed_query(query: str, embeddings=None):
    if embeddings is None:
        embeddings = get_embeddings()

    return embeddings.embed_query(query)