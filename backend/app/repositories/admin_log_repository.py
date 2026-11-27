from datetime import datetime, timezone
from typing import Any

from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.admin_log import AdminLogInDB


def _serialize(doc: dict[str, Any]) -> dict[str, Any]:
    doc = dict(doc)
    doc["_id"] = str(doc["_id"])
    return doc


class AdminLogRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["admin_logs"]

    async def record(self, data: dict[str, Any]) -> AdminLogInDB:
        data["created_at"] = datetime.now(timezone.utc)
        result = await self.collection.insert_one(data)
        doc = await self.collection.find_one({"_id": result.inserted_id})
        return AdminLogInDB(**_serialize(doc))

    async def list_recent(self, limit: int = 100) -> list[AdminLogInDB]:
        cursor = self.collection.find({}).sort("created_at", -1).limit(limit)
        return [AdminLogInDB(**_serialize(doc)) async for doc in cursor]
