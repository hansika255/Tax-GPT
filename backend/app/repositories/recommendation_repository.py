from typing import Any

from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.recommendation import RecommendationInDB


def _serialize(doc: dict[str, Any]) -> dict[str, Any]:
    doc = dict(doc)
    doc["_id"] = str(doc["_id"])
    return doc


class RecommendationRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["recommendations"]

    async def list_active_for_user(self, user_id: str, limit: int = 5) -> list[RecommendationInDB]:
        cursor = (
            self.collection.find({"user_id": user_id, "is_dismissed": False})
            .sort("potential_savings", -1)
            .limit(limit)
        )
        return [RecommendationInDB(**_serialize(doc)) async for doc in cursor]

    async def create(self, data: dict[str, Any]) -> RecommendationInDB:
        result = await self.collection.insert_one(data)
        doc = await self.collection.find_one({"_id": result.inserted_id})
        return RecommendationInDB(**_serialize(doc))
