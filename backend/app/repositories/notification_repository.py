from typing import Any

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.notification import NotificationInDB


def _serialize(doc: dict[str, Any]) -> dict[str, Any]:
    doc = dict(doc)
    doc["_id"] = str(doc["_id"])
    return doc


class NotificationRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["notifications"]

    async def list_recent_for_user(self, user_id: str, limit: int = 8) -> list[NotificationInDB]:
        cursor = self.collection.find({"user_id": user_id}).sort("created_at", -1).limit(limit)
        return [NotificationInDB(**_serialize(doc)) async for doc in cursor]

    async def count_unread(self, user_id: str) -> int:
        return await self.collection.count_documents({"user_id": user_id, "is_read": False})

    async def mark_as_read(self, notification_id: str, user_id: str) -> None:
        await self.collection.update_one(
            {"_id": ObjectId(notification_id), "user_id": user_id}, {"$set": {"is_read": True}}
        )

    async def create(self, data: dict[str, Any]) -> NotificationInDB:
        result = await self.collection.insert_one(data)
        doc = await self.collection.find_one({"_id": result.inserted_id})
        return NotificationInDB(**_serialize(doc))
