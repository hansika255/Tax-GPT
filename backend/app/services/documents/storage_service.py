"""
Handles persisting uploaded document files. Uses Cloudinary in production; falls back
to local disk storage under /tmp/taxgpt_uploads when Cloudinary isn't configured, so
uploads are testable without live cloud credentials (same pattern as the Phase 6
OpenAI fallback).
"""
import os
import uuid
from pathlib import Path

import cloudinary
import cloudinary.uploader

from app.core.config import settings

LOCAL_UPLOAD_DIR = Path("/tmp/taxgpt_uploads")

_cloudinary_configured = False


def _ensure_cloudinary_configured() -> bool:
    global _cloudinary_configured
    if not settings.CLOUDINARY_CLOUD_NAME:
        return False
    if not _cloudinary_configured:
        cloudinary.config(
            cloud_name=settings.CLOUDINARY_CLOUD_NAME,
            api_key=settings.CLOUDINARY_API_KEY,
            api_secret=settings.CLOUDINARY_API_SECRET,
            secure=True,
        )
        _cloudinary_configured = True
    return True


async def store_file(file_bytes: bytes, file_name: str, user_id: str) -> str:
    """Returns a URL the document can be viewed/downloaded from."""
    if _ensure_cloudinary_configured():
        result = cloudinary.uploader.upload(
            file_bytes,
            resource_type="auto",
            folder=f"taxgpt/{user_id}",
            public_id=f"{uuid.uuid4().hex}_{Path(file_name).stem}",
            overwrite=False,
        )
        return result["secure_url"]

    # Local fallback for development without Cloudinary credentials.
    user_dir = LOCAL_UPLOAD_DIR / user_id
    user_dir.mkdir(parents=True, exist_ok=True)
    safe_name = f"{uuid.uuid4().hex}_{Path(file_name).name}"
    file_path = user_dir / safe_name
    file_path.write_bytes(file_bytes)
    return f"local://{file_path}"


def is_using_cloudinary() -> bool:
    return bool(settings.CLOUDINARY_CLOUD_NAME)
