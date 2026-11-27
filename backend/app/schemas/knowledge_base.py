from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class SearchResultItem(BaseModel):
    article_id: str
    title: str
    snippet: str
    section_reference: Optional[str]
    category: str
    source_url: Optional[str]


class SearchResponse(BaseModel):
    query: str
    results: list[SearchResultItem]
    search_mode: str  # "vector" | "keyword"


class ArticleResponse(BaseModel):
    id: str
    title: str
    category: str
    section_reference: Optional[str]
    content: str
    tags: list[str]
    source_url: Optional[str]
    updated_at: datetime


class ArticleListItem(BaseModel):
    id: str
    title: str
    category: str
    section_reference: Optional[str]
    tags: list[str]


class SeedResponse(BaseModel):
    articles_created: int
    articles_indexed: int
    search_mode: str
