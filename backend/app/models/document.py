from datetime import datetime, timezone
from enum import Enum
from typing import Any, Optional

from pydantic import BaseModel, Field


class DocumentType(str, Enum):
    FORM_16 = "form_16"
    SALARY_SLIP = "salary_slip"
    AIS = "ais"
    TIS = "tis"
    BANK_STATEMENT = "bank_statement"
    INVESTMENT_PROOF = "investment_proof"
    CAPITAL_GAINS_REPORT = "capital_gains_report"
    OTHER = "other"


class DocumentStatus(str, Enum):
    UPLOADED = "uploaded"
    PROCESSING = "processing"
    PROCESSED = "processed"
    FAILED = "failed"


class DocumentInDB(BaseModel):
    id: str = Field(alias="_id")
    user_id: str
    file_name: str
    document_type: DocumentType
    status: DocumentStatus = DocumentStatus.UPLOADED
    file_url: Optional[str] = None
    file_size_kb: Optional[int] = None
    extracted_fields: dict[str, Any] = Field(default_factory=dict)
    warnings: list[str] = Field(default_factory=list)
    extracted_summary: Optional[str] = None
    uploaded_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Config:
        populate_by_name = True
