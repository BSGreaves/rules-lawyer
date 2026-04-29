import pytest

from app.pipeline.chunk import chunk_pages


def test_chunk_pages_not_implemented():
    with pytest.raises(NotImplementedError):
        chunk_pages([{"page": 1, "text": "Some rules text."}])
