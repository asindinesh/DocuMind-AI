
import os

from langchain_chroma import Chroma
from rag.embeddings import get_embedding_model


# Store the database inside the backend folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CHROMA_DB_DIR = os.path.join(BASE_DIR, "chroma_db")

COLLECTION_NAME = "rag_document_collection"


def get_vector_store():
    """Connect to the persistent ChromaDB collection."""

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embedding_model(),
        persist_directory=CHROMA_DB_DIR
    )


def add_chunks_to_vector_store(chunks):
    """Store document chunks and their metadata."""

    if not chunks:
        raise ValueError("No chunks provided.")

    vector_store = get_vector_store()

    texts = [chunk["text"] for chunk in chunks]
    ids = [chunk["chunk_id"] for chunk in chunks]

    metadatas = []

    for chunk in chunks:
        # ChromaDB does not accept None metadata values.
        metadata = {
            key: value
            for key, value in chunk["metadata"].items()
            if value is not None
        }
        metadatas.append(metadata)

    vector_store.add_texts(
        texts=texts,
        metadatas=metadatas,
        ids=ids
    )

    return vector_store


def search_similar_chunks(question, k=3):
    """Find the most relevant chunks for a question."""

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    vector_store = get_vector_store()

    return vector_store.similarity_search_with_score(
        question,
        k=k
    )
