"""
Wraps OpenAI's embedding endpoint. Returns None when no API key is configured, rather
than faking a vector — a fabricated embedding would produce meaningless nearest-neighbor
results while looking like real semantic search. Callers (retriever.py) use that None to
fall back to keyword search instead.
"""
from app.ai.openai_client import get_openai_client
from app.core.config import settings


async def get_embedding(text: str) -> list[float] | None:
    if not settings.OPENAI_API_KEY:
        return None

    client = get_openai_client()
    response = await client.embeddings.create(model=settings.OPENAI_EMBEDDING_MODEL, input=text)
    return response.data[0].embedding


async def get_embeddings_batch(texts: list[str]) -> list[list[float]] | None:
    if not settings.OPENAI_API_KEY:
        return None
    if not texts:
        return []

    client = get_openai_client()
    response = await client.embeddings.create(model=settings.OPENAI_EMBEDDING_MODEL, input=texts)
    return [item.embedding for item in response.data]
