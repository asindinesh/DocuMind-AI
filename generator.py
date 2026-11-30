
from langchain_ollama import ChatOllama

from config import LLM_MODEL, OLLAMA_BASE_URL
from rag.retriever import (
    retrieve_relevant_chunks,
    format_retrieved_context
)


def get_llm():
    return ChatOllama(
        model=LLM_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=0
    )


def generate_answer(question):
    """
    Generate an answer using retrieved document context.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    # Retrieve relevant document chunks
    retrieved_chunks = retrieve_relevant_chunks(
        question,
        k=3
    )

    if not retrieved_chunks:
        return {
            "answer": "I could not find relevant information in the uploaded documents.",
            "sources": []
        }

    # Format context
    context = format_retrieved_context(retrieved_chunks)

    # Create prompt
    prompt = f"""
You are a helpful document question-answering assistant.

Answer the user's question using ONLY the information
provided in the document context below.

Rules:
1. Do not use outside knowledge.
2. Do not invent facts.
3. If the answer is not available in the context,
   clearly say that the uploaded documents do not contain
   enough information.
4. Write a clear and simple answer.
5. Refer to supporting sources using [SOURCE 1],
   [SOURCE 2], etc., when appropriate.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    # Generate answer using local Ollama model
    llm = get_llm()

    response = llm.invoke(prompt)

    # Prepare source information from actual retrieved chunks
    sources = [
        {
            "filename": chunk["source"]["filename"],
            "file_type": chunk["source"]["file_type"],
            "page_number": chunk["source"]["page_number"],
            "row_number": chunk["source"]["row_number"],
            "chunk_id": chunk["source"]["chunk_id"],
            "text": chunk["text"]
        }
        for chunk in retrieved_chunks
    ]

    return {
        "answer": response.content,
        "sources": sources
    }
