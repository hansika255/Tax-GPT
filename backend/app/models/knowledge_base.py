from datetime import datetime, timezone
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class KnowledgeCategory(str, Enum):
    ACT_SECTION = "act_section"
    CIRCULAR = "circular"
    NOTIFICATION = "notification"
    BUDGET_UPDATE = "budget_update"
    FAQ = "faq"


class KnowledgeArticleInDB(BaseModel):
    id: str = Field(alias="_id")
    title: str
    category: KnowledgeCategory
    section_reference: Optional[str] = None  # e.g. "Section 80C"
    content: str  # full explainer text, original wording (not reproduced statute text)
    tags: list[str] = Field(default_factory=list)
    source_url: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Config:
        populate_by_name = True
