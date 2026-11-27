from fastapi import APIRouter, Depends

from app.core.database import get_database
from app.core.deps import get_current_user
from app.models.user import UserInDB
from app.repositories.feedback_repository import FeedbackRepository
from app.schemas.auth import MessageResponse
from app.schemas.feedback import SubmitFeedbackRequest

router = APIRouter()


@router.post("", response_model=MessageResponse)
async def submit_feedback(
    payload: SubmitFeedbackRequest,
    current_user: UserInDB = Depends(get_current_user),
    db=Depends(get_database),
):
    repo = FeedbackRepository(db)
    await repo.create(
        {
            "user_id": current_user.id,
            "user_email": current_user.email,
            "category": payload.category,
            "message": payload.message,
            "rating": payload.rating,
            "status": "new",
        }
    )
    return MessageResponse(message="Thanks for the feedback — our team will take a look.")
