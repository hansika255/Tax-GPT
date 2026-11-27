"""
Loads the built-in knowledge base articles into MongoDB (and ChromaDB when OPENAI_API_KEY is set).
Idempotent. Re-run it after every backend redeploy if you use vector search, because Render's
disk is ephemeral and the Chroma index is rebuilt from MongoDB content.

Usage (from the backend/ folder, with .env configured):
    python -m scripts.seed_knowledge_base
"""
import asyncio

from app.core.database import close_mongo_connection, connect_to_mongo, get_database
from app.repositories.knowledge_base_repository import KnowledgeBaseRepository
from app.services.knowledge_base_service import KnowledgeBaseService


async def main() -> None:
    await connect_to_mongo()
    try:
        service = KnowledgeBaseService(KnowledgeBaseRepository(get_database()))
        created, indexed = await service.seed()
        print(f"Seeded {created} articles ({indexed} vector-indexed, mode: {service.search_mode}).")
    finally:
        await close_mongo_connection()


if __name__ == "__main__":
    asyncio.run(main())
