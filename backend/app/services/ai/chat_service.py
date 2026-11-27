"""
Orchestrates a chat turn: retrieves relevant knowledge base context (RAG), streams a
grounded completion, and persists both sides of the conversation — including which
knowledge base articles were cited as sources.

Falls back to a canned explanatory stream when no OpenAI key is configured, so the
feature is demonstrable without live credentials — this fallback is the only thing
that should be removed once a real OPENAI_API_KEY is set in .env.
"""
from collections.abc import AsyncGenerator
from datetime import datetime, timezone
from typing import Any

from app.ai.openai_client import stream_chat_completion
from app.ai.prompts.tax_assistant_prompt import build_messages
from app.ai.rag.retriever import retrieve
from app.core.config import settings
from app.models.chat import ChatSessionInDB
from app.repositories.chat_repository import ChatRepository
from app.repositories.knowledge_base_repository import KnowledgeBaseRepository

NO_API_KEY_FALLBACK = (
    "I'd love to help, but the AI assistant isn't fully configured yet — "
    "there's no OPENAI_API_KEY set in the backend environment. Once that's added, "
    "I'll be able to answer tax questions, cite Income Tax Act sections, and remember "
    "our conversation. In the meantime, try the Tax Calculator for a precise old vs. "
    "new regime comparison."
)


def _make_title_from_message(message: str) -> str:
    title = message.strip().split("\n")[0]
    return title[:60] + ("…" if len(title) > 60 else "")


async def _stream_fallback() -> AsyncGenerator[str, None]:
    for word in NO_API_KEY_FALLBACK.split(" "):
        yield word + " "


def _build_context_block(chunks: list) -> str:
    parts = []
    for chunk in chunks:
        ref = f" ({chunk.section_reference})" if chunk.section_reference else ""
        parts.append(f"[{chunk.title}{ref}]: {chunk.snippet}")
    return "\n\n".join(parts)


class ChatService:
    def __init__(self, chat_repo: ChatRepository, kb_repo: KnowledgeBaseRepository):
        self.chat_repo = chat_repo
        self.kb_repo = kb_repo

    async def get_or_create_session(self, user_id: str, session_id: str | None) -> ChatSessionInDB:
        if session_id:
            existing = await self.chat_repo.get_session(session_id, user_id)
            if existing:
                return existing
        return await self.chat_repo.create_session(user_id)

    async def stream_reply(self, user_id: str, session: ChatSessionInDB, user_message: str) -> AsyncGenerator[dict[str, Any], None]:
        # Persist the user's message immediately so it's not lost if streaming fails.
        await self.chat_repo.append_message(
            session.id,
            {"role": "user", "content": user_message, "sources": [], "created_at": datetime.now(timezone.utc)},
        )

        if len(session.messages) == 0:
            await self.chat_repo.update_title(session.id, _make_title_from_message(user_message))

        # RAG: retrieve grounding context from the knowledge base before calling the model.
        retrieved_chunks = await retrieve(user_message, self.kb_repo, top_k=3)
        sources = [{"title": c.title, "snippet": c.snippet, "url": c.source_url} for c in retrieved_chunks]

        yield {"type": "sources", "sources": sources}

        history = [{"role": m.role.value, "content": m.content} for m in session.messages]
        context_block = _build_context_block(retrieved_chunks) if retrieved_chunks else None
        messages = build_messages(history, user_message, context_block)

        full_reply = ""
        source: AsyncGenerator[str, None]
        source = stream_chat_completion(messages) if settings.OPENAI_API_KEY else _stream_fallback()

        async for delta in source:
            full_reply += delta
            yield {"type": "delta", "content": delta}

        await self.chat_repo.append_message(
            session.id,
            {"role": "assistant", "content": full_reply, "sources": sources, "created_at": datetime.now(timezone.utc)},
        )
