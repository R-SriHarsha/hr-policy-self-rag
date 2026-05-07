import os
from typing import List
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from app.config import RAW_DATA_PATH


def load_documents() -> List[Document]:

    if not os.path.exists(RAW_DATA_PATH):
        raise FileNotFoundError(f"Raw data path not found: {RAW_DATA_PATH}")

    documents = []

    pdf_files = [f for f in os.listdir(RAW_DATA_PATH) if f.endswith(".pdf")]

    if not pdf_files:
        raise ValueError("No PDF files found in data/raw")

    print(f"Found {len(pdf_files)} PDF(s)")

    for file in pdf_files:
        file_path = os.path.join(RAW_DATA_PATH, file)

        try:
            print(f"Loading: {file}")

            loader = PyPDFLoader(file_path)
            docs = loader.load()

            # Add metadata (VERY useful for RAG)
            for doc in docs:
                doc.metadata["source"] = file

            documents.extend(docs)

        except Exception as e:
            print(f"Error loading {file}: {e}")

    print(f"Total documents loaded: {len(documents)}")

    return documents