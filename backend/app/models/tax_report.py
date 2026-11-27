from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


class TaxReportInDB(BaseModel):
    id: str = Field(alias="_id")
    user_id: str
    financial_year: str
    calculation_input: dict[str, Any]  # the TaxCalculatorRequest used, for reproducibility
    calculation_result: dict[str, Any]  # the full TaxCalculatorResponse
    missing_documents: list[str] = Field(default_factory=list)
    recommended_actions: list[str] = Field(default_factory=list)
    generated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Config:
        populate_by_name = True
