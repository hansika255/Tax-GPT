"""
Auth endpoints: signup, OTP verification, login, Google login, password reset, token refresh.
"""
from fastapi import APIRouter, Depends, HTTPException, Request, status

from app.core.deps import get_current_user
from app.core.database import get_database
from app.core.security import create_token_pair, decode_token
from app.core.limiter import limiter
from app.models.user import UserInDB
from app.repositories.user_repository import UserRepository
from app.schemas.auth import (
    AuthResponse,
    ForgotPasswordRequest,
    GoogleAuthRequest,
    LoginRequest,
    MessageResponse,
    RefreshTokenRequest,
    ResendOtpRequest,
    ResetPasswordRequest,
    SignupRequest,
    TokenResponse,
    UserResponse,
    VerifyOtpRequest,
)
from app.services.auth_service import AuthService

router = APIRouter()


def _get_service(db=Depends(get_database)) -> AuthService:
    return AuthService(UserRepository(db))


def _to_user_response(user: UserInDB) -> UserResponse:
    return UserResponse(
        id=user.id,
        full_name=user.full_name,
        email=user.email,
        avatar_url=user.avatar_url,
        role=user.role,
        is_verified=user.is_verified,
    )


@router.post("/signup", response_model=MessageResponse, status_code=status.HTTP_201_CREATED)
@limiter.limit("10/minute")
async def signup(request: Request, payload: SignupRequest, service: AuthService = Depends(_get_service)):
    await service.signup(payload)
    return MessageResponse(message="Account created. Check your email for a verification code.")


@router.post("/verify-otp", response_model=AuthResponse)
@limiter.limit("10/minute")
async def verify_otp(request: Request, payload: VerifyOtpRequest, service: AuthService = Depends(_get_service)):
    user = await service.verify_otp(payload.email, payload.otp)
    tokens = AuthService.issue_tokens(user)
    return AuthResponse(user=_to_user_response(user), tokens=TokenResponse(**tokens))


@router.post("/resend-otp", response_model=MessageResponse)
@limiter.limit("5/minute")
async def resend_otp(request: Request, payload: ResendOtpRequest, service: AuthService = Depends(_get_service)):
    await service.resend_otp(payload.email)
    return MessageResponse(message="A new verification code has been sent.")


@router.post("/login", response_model=AuthResponse)
@limiter.limit("10/minute")
async def login(request: Request, payload: LoginRequest, service: AuthService = Depends(_get_service)):
    user = await service.login(payload.email, payload.password)
    tokens = AuthService.issue_tokens(user)
    return AuthResponse(user=_to_user_response(user), tokens=TokenResponse(**tokens))


@router.post("/google", response_model=AuthResponse)
@limiter.limit("10/minute")
async def google_login(request: Request, payload: GoogleAuthRequest, service: AuthService = Depends(_get_service)):
    user = await service.login_with_google(payload.id_token)
    tokens = AuthService.issue_tokens(user)
    return AuthResponse(user=_to_user_response(user), tokens=TokenResponse(**tokens))


@router.post("/forgot-password", response_model=MessageResponse)
@limiter.limit("5/minute")
async def forgot_password(request: Request, payload: ForgotPasswordRequest, service: AuthService = Depends(_get_service)):
    await service.forgot_password(payload.email)
    return MessageResponse(message="If an account exists for this email, a reset link has been sent.")


@router.post("/reset-password", response_model=MessageResponse)
@limiter.limit("5/minute")
async def reset_password(request: Request, payload: ResetPasswordRequest, service: AuthService = Depends(_get_service)):
    await service.reset_password(payload.token, payload.new_password)
    return MessageResponse(message="Password reset successfully. You can now log in.")


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(payload: RefreshTokenRequest):
    data = decode_token(payload.refresh_token)
    if not data or data.get("type") != "refresh":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired refresh token")
    tokens = create_token_pair(data["sub"])
    return TokenResponse(**tokens)


@router.get("/me", response_model=UserResponse)
async def get_me(current_user: UserInDB = Depends(get_current_user)):
    return _to_user_response(current_user)


@router.post("/logout", response_model=MessageResponse)
async def logout(current_user: UserInDB = Depends(get_current_user)):
    # Stateless JWT — logout is handled client-side by discarding tokens.
    # If a blocklist is needed later, insert current_user.id + token jti into a `revoked_tokens` collection here.
    return MessageResponse(message="Logged out successfully.")
