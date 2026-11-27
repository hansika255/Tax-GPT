"""
Data access layer for the `users` collection.
Keeps raw Mongo queries out of services/routes.
"""
from datetime import datetime, timezone
from typing import Any, Optional

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.user import UserInDB


def _serialize(doc: dict[str, Any]) -> dict[str, Any]:
    doc = dict(doc)
    doc["_id"] = str(doc["_id"])
    return doc


class UserRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["users"]

    async def get_by_email(self, email: str) -> Optional[UserInDB]:
        doc = await self.collection.find_one({"email": email.lower()})
        return UserInDB(**_serialize(doc)) if doc else None

    async def get_by_id(self, user_id: str) -> Optional[UserInDB]:
        if not ObjectId.is_valid(user_id):
            return None
        doc = await self.collection.find_one({"_id": ObjectId(user_id)})
        return UserInDB(**_serialize(doc)) if doc else None

    async def get_by_google_id(self, google_id: str) -> Optional[UserInDB]:
        doc = await self.collection.find_one({"google_id": google_id})
        return UserInDB(**_serialize(doc)) if doc else None

    async def create(self, data: dict[str, Any]) -> UserInDB:
        data["email"] = data["email"].lower()
        data["created_at"] = datetime.now(timezone.utc)
        data["updated_at"] = datetime.now(timezone.utc)
        result = await self.collection.insert_one(data)
        doc = await self.collection.find_one({"_id": result.inserted_id})
        return UserInDB(**_serialize(doc))

    async def update(self, user_id: str, updates: dict[str, Any]) -> Optional[UserInDB]:
        updates["updated_at"] = datetime.now(timezone.utc)
        await self.collection.update_one({"_id": ObjectId(user_id)}, {"$set": updates})
        return await self.get_by_id(user_id)

    async def set_otp(self, email: str, otp_code: str, expires_at: datetime) -> None:
        await self.collection.update_one(
            {"email": email.lower()},
            {"$set": {"otp_code": otp_code, "otp_expires_at": expires_at}},
        )

    async def clear_otp(self, user_id: str) -> None:
        await self.collection.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": {"otp_code": None, "otp_expires_at": None, "is_verified": True}},
        )

    async def set_reset_token(self, email: str, token: str, expires_at: datetime) -> None:
        await self.collection.update_one(
            {"email": email.lower()},
            {"$set": {"reset_token": token, "reset_token_expires_at": expires_at}},
        )

    async def get_by_reset_token(self, token: str) -> Optional[UserInDB]:
        doc = await self.collection.find_one({"reset_token": token})
        return UserInDB(**_serialize(doc)) if doc else None

    async def update_password(self, user_id: str, hashed_password: str) -> None:
        await self.collection.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": {"hashed_password": hashed_password, "reset_token": None, "reset_token_expires_at": None}},
        )

    async def touch_last_login(self, user_id: str) -> None:
        await self.collection.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": {"last_login_at": datetime.now(timezone.utc)}},
        )

    async def ensure_indexes(self) -> None:
        await self.collection.create_index("email", unique=True)
        await self.collection.create_index("google_id", sparse=True)

    # --- Admin-facing methods ---

    async def count_all(self) -> int:
        return await self.collection.count_documents({})

    async def list_all(self, skip: int = 0, limit: int = 50) -> list[UserInDB]:
        cursor = self.collection.find({}).sort("created_at", -1).skip(skip).limit(limit)
        return [UserInDB(**_serialize(doc)) async for doc in cursor]

    async def update_role(self, user_id: str, role: str) -> Optional[UserInDB]:
        await self.collection.update_one({"_id": ObjectId(user_id)}, {"$set": {"role": role}})
        return await self.get_by_id(user_id)

    async def delete_user(self, user_id: str) -> None:
        await self.collection.delete_one({"_id": ObjectId(user_id)})

    async def count_signups_since(self, since: datetime) -> int:
        return await self.collection.count_documents({"created_at": {"$gte": since}})
