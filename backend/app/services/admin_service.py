"""
Orchestrates admin-only operations. Every mutating action (role change, deletion) is
recorded to the admin_logs collection for audit purposes.
"""
from datetime import datetime, timedelta, timezone

from fastapi import HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.repositories.admin_log_repository import AdminLogRepository
from app.repositories.chat_repository import ChatRepository
from app.repositories.document_repository import DocumentRepository
from app.repositories.feedback_repository import FeedbackRepository
from app.repositories.tax_report_repository import TaxReportRepository
from app.repositories.user_repository import UserRepository


class AdminService:
    def __init__(
        self,
        db: AsyncIOMotorDatabase,
        user_repo: UserRepository,
        document_repo: DocumentRepository,
        chat_repo: ChatRepository,
        feedback_repo: FeedbackRepository,
        admin_log_repo: AdminLogRepository,
    ):
        self.db = db
        self.user_repo = user_repo
        self.document_repo = document_repo
        self.chat_repo = chat_repo
        self.feedback_repo = feedback_repo
        self.admin_log_repo = admin_log_repo

    async def get_analytics(self) -> dict:
        seven_days_ago = datetime.now(timezone.utc) - timedelta(days=7)

        return {
            "total_users": await self.user_repo.count_all(),
            "new_users_last_7_days": await self.user_repo.count_signups_since(seven_days_ago),
            "total_documents": await self.document_repo.count_all(),
            "total_chat_sessions": await self.chat_repo.count_all_sessions(),
            "total_chat_messages": await self.chat_repo.count_all_messages(),
            "total_reports_generated": await self.db["tax_reports"].count_documents({}),
            "total_feedback_submitted": await self.feedback_repo.count(),
        }

    async def update_user_role(self, admin_user_id: str, admin_email: str, target_user_id: str, new_role: str):
        if new_role not in ("user", "admin"):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid role")

        updated_user = await self.user_repo.update_role(target_user_id, new_role)
        if not updated_user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

        await self.admin_log_repo.record(
            {
                "admin_user_id": admin_user_id,
                "admin_email": admin_email,
                "action": "update_user_role",
                "target_type": "user",
                "target_id": target_user_id,
                "details": {"new_role": new_role},
            }
        )
        return updated_user

    async def delete_user(self, admin_user_id: str, admin_email: str, target_user_id: str) -> None:
        if target_user_id == admin_user_id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="You cannot delete your own account here.")

        await self.user_repo.delete_user(target_user_id)
        await self.admin_log_repo.record(
            {
                "admin_user_id": admin_user_id,
                "admin_email": admin_email,
                "action": "delete_user",
                "target_type": "user",
                "target_id": target_user_id,
                "details": {},
            }
        )

    async def delete_document(self, admin_user_id: str, admin_email: str, document_id: str) -> None:
        await self.document_repo.delete_admin(document_id)
        await self.admin_log_repo.record(
            {
                "admin_user_id": admin_user_id,
                "admin_email": admin_email,
                "action": "delete_document",
                "target_type": "document",
                "target_id": document_id,
                "details": {},
            }
        )
