from datetime import datetime, timezone
from typing import Any

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.tax_report import TaxReportInDB


def _serialize(doc: dict[str, Any]) -> dict[str, Any]:
    doc = dict(doc)
    doc["_id"] = str(doc["_id"])
    return doc


class TaxReportRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["tax_reports"]

    async def create(self, data: dict[str, Any]) -> TaxReportInDB:
        data["generated_at"] = datetime.now(timezone.utc)
        result = await self.collection.insert_one(data)
        doc = await self.collection.find_one({"_id": result.inserted_id})
        return TaxReportInDB(**_serialize(doc))

    async def get_by_id(self, report_id: str, user_id: str) -> TaxReportInDB | None:
        if not ObjectId.is_valid(report_id):
            return None
        doc = await self.collection.find_one({"_id": ObjectId(report_id), "user_id": user_id})
        return TaxReportInDB(**_serialize(doc)) if doc else None

    async def list_for_user(self, user_id: str) -> list[TaxReportInDB]:
        cursor = self.collection.find({"user_id": user_id}).sort("generated_at", -1)
        return [TaxReportInDB(**_serialize(doc)) async for doc in cursor]
