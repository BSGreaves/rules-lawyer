from pathlib import Path


def pdf_to_pages(path: Path) -> list[dict]:
    """Extract text from a PDF, one dict per page.

    Returns: [{"page": int, "text": str}, ...]
    """
    raise NotImplementedError


def hash_pdf(path: Path) -> str:
    """Return a stable SHA-256 hex digest for deduplication."""
    raise NotImplementedError
