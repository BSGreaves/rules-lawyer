def validate_citations(answer: str, chunks: list[dict]) -> tuple[str, list[dict]]:
    """Check that every citation in the answer maps to a real chunk.

    Returns the (possibly annotated) answer and a list of validated citations.
    Strips or flags any invented citations that have no matching chunk.
    """
    raise NotImplementedError
