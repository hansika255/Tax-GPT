"""
Auth business logic: signup, OTP verification, login, password reset, Google login.
Routes stay thin — all decisions live here.
"""
import secrets
from datetime import datetime, timedelta, timezone

from fastapi import HTTPException, status

from app.core.config import settings
from app.core.security import (
    create_token_pair,
    generate_otp,
    hash_password,
    verify_password,
)
from app.models.user import AuthProvider, UserInDB
from app.repositories.user_repository import UserRepository
from app.schemas.auth import SignupRequest
from app.services.email_service import send_otp_email, send_password_reset_email
from app.services.google_oauth_service import verify_google_id_token

OTP_TTL_MINUTES = 10
RESET_TOKEN_TTL_MINUTES = 30


class AuthService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def signup(self, payload: SignupRequest) -> UserInDB:
        existing = await self.user_repo.get_by_email(payload.email)
        if existing:
            if existing.is_verified:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")
            # Unverified account retrying signup — refresh their OTP instead of erroring.
            await self._issue_otp(existing)
            return existing

        user = await self.user_repo.create(
            {
                "full_name": payload.full_name,
                "email": payload.email,
                "hashed_password": hash_password(payload.password),
                "auth_provider": AuthProvider.EMAIL,
                "is_verified": False,
            }
        )
        await self._issue_otp(user)
        return user

    async def _issue_otp(self, user: UserInDB) -> None:
        otp = generate_otp()
        expires_at = datetime.now(timezone.utc) + timedelta(minutes=OTP_TTL_MINUTES)
        await self.user_repo.set_otp(user.email, otp, expires_at)
        await send_otp_email(user.email, user.full_name, otp)

    async def resend_otp(self, email: str) -> None:
        user = await self.user_repo.get_by_email(email)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No account found for this email")
        if user.is_verified:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Account already verified")
        await self._issue_otp(user)

    async def verify_otp(self, email: str, otp: str) -> UserInDB:
        user = await self.user_repo.get_by_email(email)
        if not user or not user.otp_code:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No pending verification for this email")

        if user.otp_expires_at and user.otp_expires_at.replace(tzinfo=timezone.utc) < datetime.now(timezone.utc):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="OTP has expired, please request a new one")

        if user.otp_code != otp:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect OTP")

        await self.user_repo.clear_otp(user.id)
        return await self.user_repo.get_by_id(user.id)  # type: ignore[return-value]

    async def login(self, email: str, password: str) -> UserInDB:
        user = await self.user_repo.get_by_email(email)
        if not user or user.auth_provider != AuthProvider.EMAIL or not user.hashed_password:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

        if not verify_password(password, user.hashed_password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

        if not user.is_verified:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Please verify your email before logging in")

        await self.user_repo.touch_last_login(user.id)
        return user

    async def login_with_google(self, id_token: str) -> UserInDB:
        info = await verify_google_id_token(id_token)

        user = await self.user_repo.get_by_google_id(info["google_id"])
        if not user:
            existing_email_user = await self.user_repo.get_by_email(info["email"])
            if existing_email_user:
                # Link Google identity to an existing email/password account.
                user = await self.user_repo.update(
                    existing_email_user.id,
                    {"google_id": info["google_id"], "avatar_url": info["avatar_url"], "is_verified": True},
                )
            else:
                user = await self.user_repo.create(
                    {
                        "full_name": info["full_name"],
                        "email": info["email"],
                        "google_id": info["google_id"],
                        "avatar_url": info["avatar_url"],
                        "auth_provider": AuthProvider.GOOGLE,
                        "is_verified": True,
                    }
                )

        await self.user_repo.touch_last_login(user.id)  # type: ignore[union-attr]
        return user  # type: ignore[return-value]

    async def forgot_password(self, email: str) -> None:
        user = await self.user_repo.get_by_email(email)
        if not user:
            # Don't leak account existence.
            return
        token = secrets.token_urlsafe(32)
        expires_at = datetime.now(timezone.utc) + timedelta(minutes=RESET_TOKEN_TTL_MINUTES)
        await self.user_repo.set_reset_token(email, token, expires_at)
        frontend_base = settings.FRONTEND_URL.split(",")[0].strip().rstrip("/")
        reset_link = f"{frontend_base}/reset-password?token={token}"
        await send_password_reset_email(user.email, user.full_name, reset_link)

    async def reset_password(self, token: str, new_password: str) -> None:
        user = await self.user_repo.get_by_reset_token(token)
        if not user or not user.reset_token_expires_at:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid or expired reset link")

        if user.reset_token_expires_at.replace(tzinfo=timezone.utc) < datetime.now(timezone.utc):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Reset link has expired")

        await self.user_repo.update_password(user.id, hash_password(new_password))

    @staticmethod
    def issue_tokens(user: UserInDB) -> dict[str, str]:
        return create_token_pair(user.id, extra_claims={"role": user.role})
