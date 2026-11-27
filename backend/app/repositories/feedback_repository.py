from datetime import datetime, timezone
from typing import Any

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.feedback import FeedbackInDB


def _serialize(doc: dict[str, Any]) -> dict[str, Any]:
    doc = dict(doc)
    doc["_id"] = str(doc["_id"])
    return doc


class FeedbackRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["feedback"]

    async def create(self, data: dict[str, Any]) -> FeedbackInDB:
        data["created_at"] = datetime.now(timezone.utc)
        result = await self.collection.insert_one(data)
        doc = await self.collection.find_one({"_id": result.inserted_id})
        return FeedbackInDB(**_serialize(doc))

    async def list_all(self, limit: int = 100) -> list[FeedbackInDB]:
        cursor = self.collection.find({}).sort("created_at", -1).limit(limit)
        return [FeedbackInDB(**_serialize(doc)) async for doc in cursor]

    async def update_status(self, feedback_id: str, status: str) -> None:
        await self.collection.update_one({"_id": ObjectId(feedback_id)}, {"$set": {"status": status}})

    async def count(self) -> int:
        return await self.collection.count_documents({})
