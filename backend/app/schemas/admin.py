from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel


class AdminUserResponse(BaseModel):
    id: str
    full_name: str
    email: str
    role: str
    auth_provider: str
    is_verified: bool
    created_at: datetime
    last_login_at: Optional[datetime]


class UpdateUserRoleRequest(BaseModel):
    role: str  # "user" | "admin"


class AdminDocumentResponse(BaseModel):
    id: str
    user_id: str
    file_name: str
    document_type: str
    status: str
    uploaded_at: datetime


class AILogSessionResponse(BaseModel):
    id: str
    user_id: str
    title: str
    message_count: int
    updated_at: datetime


class AnalyticsResponse(BaseModel):
    total_users: int
    new_users_last_7_days: int
    total_documents: int
    total_chat_sessions: int
    total_chat_messages: int
    total_reports_generated: int
    total_feedback_submitted: int


class AdminLogResponse(BaseModel):
    id: str
    admin_email: str
    action: str
    target_type: str
    target_id: str
    details: dict[str, Any]
    created_at: datetime


class TaxRuleSummary(BaseModel):
    financial_year: str
    old_regime_slabs: list[dict[str, Any]]
    new_regime_slabs: list[dict[str, Any]]
    deduction_caps: dict[str, float]
    capital_gains: dict[str, float]
