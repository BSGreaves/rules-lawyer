from pathlib import Path

from app.config import settings


class ChromaStore:
    """Thin wrapper around a Chroma persistent-client collection."""

    def __init__(self, path: Path | None = None):
        self.path = path or Path(settings.chroma_path)
        self._client = None
        self._collection = None

    def get_or_create(self, rulebook_id: str) -> None:
        """Open (or create) the Chroma collection for a rulebook."""
        raise NotImplementedError

    def add(self, chunks: list[dict]) -> None:
        """Embed and insert chunks into the collection."""
        raise NotImplementedError

    def query(self, text: str, top_k: int = 10) -> list[dict]:
        """Return the top-k most similar chunks."""
        raise NotImplementedError
