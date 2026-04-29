from app.stores.vector_store import ChromaStore


def retrieve(query: str, store: ChromaStore, top_k: int = 10) -> list[dict]:
    """Hybrid retrieval: vector search + BM25, then Cohere rerank.

    Returns top-k chunks sorted by relevance.
    """
    raise NotImplementedError
