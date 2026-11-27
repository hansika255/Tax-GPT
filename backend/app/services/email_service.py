"""
Email delivery service using fastapi-mail (SMTP).
Used for OTP verification and password reset emails.
"""
from fastapi_mail import ConnectionConfig, FastMail, MessageSchema, MessageType
from loguru import logger

from app.core.config import settings

mail_config = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_SERVER=settings.MAIL_SERVER,
    MAIL_PORT=settings.MAIL_PORT,
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True,
)

fast_mail = FastMail(mail_config)


def _smtp_configured() -> bool:
    return bool(settings.MAIL_USERNAME and settings.MAIL_PASSWORD)



async def send_otp_email(to_email: str, full_name: str, otp: str) -> None:
    if not _smtp_configured() and settings.APP_ENV != "production":
        logger.warning(f"[DEV] SMTP not configured. OTP for {to_email}: {otp}")
        return
    html = f"""
    <div style="font-family: -apple-system, sans-serif; max-width: 480px; margin: auto;">
      <h2 style="color:#2955d8;">Verify your TaxGPT account</h2>
      <p>Hi {full_name},</p>
      <p>Your one-time verification code is:</p>
      <div style="font-size: 32px; font-weight: 700; letter-spacing: 8px; color:#152a6e; margin: 24px 0;">{otp}</div>
      <p>This code expires in 10 minutes. If you didn't request this, you can safely ignore this email.</p>
      <p style="color:#94a3b8; font-size: 12px; margin-top: 32px;">TaxGPT — AI-Powered Tax Assistant for India</p>
    </div>
    """
    message = MessageSchema(
        subject="Your TaxGPT verification code",
        recipients=[to_email],
        body=html,
        subtype=MessageType.html,
    )
    try:
        await fast_mail.send_message(message)
    except Exception as exc:  # pragma: no cover
        logger.error(f"Failed to send OTP email to {to_email}: {exc}")
        raise


async def send_password_reset_email(to_email: str, full_name: str, reset_link: str) -> None:
    if not _smtp_configured() and settings.APP_ENV != "production":
        logger.warning(f"[DEV] SMTP not configured. Password reset link for {to_email}: {reset_link}")
        return
    html = f"""
    <div style="font-family: -apple-system, sans-serif; max-width: 480px; margin: auto;">
      <h2 style="color:#2955d8;">Reset your TaxGPT password</h2>
      <p>Hi {full_name},</p>
      <p>Click the button below to reset your password. This link expires in 30 minutes.</p>
      <a href="{reset_link}" style="display:inline-block; margin-top:16px; padding:12px 24px; background:#3b6fed; color:#fff; border-radius:8px; text-decoration:none;">Reset Password</a>
      <p style="color:#94a3b8; font-size: 12px; margin-top: 32px;">If you didn't request this, you can safely ignore this email.</p>
    </div>
    """
    message = MessageSchema(
        subject="Reset your TaxGPT password",
        recipients=[to_email],
        body=html,
        subtype=MessageType.html,
    )
    try:
        await fast_mail.send_message(message)
    except Exception as exc:  # pragma: no cover
        logger.error(f"Failed to send reset email to {to_email}: {exc}")
        raise
