"""
Thin wrapper around the OpenAI client. Kept isolated so swapping providers (or adding
LangChain's ChatOpenAI for the Phase 8 RAG chain) only touches this file.
"""
from collections.abc import AsyncGenerator

from openai import AsyncOpenAI

from app.core.config import settings

_client: AsyncOpenAI | None = None


def get_openai_client() -> AsyncOpenAI:
    global _client
    if _client is None:
        _client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
    return _client


async def stream_chat_completion(messages: list[dict[str, str]]) -> AsyncGenerator[str, None]:
    """Yields text deltas as they arrive from the model."""
    client = get_openai_client()
    stream = await client.chat.completions.create(
        model=settings.OPENAI_CHAT_MODEL,
        messages=messages,  # type: ignore[arg-type]
        stream=True,
        temperature=0.4,
    )
    async for chunk in stream:
        delta = chunk.choices[0].delta.content if chunk.choices else None
        if delta:
            yield delta
