import pytest

from app.core.config import settings
from app.services import email_service


async def test_otp_email_does_not_crash_without_smtp_in_dev(monkeypatch):
    monkeypatch.setattr(settings, "MAIL_USERNAME", "")
    monkeypatch.setattr(settings, "APP_ENV", "development")
    await email_service.send_otp_email("a@b.com", "A", "123456")  # logs instead of raising


async def test_otp_email_still_attempts_delivery_in_production(monkeypatch):
    monkeypatch.setattr(settings, "MAIL_USERNAME", "")
    monkeypatch.setattr(settings, "APP_ENV", "production")

    async def boom(*a, **k):
        raise RuntimeError("smtp down")

    monkeypatch.setattr(email_service.fast_mail, "send_message", boom)
    with pytest.raises(RuntimeError):
        await email_service.send_otp_email("a@b.com", "A", "123456")
