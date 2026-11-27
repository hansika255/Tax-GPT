from typing import Any, Optional

from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.tax_calculation import TaxCalculationInDB


def _serialize(doc: dict[str, Any]) -> dict[str, Any]:
    doc = dict(doc)
    doc["_id"] = str(doc["_id"])
    return doc


class TaxCalculationRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["tax_calculations"]

    async def get_latest_for_user(self, user_id: str, financial_year: Optional[str] = None) -> Optional[TaxCalculationInDB]:
        """Most recent calculation; pass financial_year to restrict to one year."""
        query = {"user_id": user_id}
        if financial_year:
            query["financial_year"] = financial_year
        doc = await self.collection.find_one(query, sort=[("updated_at", -1)])
        return TaxCalculationInDB(**_serialize(doc)) if doc else None

    async def upsert(self, user_id: str, financial_year: str, data: dict[str, Any]) -> TaxCalculationInDB:
        await self.collection.update_one(
            {"user_id": user_id, "financial_year": financial_year},
            {"$set": data},
            upsert=True,
        )
        doc = await self.collection.find_one({"user_id": user_id, "financial_year": financial_year})
        return TaxCalculationInDB(**_serialize(doc))
