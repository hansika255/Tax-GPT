from datetime import datetime
from typing import Any

from pydantic import BaseModel

from app.schemas.tax_calculator import TaxCalculatorRequest, TaxCalculatorResponse


class GenerateReportRequest(BaseModel):
    calculation_input: TaxCalculatorRequest


class TaxReportSummary(BaseModel):
    id: str
    financial_year: str
    recommended_regime: str
    total_tax_payable: float
    generated_at: datetime


class TaxReportDetail(BaseModel):
    id: str
    financial_year: str
    calculation_result: TaxCalculatorResponse
    missing_documents: list[str]
    recommended_actions: list[str]
    generated_at: datetime
