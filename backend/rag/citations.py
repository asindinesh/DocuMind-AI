
def build_citations(sources):
    """
    Build structured citations from actual retrieved
    document chunks.
    """

    citations = []

    for index, source in enumerate(sources, start=1):

        citation = {
            "source_number": index,
            "filename": source.get("filename"),
            "file_type": source.get("file_type"),
            "page_number": source.get("page_number"),
            "row_number": source.get("row_number"),
            "chunk_id": source.get("chunk_id"),
            "quoted_text": source.get("text")
        }

        citations.append(citation)

    return citations


def validate_citations(citations, sources):
    """
    Ensure every citation refers to an actual
    retrieved source chunk.
    """

    valid_chunk_ids = {
        source.get("chunk_id")
        for source in sources
    }

    for citation in citations:

        if citation.get("chunk_id") not in valid_chunk_ids:
            return False

    return True
