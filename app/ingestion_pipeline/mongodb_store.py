from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")
COLLECTION_NAME = os.getenv("COLLECTION_NAME")

client = MongoClient(
    MONGO_URI
)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]


def store_embeddings(chunks, embedding_model):
    docs = []

    texts = [chunk.page_content for chunk in chunks]

    print(f"Generating embeddings for {len(texts)} chunks...")

    embeddings = embedding_model.embed_documents(texts)

    for i, chunk in enumerate(chunks):
        docs.append({
            "text": chunk.page_content,      #  FIX
            "metadata": chunk.metadata,      #  ADD
            "embedding": embeddings[i]
        })

    if docs:
        collection.insert_many(docs)
        print(f" Inserted {len(docs)} documents into MongoDB")
    else:
        print(" No documents to insert")

def search_similar(query_embedding, top_k=3):
    pipeline = [
        {
            "$vectorSearch": {
                "index": "vector_index",
                "path": "embedding",
                "queryVector": query_embedding,
                "numCandidates": 100,
                "limit": top_k
            }
        },
        {
            "$project": {
                "text": 1,
                "score": {"$meta": "vectorSearchScore"}
            }
        }
    ]

    results = list(collection.aggregate(pipeline))
    return [doc["text"] for doc in results]