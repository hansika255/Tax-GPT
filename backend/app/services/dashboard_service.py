"""
Aggregates data across tax_calculations, recommendations, documents, and notifications
into a single dashboard payload. This is a read-heavy composition layer, not owning any writes.
"""
from datetime import date

from app.models.user import UserInDB
from app.repositories.document_repository import DocumentRepository
from app.repositories.notification_repository import NotificationRepository
from app.repositories.recommendation_repository import RecommendationRepository
from app.repositories.tax_calculation_repository import TaxCalculationRepository
from app.schemas.dashboard import (
    DashboardSummaryResponse,
    DeadlineSummary,
    DocumentSummary,
    NotificationSummary,
    ProgressTracker,
    QuickAction,
    RecommendationSummary,
    TaxStatusSummary,
)
from app.utils.deadlines import get_upcoming_deadlines

DEFAULT_QUICK_ACTIONS = [
    QuickAction(label="Run tax calculator", href="/calculator", icon="calculator"),
    QuickAction(label="Ask AI assistant", href="/chat", icon="message-square"),
    QuickAction(label="Upload a document", href="/documents", icon="upload"),
    QuickAction(label="View tax report", href="/reports", icon="file-text"),
]


def _current_financial_year(today: date | None = None) -> str:
    today = today or date.today()
    start = today.year if today.month >= 4 else today.year - 1
    return f"{start}-{str(start + 1)[2:]}"


class DashboardService:
    def __init__(
        self,
        tax_calc_repo: TaxCalculationRepository,
        recommendation_repo: RecommendationRepository,
        document_repo: DocumentRepository,
        notification_repo: NotificationRepository,
    ):
        self.tax_calc_repo = tax_calc_repo
        self.recommendation_repo = recommendation_repo
        self.document_repo = document_repo
        self.notification_repo = notification_repo

    async def get_summary(self, user: UserInDB) -> DashboardSummaryResponse:
        # Latest calculation for any year: the calculator saves under the active tax-rules year,
        # which can differ from the current calendar financial year.
        tax_calc = await self.tax_calc_repo.get_latest_for_user(user.id)
        recommendations = await self.recommendation_repo.list_active_for_user(user.id, limit=5)
        documents = await self.document_repo.list_recent_for_user(user.id, limit=5)
        notifications = await self.notification_repo.list_recent_for_user(user.id, limit=8)
        unread_count = await self.notification_repo.count_unread(user.id)
        document_count = await self.document_repo.count_for_user(user.id)
        raw_deadlines = get_upcoming_deadlines()

        tax_status = None
        if tax_calc:
            better_regime_tax = min(tax_calc.tax_payable_old_regime, tax_calc.tax_payable_new_regime)
            worse_regime_tax = max(tax_calc.tax_payable_old_regime, tax_calc.tax_payable_new_regime)
            tax_status = TaxStatusSummary(
                financial_year=tax_calc.financial_year,
                gross_income=tax_calc.gross_income,
                total_deductions=tax_calc.total_deductions,
                tax_payable_old_regime=tax_calc.tax_payable_old_regime,
                tax_payable_new_regime=tax_calc.tax_payable_new_regime,
                recommended_regime=tax_calc.recommended_regime,
                savings_by_recommended=round(worse_regime_tax - better_regime_tax, 2),
                refund_estimate=tax_calc.refund_estimate,
                profile_completion_percent=tax_calc.profile_completion_percent,
            )

        profile_setup = bool(user.pan_number)
        documents_uploaded = document_count > 0
        tax_calculated = tax_calc is not None
        deductions_reviewed = len(recommendations) == 0 and tax_calculated  # no outstanding recs = reviewed
        report_generated = False  # wired up in the Reports phase

        steps_complete = sum([profile_setup, documents_uploaded, tax_calculated, deductions_reviewed, report_generated])
        completion_percent = round((steps_complete / 5) * 100)

        return DashboardSummaryResponse(
            tax_status=tax_status,
            recommendations=[
                RecommendationSummary(
                    id=r.id,
                    title=r.title,
                    description=r.description,
                    potential_savings=r.potential_savings,
                    priority=r.priority,
                    section=r.section,
                )
                for r in recommendations
            ],
            documents=[
                DocumentSummary(
                    id=d.id,
                    file_name=d.file_name,
                    document_type=d.document_type,
                    status=d.status,
                    uploaded_at=d.uploaded_at,
                )
                for d in documents
            ],
            deadlines=[
                DeadlineSummary(
                    id=d["id"],
                    title=d["title"],
                    due_date=d["due_date"],
                    category=d["category"],
                    days_remaining=d["days_remaining"],
                )
                for d in raw_deadlines
            ],
            notifications=[
                NotificationSummary(
                    id=n.id,
                    type=n.type,
                    title=n.title,
                    message=n.message,
                    is_read=n.is_read,
                    action_url=n.action_url,
                    created_at=n.created_at,
                )
                for n in notifications
            ],
            unread_notification_count=unread_count,
            progress=ProgressTracker(
                profile_setup=profile_setup,
                documents_uploaded=documents_uploaded,
                tax_calculated=tax_calculated,
                deductions_reviewed=deductions_reviewed,
                report_generated=report_generated,
                completion_percent=completion_percent,
            ),
            quick_actions=DEFAULT_QUICK_ACTIONS,
        )
