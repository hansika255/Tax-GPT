from loguru import logger

from app.ai.rag.ingestion import ingest_all_articles
from app.ai.rag import vector_store
from app.ai.rag.retriever import retrieve
from app.ai.rag.seed_data import SEED_ARTICLES
from app.core.config import settings
from app.models.knowledge_base import KnowledgeArticleInDB
from app.repositories.knowledge_base_repository import KnowledgeBaseRepository
from app.schemas.knowledge_base import ArticleListItem, SearchResultItem


class KnowledgeBaseService:
    def __init__(self, repo: KnowledgeBaseRepository):
        self.repo = repo

    @property
    def search_mode(self) -> str:
        return "vector" if settings.OPENAI_API_KEY else "keyword"

    async def ensure_ready(self) -> None:
        """
        Called on every startup. Seeds the knowledge base on first boot, and rebuilds the vector
        index from MongoDB whenever it's empty (Render's disk is ephemeral, so the Chroma index
        disappears on each redeploy while the MongoDB content survives).
        """
        if await self.repo.count() == 0:
            created, indexed = await self.seed()
            logger.info(f"Knowledge base seeded on first boot: {created} articles, {indexed} indexed.")
        elif settings.OPENAI_API_KEY and vector_store.count() == 0:
            indexed = await ingest_all_articles(await self.repo.list_all())
            logger.info(f"Vector index rebuilt from MongoDB: {indexed} articles indexed.")

    async def seed(self) -> tuple[int, int]:
        """Idempotent: clears and reloads the seed set. Safe to call repeatedly in dev."""
        await self.repo.delete_all()

        created: list[KnowledgeArticleInDB] = []
        for article_data in SEED_ARTICLES:
            article = await self.repo.insert(article_data)
            created.append(article)

        indexed_count = await ingest_all_articles(created)
        return len(created), indexed_count

    async def search(self, query_text: str, top_k: int = 4) -> list[SearchResultItem]:
        chunks = await retrieve(query_text, self.repo, top_k=top_k)
        if not chunks:
            return []

        articles_by_id = {a.id: a for a in await self.repo.get_many_by_ids([c.article_id for c in chunks])}

        results = []
        for chunk in chunks:
            article = articles_by_id.get(chunk.article_id)
            results.append(
                SearchResultItem(
                    article_id=chunk.article_id,
                    title=chunk.title,
                    snippet=chunk.snippet,
                    section_reference=chunk.section_reference,
                    category=article.category.value if article else "faq",
                    source_url=chunk.source_url,
                )
            )
        return results

    async def list_articles(self) -> list[ArticleListItem]:
        articles = await self.repo.list_all()
        return [
            ArticleListItem(id=a.id, title=a.title, category=a.category, section_reference=a.section_reference, tags=a.tags)
            for a in articles
        ]
