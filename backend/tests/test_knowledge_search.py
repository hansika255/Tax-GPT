import pytest
from mongomock_motor import AsyncMongoMockClient

from app.ai.rag.retriever import retrieve
from app.ai.rag.seed_data import SEED_ARTICLES
from app.repositories.knowledge_base_repository import KnowledgeBaseRepository


@pytest.fixture
async def repo():
    repository = KnowledgeBaseRepository(AsyncMongoMockClient()["test"])
    for article in SEED_ARTICLES:
        await repository.insert(article)
    return repository


@pytest.mark.parametrize(
    "query, expected_title_fragment",
    [
        ("How much can I save under Section 80C?", "Section 80C"),
        ("Can I claim HRA if I pay rent?", "HRA exemption"),
        ("What happens if I miss the ITR deadline?", "ITR filing deadlines"),
        ("Do I need to pay advance tax as a freelancer?", "Advance tax"),
    ],
)
async def test_keyword_fallback_returns_relevant_top_result(repo, query, expected_title_fragment):
    results = await retrieve(query, repo, top_k=2)
    assert results, "expected at least one result"
    assert expected_title_fragment in results[0].title
