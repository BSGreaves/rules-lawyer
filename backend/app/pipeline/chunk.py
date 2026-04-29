def chunk_pages(pages: list[dict]) -> list[dict]:
    """Split pages into retrievable chunks, preserving section context.

    Each chunk: {"text": str, "page": int, "section": str, "chunk_id": str}
    """
    raise NotImplementedError
