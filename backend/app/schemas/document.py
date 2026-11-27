from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel


class DocumentResponse(BaseModel):
    id: str
    file_name: str
    document_type: str
    status: str
    file_url: Optional[str]
    file_size_kb: Optional[int]
    extracted_fields: dict[str, Any]
    warnings: list[str]
    extracted_summary: Optional[str]
    uploaded_at: datetime


class DocumentListItem(BaseModel):
    id: str
    file_name: str
    document_type: str
    status: str
    uploaded_at: datetime
