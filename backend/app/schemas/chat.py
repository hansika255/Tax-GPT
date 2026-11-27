from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class SourceReferenceResponse(BaseModel):
    title: str
    snippet: str
    url: Optional[str] = None


class ChatMessageResponse(BaseModel):
    role: str
    content: str
    sources: list[SourceReferenceResponse] = []
    created_at: datetime


class ChatSessionSummary(BaseModel):
    id: str
    title: str
    updated_at: datetime
    last_message_preview: Optional[str] = None


class ChatSessionDetail(BaseModel):
    id: str
    title: str
    messages: list[ChatMessageResponse]
    created_at: datetime
    updated_at: datetime


class SendMessageRequest(BaseModel):
    message: str
    session_id: Optional[str] = None  # if omitted, a new session is created
