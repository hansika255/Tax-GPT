from fastapi import APIRouter, Depends, Query

from app.core.database import get_database
from app.core.deps import require_admin
from app.models.user import UserInDB
from app.repositories.admin_log_repository import AdminLogRepository
from app.repositories.chat_repository import ChatRepository
from app.repositories.document_repository import DocumentRepository
from app.repositories.feedback_repository import FeedbackRepository
from app.repositories.user_repository import UserRepository
from app.schemas.admin import (
    AdminDocumentResponse,
    AdminLogResponse,
    AdminUserResponse,
    AILogSessionResponse,
    AnalyticsResponse,
    TaxRuleSummary,
    UpdateUserRoleRequest,
)
from app.schemas.auth import MessageResponse
from app.schemas.feedback import FeedbackResponse, UpdateFeedbackStatusRequest
from app.services.admin_service import AdminService
from app.services.tax_rules_view import get_active_tax_rules_summary

router = APIRouter()


def _get_service(db=Depends(get_database)) -> AdminService:
    return AdminService(
        db,
        UserRepository(db),
        DocumentRepository(db),
        ChatRepository(db),
        FeedbackRepository(db),
        AdminLogRepository(db),
    )


@router.get("/analytics", response_model=AnalyticsResponse)
async def get_analytics(admin: UserInDB = Depends(require_admin), service: AdminService = Depends(_get_service)):
    return await service.get_analytics()


@router.get("/users", response_model=list[AdminUserResponse])
async def list_users(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    admin: UserInDB = Depends(require_admin),
    db=Depends(get_database),
):
    users = await UserRepository(db).list_all(skip=skip, limit=limit)
    return [
        AdminUserResponse(
            id=u.id,
            full_name=u.full_name,
            email=u.email,
            role=u.role,
            auth_provider=u.auth_provider,
            is_verified=u.is_verified,
            created_at=u.created_at,
            last_login_at=u.last_login_at,
        )
        for u in users
    ]


@router.patch("/users/{user_id}/role", response_model=AdminUserResponse)
async def update_user_role(
    user_id: str,
    payload: UpdateUserRoleRequest,
    admin: UserInDB = Depends(require_admin),
    service: AdminService = Depends(_get_service),
):
    updated = await service.update_user_role(admin.id, admin.email, user_id, payload.role)
    return AdminUserResponse(
        id=updated.id,
        full_name=updated.full_name,
        email=updated.email,
        role=updated.role,
        auth_provider=updated.auth_provider,
        is_verified=updated.is_verified,
        created_at=updated.created_at,
        last_login_at=updated.last_login_at,
    )


@router.delete("/users/{user_id}", response_model=MessageResponse)
async def delete_user(
    user_id: str,
    admin: UserInDB = Depends(require_admin),
    service: AdminService = Depends(_get_service),
):
    await service.delete_user(admin.id, admin.email, user_id)
    return MessageResponse(message="User deleted.")


@router.get("/documents", response_model=list[AdminDocumentResponse])
async def list_all_documents(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    admin: UserInDB = Depends(require_admin),
    db=Depends(get_database),
):
    documents = await DocumentRepository(db).list_all_admin(skip=skip, limit=limit)
    return [
        AdminDocumentResponse(
            id=d.id, user_id=d.user_id, file_name=d.file_name, document_type=d.document_type, status=d.status, uploaded_at=d.uploaded_at
        )
        for d in documents
    ]


@router.delete("/documents/{document_id}", response_model=MessageResponse)
async def delete_document(
    document_id: str,
    admin: UserInDB = Depends(require_admin),
    service: AdminService = Depends(_get_service),
):
    await service.delete_document(admin.id, admin.email, document_id)
    return MessageResponse(message="Document deleted.")


@router.get("/ai-logs", response_model=list[AILogSessionResponse])
async def list_ai_logs(admin: UserInDB = Depends(require_admin), db=Depends(get_database)):
    sessions = await ChatRepository(db).list_all_sessions(limit=100)
    return [
        AILogSessionResponse(id=s.id, user_id=s.user_id, title=s.title, message_count=len(s.messages), updated_at=s.updated_at)
        for s in sessions
    ]


@router.get("/feedback", response_model=list[FeedbackResponse])
async def list_feedback(admin: UserInDB = Depends(require_admin), db=Depends(get_database)):
    items = await FeedbackRepository(db).list_all()
    return [
        FeedbackResponse(
            id=f.id, user_email=f.user_email, category=f.category, message=f.message, rating=f.rating, status=f.status, created_at=f.created_at
        )
        for f in items
    ]


@router.patch("/feedback/{feedback_id}/status", response_model=MessageResponse)
async def update_feedback_status(
    feedback_id: str,
    payload: UpdateFeedbackStatusRequest,
    admin: UserInDB = Depends(require_admin),
    db=Depends(get_database),
):
    await FeedbackRepository(db).update_status(feedback_id, payload.status)
    return MessageResponse(message="Feedback status updated.")


@router.get("/tax-rules", response_model=TaxRuleSummary)
async def get_tax_rules(admin: UserInDB = Depends(require_admin)):
    return get_active_tax_rules_summary()


@router.get("/logs", response_model=list[AdminLogResponse])
async def list_admin_logs(admin: UserInDB = Depends(require_admin), db=Depends(get_database)):
    logs = await AdminLogRepository(db).list_recent()
    return [
        AdminLogResponse(id=l.id, admin_email=l.admin_email, action=l.action, target_type=l.target_type, target_id=l.target_id, details=l.details, created_at=l.created_at)
        for l in logs
    ]
