from datetime import datetime, timezone
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class RecommendationPriority(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class RecommendationInDB(BaseModel):
    id: str = Field(alias="_id")
    user_id: str
    title: str
    description: str
    potential_savings: float = 0.0
    priority: RecommendationPriority = RecommendationPriority.MEDIUM
    section: Optional[str] = None  # e.g. "80C", "80D", "HRA"
    is_dismissed: bool = False
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Config:
        populate_by_name = True
