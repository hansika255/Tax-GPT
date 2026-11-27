from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.core.database import get_database
from app.core.deps import get_current_user
from app.models.user import UserInDB
from app.repositories.knowledge_base_repository import KnowledgeBaseRepository
from app.schemas.knowledge_base import ArticleListItem, ArticleResponse, SearchResponse, SeedResponse
from app.services.knowledge_base_service import KnowledgeBaseService

router = APIRouter()


def _get_service(db=Depends(get_database)) -> KnowledgeBaseService:
    return KnowledgeBaseService(KnowledgeBaseRepository(db))


def _get_repo(db=Depends(get_database)) -> KnowledgeBaseRepository:
    return KnowledgeBaseRepository(db)


@router.get("/search", response_model=SearchResponse)
async def search_knowledge_base(
    q: str = Query(..., min_length=2),
    current_user: UserInDB = Depends(get_current_user),
    service: KnowledgeBaseService = Depends(_get_service),
):
    results = await service.search(q)
    return SearchResponse(query=q, results=results, search_mode=service.search_mode)


@router.get("/articles", response_model=list[ArticleListItem])
async def list_articles(
    current_user: UserInDB = Depends(get_current_user),
    service: KnowledgeBaseService = Depends(_get_service),
):
    return await service.list_articles()


@router.get("/articles/{article_id}", response_model=ArticleResponse)
async def get_article(
    article_id: str,
    current_user: UserInDB = Depends(get_current_user),
    repo: KnowledgeBaseRepository = Depends(_get_repo),
):
    article = await repo.get_by_id(article_id)
    if not article:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Article not found")
    return ArticleResponse(
        id=article.id,
        title=article.title,
        category=article.category,
        section_reference=article.section_reference,
        content=article.content,
        tags=article.tags,
        source_url=article.source_url,
        updated_at=article.updated_at,
    )


@router.post("/seed", response_model=SeedResponse)
async def seed_knowledge_base(
    current_user: UserInDB = Depends(get_current_user),
    service: KnowledgeBaseService = Depends(_get_service),
):
    """
    Dev/admin utility: (re)loads the built-in article set into MongoDB and the vector
    index. Idempotent — safe to call again after adding new seed articles.
    """
    created, indexed = await service.seed()
    return SeedResponse(articles_created=created, articles_indexed=indexed, search_mode=service.search_mode)
