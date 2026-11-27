from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel


class TaxStatusSummary(BaseModel):
    financial_year: str
    gross_income: float
    total_deductions: float
    tax_payable_old_regime: float
    tax_payable_new_regime: float
    recommended_regime: Optional[str]
    savings_by_recommended: float
    refund_estimate: float
    profile_completion_percent: int


class RecommendationSummary(BaseModel):
    id: str
    title: str
    description: str
    potential_savings: float
    priority: str
    section: Optional[str]


class DocumentSummary(BaseModel):
    id: str
    file_name: str
    document_type: str
    status: str
    uploaded_at: datetime


class DeadlineSummary(BaseModel):
    id: str
    title: str
    due_date: date
    category: str  # "itr" | "advance_tax" | "tds" | "gst"
    days_remaining: int


class NotificationSummary(BaseModel):
    id: str
    type: str
    title: str
    message: str
    is_read: bool
    action_url: Optional[str]
    created_at: datetime


class ProgressTracker(BaseModel):
    profile_setup: bool
    documents_uploaded: bool
    tax_calculated: bool
    deductions_reviewed: bool
    report_generated: bool
    completion_percent: int


class QuickAction(BaseModel):
    label: str
    href: str
    icon: str


class DashboardSummaryResponse(BaseModel):
    tax_status: Optional[TaxStatusSummary]
    recommendations: list[RecommendationSummary]
    documents: list[DocumentSummary]
    deadlines: list[DeadlineSummary]
    notifications: list[NotificationSummary]
    unread_notification_count: int
    progress: ProgressTracker
    quick_actions: list[QuickAction]
