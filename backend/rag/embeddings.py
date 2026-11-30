
from langchain_ollama import OllamaEmbeddings
from config import EMBEDDING_MODEL, OLLAMA_BASE_URL

def get_embedding_model():
    return OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=OLLAMA_BASE_URL
    )

def generate_document_embeddings(texts):
    if not texts:
        raise ValueError("No document texts provided.")

    embeddings = get_embedding_model()
    return embeddings.embed_documents(texts)

def generate_query_embedding(question):
    if not question.strip():
        raise ValueError("Question cannot be empty.")

    embeddings = get_embedding_model()
    return embeddings.embed_query(question)
