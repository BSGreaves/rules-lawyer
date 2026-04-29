from app.config import settings


def generate_answer(question: str, chunks: list[dict], model: str | None = None) -> str:
    """Generate a cited answer grounded in the provided chunks.

    Uses litellm so any supported provider works; defaults to settings.llm_model
    (claude-sonnet-4-6).
    """
    raise NotImplementedError
