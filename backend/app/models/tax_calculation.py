from datetime import datetime, timezone
from typing import Optional

from pydantic import BaseModel, Field


class TaxCalculationInDB(BaseModel):
    id: str = Field(alias="_id")
    user_id: str
    financial_year: str  # e.g. "2026-27"
    gross_income: float = 0.0
    total_deductions: float = 0.0
    taxable_income_old_regime: float = 0.0
    taxable_income_new_regime: float = 0.0
    tax_payable_old_regime: float = 0.0
    tax_payable_new_regime: float = 0.0
    recommended_regime: Optional[str] = None  # "old" | "new"
    tds_paid: float = 0.0
    refund_estimate: float = 0.0
    profile_completion_percent: int = 0
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Config:
        populate_by_name = True
