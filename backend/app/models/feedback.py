from datetime import datetime, timezone
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class FeedbackCategory(str, Enum):
    BUG = "bug"
    FEATURE_REQUEST = "feature_request"
    AI_ACCURACY = "ai_accuracy"
    GENERAL = "general"


class FeedbackStatus(str, Enum):
    NEW = "new"
    REVIEWED = "reviewed"
    RESOLVED = "resolved"


class FeedbackInDB(BaseModel):
    id: str = Field(alias="_id")
    user_id: str
    user_email: str
    category: FeedbackCategory
    message: str
    rating: Optional[int] = None  # 1-5, optional
    status: FeedbackStatus = FeedbackStatus.NEW
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Config:
        populate_by_name = True
