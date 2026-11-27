from datetime import datetime, timezone
from typing import Any, Optional

from pydantic import BaseModel, Field


class AdminLogInDB(BaseModel):
    id: str = Field(alias="_id")
    admin_user_id: str
    admin_email: str
    action: str  # e.g. "update_user_role", "delete_user", "delete_document"
    target_type: str  # "user" | "document" | "feedback"
    target_id: str
    details: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Config:
        populate_by_name = True
