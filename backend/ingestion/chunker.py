
import hashlib

from langchain_text_splitters import RecursiveCharacterTextSplitter


def generate_file_id(filename, file_type):
    """Generate a consistent ID for a file."""
    unique_value = f"{filename}:{file_type}"

    return hashlib.sha256(
        unique_value.encode("utf-8")
    ).hexdigest()[:16]


def generate_chunk_id(file_id, source_position, chunk_index, text):
    """Generate a unique ID for each document chunk."""
    unique_value = (
        f"{file_id}:{source_position}:{chunk_index}:{text}"
    )

    return hashlib.sha256(
        unique_value.encode("utf-8")
    ).hexdigest()[:20]


def chunk_documents(documents, chunk_size=500, chunk_overlap=100):
    """
    Split extracted documents into smaller chunks.

    Each chunk receives:
    - Unique chunk ID
    - File ID
    - Filename
    - File type
    - Page number or CSV row number
    - Chunk index
    """

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "Chunk overlap must be non-negative "
            "and smaller than chunk size."
        )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    all_chunks = []

    for document in documents:

        original_text = document["text"].strip()
        original_metadata = document["metadata"].copy()

        if not original_text:
            continue

        filename = original_metadata["filename"]
        file_type = original_metadata["file_type"]

        file_id = generate_file_id(filename, file_type)

        source_position = (
            original_metadata.get("page_number")
            if original_metadata.get("page_number") is not None
            else original_metadata.get("row_number", 0)
        )

        text_chunks = splitter.split_text(original_text)

        for index, chunk_text in enumerate(text_chunks):

            chunk_id = generate_chunk_id(
                file_id,
                source_position,
                index,
                chunk_text
            )

            chunk_metadata = original_metadata.copy()

            chunk_metadata.update({
                "file_id": file_id,
                "chunk_id": chunk_id,
                "chunk_index": index,
                "total_chunks": len(text_chunks)
            })

            all_chunks.append({
                "chunk_id": chunk_id,
                "text": chunk_text,
                "metadata": chunk_metadata
            })

    return all_chunks
