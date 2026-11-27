from datetime import datetime, timezone
from typing import Any, Optional

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.chat import ChatSessionInDB


def _serialize(doc: dict[str, Any]) -> dict[str, Any]:
    doc = dict(doc)
    doc["_id"] = str(doc["_id"])
    return doc


class ChatRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["chats"]

    async def create_session(self, user_id: str, title: str = "New conversation") -> ChatSessionInDB:
        now = datetime.now(timezone.utc)
        doc = {"user_id": user_id, "title": title, "messages": [], "created_at": now, "updated_at": now}
        result = await self.collection.insert_one(doc)
        created = await self.collection.find_one({"_id": result.inserted_id})
        return ChatSessionInDB(**_serialize(created))

    async def get_session(self, session_id: str, user_id: str) -> Optional[ChatSessionInDB]:
        if not ObjectId.is_valid(session_id):
            return None
        doc = await self.collection.find_one({"_id": ObjectId(session_id), "user_id": user_id})
        return ChatSessionInDB(**_serialize(doc)) if doc else None

    async def list_sessions(self, user_id: str, limit: int = 30) -> list[ChatSessionInDB]:
        cursor = self.collection.find({"user_id": user_id}).sort("updated_at", -1).limit(limit)
        return [ChatSessionInDB(**_serialize(doc)) async for doc in cursor]

    async def append_message(self, session_id: str, message: dict[str, Any]) -> None:
        await self.collection.update_one(
            {"_id": ObjectId(session_id)},
            {"$push": {"messages": message}, "$set": {"updated_at": datetime.now(timezone.utc)}},
        )

    async def update_title(self, session_id: str, title: str) -> None:
        await self.collection.update_one({"_id": ObjectId(session_id)}, {"$set": {"title": title}})

    async def delete_session(self, session_id: str, user_id: str) -> None:
        await self.collection.delete_one({"_id": ObjectId(session_id), "user_id": user_id})

    # --- Admin-facing methods ---

    async def list_all_sessions(self, limit: int = 100) -> list[ChatSessionInDB]:
        cursor = self.collection.find({}).sort("updated_at", -1).limit(limit)
        return [ChatSessionInDB(**_serialize(doc)) async for doc in cursor]

    async def count_all_sessions(self) -> int:
        return await self.collection.count_documents({})

    async def count_all_messages(self) -> int:
        pipeline = [{"$project": {"count": {"$size": "$messages"}}}, {"$group": {"_id": None, "total": {"$sum": "$count"}}}]
        result = await self.collection.aggregate(pipeline).to_list(length=1)
        return result[0]["total"] if result else 0
