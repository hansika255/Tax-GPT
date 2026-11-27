"""
Verifies Google ID tokens sent from the frontend (Google Identity Services).
"""
from typing import TypedDict

import httpx
from fastapi import HTTPException, status

from app.core.config import settings

GOOGLE_TOKENINFO_URL = "https://oauth2.googleapis.com/tokeninfo"


class GoogleUserInfo(TypedDict):
    google_id: str
    email: str
    full_name: str
    avatar_url: str


async def verify_google_id_token(id_token: str) -> GoogleUserInfo:
    async with httpx.AsyncClient(timeout=10.0) as client:
        resp = await client.get(GOOGLE_TOKENINFO_URL, params={"id_token": id_token})

    if resp.status_code != 200:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Google token")

    data = resp.json()

    if data.get("aud") != settings.GOOGLE_CLIENT_ID:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Google token audience mismatch")

    if data.get("email_verified") not in ("true", True):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Google email not verified")

    return GoogleUserInfo(
        google_id=data["sub"],
        email=data["email"],
        full_name=data.get("name", data["email"].split("@")[0]),
        avatar_url=data.get("picture", ""),
    )
