
from rag.vector_store import search_similar_chunks


def retrieve_relevant_chunks(question, k=3):
    """
    Retrieve the most relevant document chunks
    for a user's question.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    results = search_similar_chunks(question, k=k)

    retrieved_chunks = []

    for document, score in results:

        metadata = document.metadata

        source = {
            "filename": metadata.get("filename", "Unknown"),
            "file_type": metadata.get("file_type", "Unknown"),
            "page_number": metadata.get("page_number"),
            "row_number": metadata.get("row_number"),
            "chunk_id": metadata.get("chunk_id", "Unknown"),
            "chunk_index": metadata.get("chunk_index"),
        }

        retrieved_chunks.append({
            "text": document.page_content,
            "source": source,
            "distance": float(score)
        })

    return retrieved_chunks


def format_retrieved_context(retrieved_chunks):
    """
    Convert retrieved chunks into readable context
    for the local language model.
    """

    if not retrieved_chunks:
        return "No relevant information was found."

    context_parts = []

    for index, chunk in enumerate(retrieved_chunks, start=1):

        source = chunk["source"]

        location = ""

        if source["page_number"] is not None:
            location = f"Page: {source['page_number']}"

        elif source["row_number"] is not None:
            location = f"Row: {source['row_number']}"

        context_parts.append(
            f"""
[SOURCE {index}]
Filename: {source['filename']}
File type: {source['file_type']}
{location}
Chunk ID: {source['chunk_id']}

Content:
{chunk['text']}
"""
        )

    return "\n".join(context_parts)
