from mongomock_motor import AsyncMongoMockClient

from app.repositories.tax_calculation_repository import TaxCalculationRepository


async def test_latest_calculation_found_regardless_of_financial_year():
    repo = TaxCalculationRepository(AsyncMongoMockClient()["test"])
    await repo.upsert("u1", "2025-26", {"user_id": "u1", "financial_year": "2025-26", "gross_income": 1_200_000})

    latest = await repo.get_latest_for_user("u1")
    assert latest is not None and latest.financial_year == "2025-26"
    assert await repo.get_latest_for_user("u1", "2026-27") is None  # explicit year filter still works
