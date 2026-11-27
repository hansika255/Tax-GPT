"""
Ingests knowledge base articles into ChromaDB. Only runs the embedding step when an
OpenAI key is configured — without one, articles remain searchable via the repository's
keyword fallback (see retriever.py), but won't be vector-indexed.
"""
from loguru import logger

from app.ai.embeddings.embedding_service import get_embeddings_batch
from app.ai.rag.chunking import chunk_text
from app.ai.rag.vector_store import upsert_chunks
from app.models.knowledge_base import KnowledgeArticleInDB


async def ingest_article(article: KnowledgeArticleInDB) -> bool:
    """Returns True if the article was embedded and indexed, False if skipped (no API key)."""
    chunks = chunk_text(article.content)
    embeddings = await get_embeddings_batch(chunks)

    if embeddings is None:
        return False

    ids = [f"{article.id}::{i}" for i in range(len(chunks))]
    metadatas = [
        {
            "article_id": article.id,
            "title": article.title,
            "category": article.category.value,
            "section_reference": article.section_reference or "",
            "source_url": article.source_url or "",
        }
        for _ in chunks
    ]

    upsert_chunks(ids=ids, embeddings=embeddings, documents=chunks, metadatas=metadatas)
    return True


async def ingest_all_articles(articles: list[KnowledgeArticleInDB]) -> int:
    indexed_count = 0
    for article in articles:
        try:
            if await ingest_article(article):
                indexed_count += 1
        except Exception as exc:  # noqa: BLE001
            logger.error(f"Failed to ingest article '{article.title}': {exc}")
    return indexed_count
