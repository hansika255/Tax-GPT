from datetime import datetime, timezone
from typing import Any
import re

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.knowledge_base import KnowledgeArticleInDB


_STOPWORDS = {
    "the", "and", "for", "are", "but", "not", "you", "your", "can", "how", "what",
    "when", "where", "why", "who", "does", "did", "has", "have", "had", "with",
    "from", "this", "that", "will", "should", "would", "could", "about", "into",
    "happens", "need", "needs", "much", "many", "any", "get", "got", "was", "were",
}


def _serialize(doc: dict[str, Any]) -> dict[str, Any]:
    doc = dict(doc)
    doc["_id"] = str(doc["_id"])
    return doc


class KnowledgeBaseRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["knowledge_base"]

    async def count(self) -> int:
        return await self.collection.count_documents({})

    async def list_all(self) -> list[KnowledgeArticleInDB]:
        cursor = self.collection.find({})
        return [KnowledgeArticleInDB(**_serialize(doc)) async for doc in cursor]

    async def get_by_id(self, article_id: str) -> KnowledgeArticleInDB | None:
        if not ObjectId.is_valid(article_id):
            return None
        doc = await self.collection.find_one({"_id": ObjectId(article_id)})
        return KnowledgeArticleInDB(**_serialize(doc)) if doc else None

    async def get_many_by_ids(self, article_ids: list[str]) -> list[KnowledgeArticleInDB]:
        valid_ids = [ObjectId(i) for i in article_ids if ObjectId.is_valid(i)]
        cursor = self.collection.find({"_id": {"$in": valid_ids}})
        docs = {str(doc["_id"]): doc for doc in await cursor.to_list(length=None)}
        # Preserve the relevance-ranked order the caller passed in.
        return [KnowledgeArticleInDB(**_serialize(docs[i])) for i in article_ids if i in docs]

    async def search_by_keyword(self, query: str, limit: int = 5) -> list[KnowledgeArticleInDB]:
        """Fallback full-text-ish search used when no embedding model is configured."""
        raw_words = re.findall(r"[a-z0-9]+", query.lower())
        words = [w for w in raw_words if len(w) > 2 and w not in _STOPWORDS]
        if not words:
            return []
        regex_pattern = "|".join(re.escape(w) for w in words)
        # Fetch ALL matching candidates (not pre-limited) so scoring/sorting sees the
        # true best match — pre-limiting in insertion order can silently exclude it.
        cursor = self.collection.find(
            {"$or": [{"title": {"$regex": regex_pattern, "$options": "i"}}, {"content": {"$regex": regex_pattern, "$options": "i"}}, {"tags": {"$regex": regex_pattern, "$options": "i"}}]}
        )
        candidates = [KnowledgeArticleInDB(**_serialize(doc)) async for doc in cursor]

        def score(article: KnowledgeArticleInDB) -> int:
            haystack = f"{article.title} {article.content} {' '.join(article.tags)}".lower()
            haystack_words = re.findall(r"[a-z0-9]+", haystack)
            return sum(haystack_words.count(w) for w in words)

        candidates.sort(key=score, reverse=True)
        return [c for c in candidates if score(c) > 0][:limit]

    async def insert(self, data: dict[str, Any]) -> KnowledgeArticleInDB:
        now = datetime.now(timezone.utc)
        data = {**data, "created_at": now, "updated_at": now}
        result = await self.collection.insert_one(data)
        doc = await self.collection.find_one({"_id": result.inserted_id})
        return KnowledgeArticleInDB(**_serialize(doc))

    async def delete_all(self) -> None:
        await self.collection.delete_many({})
