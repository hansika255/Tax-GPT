from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class SubmitFeedbackRequest(BaseModel):
    category: str  # "bug" | "feature_request" | "ai_accuracy" | "general"
    message: str = Field(min_length=5, max_length=2000)
    rating: Optional[int] = Field(default=None, ge=1, le=5)


class FeedbackResponse(BaseModel):
    id: str
    user_email: str
    category: str
    message: str
    rating: Optional[int]
    status: str
    created_at: datetime


class UpdateFeedbackStatusRequest(BaseModel):
    status: str  # "new" | "reviewed" | "resolved"
