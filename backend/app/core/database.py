"""
MongoDB connection lifecycle management using Motor (async driver).
"""
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from loguru import logger

from app.core.config import settings


class MongoManager:
    client: AsyncIOMotorClient | None = None
    db: AsyncIOMotorDatabase | None = None


mongo_manager = MongoManager()


async def connect_to_mongo() -> None:
    logger.info("Connecting to MongoDB Atlas...")
    mongo_manager.client = AsyncIOMotorClient(settings.MONGODB_URI)
    mongo_manager.db = mongo_manager.client[settings.MONGODB_DB_NAME]
    await mongo_manager.client.admin.command("ping")
    logger.success("MongoDB connection established.")


async def close_mongo_connection() -> None:
    if mongo_manager.client:
        mongo_manager.client.close()
        logger.info("MongoDB connection closed.")


def get_database() -> AsyncIOMotorDatabase:
    """Dependency-injectable accessor for the active database instance."""
    if mongo_manager.db is None:
        raise RuntimeError("Database not initialized. Did the app startup lifecycle run?")
    return mongo_manager.db


async def ensure_indexes() -> None:
    """Creates the indexes the app's query patterns rely on. Idempotent, safe on every startup."""
    db = get_database()
    await db["users"].create_index("email", unique=True)
    await db["users"].create_index("google_id", sparse=True)
    await db["documents"].create_index([("user_id", 1), ("uploaded_at", -1)])
    await db["chats"].create_index([("user_id", 1), ("updated_at", -1)])
    await db["tax_calculations"].create_index([("user_id", 1), ("financial_year", 1)])
    await db["tax_reports"].create_index([("user_id", 1), ("generated_at", -1)])
    await db["notifications"].create_index([("user_id", 1), ("created_at", -1)])
    await db["recommendations"].create_index([("user_id", 1), ("is_dismissed", 1)])
    await db["feedback"].create_index("created_at")
    await db["admin_logs"].create_index("created_at")
    logger.info("MongoDB indexes ensured.")
