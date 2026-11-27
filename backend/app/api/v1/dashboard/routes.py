from fastapi import APIRouter, Depends

from app.core.database import get_database
from app.core.deps import get_current_user
from app.models.user import UserInDB
from app.repositories.document_repository import DocumentRepository
from app.repositories.notification_repository import NotificationRepository
from app.repositories.recommendation_repository import RecommendationRepository
from app.repositories.tax_calculation_repository import TaxCalculationRepository
from app.schemas.dashboard import DashboardSummaryResponse
from app.schemas.auth import MessageResponse
from app.services.dashboard_service import DashboardService

router = APIRouter()


def _get_service(db=Depends(get_database)) -> DashboardService:
    return DashboardService(
        TaxCalculationRepository(db),
        RecommendationRepository(db),
        DocumentRepository(db),
        NotificationRepository(db),
    )


@router.get("/summary", response_model=DashboardSummaryResponse)
async def get_dashboard_summary(
    current_user: UserInDB = Depends(get_current_user),
    service: DashboardService = Depends(_get_service),
):
    return await service.get_summary(current_user)


@router.post("/notifications/{notification_id}/read", response_model=MessageResponse)
async def mark_notification_read(
    notification_id: str,
    current_user: UserInDB = Depends(get_current_user),
    db=Depends(get_database),
):
    await NotificationRepository(db).mark_as_read(notification_id, current_user.id)
    return MessageResponse(message="Notification marked as read.")
