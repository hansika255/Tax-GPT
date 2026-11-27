from mongomock_motor import AsyncMongoMockClient

from app.ai.rag.seed_data import SEED_ARTICLES
from app.repositories.knowledge_base_repository import KnowledgeBaseRepository
from app.services.knowledge_base_service import KnowledgeBaseService


async def test_ensure_ready_seeds_empty_kb_once():
    repo = KnowledgeBaseRepository(AsyncMongoMockClient()["test"])
    service = KnowledgeBaseService(repo)

    await service.ensure_ready()
    assert await repo.count() == len(SEED_ARTICLES)

    await service.ensure_ready()  # second boot must not duplicate
    assert await repo.count() == len(SEED_ARTICLES)
