from typing import Any

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.document import DocumentInDB


def _serialize(doc: dict[str, Any]) -> dict[str, Any]:
    doc = dict(doc)
    doc["_id"] = str(doc["_id"])
    return doc


class DocumentRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["documents"]

    async def list_recent_for_user(self, user_id: str, limit: int = 5) -> list[DocumentInDB]:
        cursor = self.collection.find({"user_id": user_id}).sort("uploaded_at", -1).limit(limit)
        return [DocumentInDB(**_serialize(doc)) async for doc in cursor]

    async def list_all_for_user(self, user_id: str) -> list[DocumentInDB]:
        cursor = self.collection.find({"user_id": user_id}).sort("uploaded_at", -1)
        return [DocumentInDB(**_serialize(doc)) async for doc in cursor]

    async def get_by_id(self, document_id: str, user_id: str) -> DocumentInDB | None:
        if not ObjectId.is_valid(document_id):
            return None
        doc = await self.collection.find_one({"_id": ObjectId(document_id), "user_id": user_id})
        return DocumentInDB(**_serialize(doc)) if doc else None

    async def count_for_user(self, user_id: str) -> int:
        return await self.collection.count_documents({"user_id": user_id})

    async def create(self, data: dict[str, Any]) -> DocumentInDB:
        result = await self.collection.insert_one(data)
        doc = await self.collection.find_one({"_id": result.inserted_id})
        return DocumentInDB(**_serialize(doc))

    async def update(self, document_id: str, updates: dict[str, Any]) -> DocumentInDB | None:
        await self.collection.update_one({"_id": ObjectId(document_id)}, {"$set": updates})
        doc = await self.collection.find_one({"_id": ObjectId(document_id)})
        return DocumentInDB(**_serialize(doc)) if doc else None

    async def delete(self, document_id: str, user_id: str) -> None:
        await self.collection.delete_one({"_id": ObjectId(document_id), "user_id": user_id})

    # --- Admin-facing methods ---

    async def list_all_admin(self, skip: int = 0, limit: int = 50) -> list[DocumentInDB]:
        cursor = self.collection.find({}).sort("uploaded_at", -1).skip(skip).limit(limit)
        return [DocumentInDB(**_serialize(doc)) async for doc in cursor]

    async def count_all(self) -> int:
        return await self.collection.count_documents({})

    async def delete_admin(self, document_id: str) -> None:
        await self.collection.delete_one({"_id": ObjectId(document_id)})
