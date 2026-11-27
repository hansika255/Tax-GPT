"""
Retrieves relevant knowledge base content for a query. Prefers real vector search
(ChromaDB + OpenAI embeddings) when configured; falls back to keyword search against
MongoDB directly when it isn't, so the knowledge base and chat citations remain
functional — just less semantically precise — without live credentials.
"""
from dataclasses import dataclass

from app.ai.embeddings.embedding_service import get_embedding
from app.ai.rag.vector_store import query as vector_query
from app.repositories.knowledge_base_repository import KnowledgeBaseRepository


@dataclass
class RetrievedChunk:
    article_id: str
    title: str
    snippet: str
    section_reference: str | None
    source_url: str | None


async def retrieve(query_text: str, repo: KnowledgeBaseRepository, top_k: int = 4) -> list[RetrievedChunk]:
    embedding = await get_embedding(query_text)

    if embedding is not None:
        results = vector_query(embedding, top_k=top_k)
        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]

        chunks = [
            RetrievedChunk(
                article_id=meta["article_id"],
                title=meta["title"],
                snippet=doc[:280],
                section_reference=meta.get("section_reference") or None,
                source_url=meta.get("source_url") or None,
            )
            for doc, meta in zip(documents, metadatas)
        ]
        if chunks:
            return chunks
        # Fall through to keyword search if the vector index is empty (e.g. not yet seeded).

    articles = await repo.search_by_keyword(query_text, limit=top_k)
    return [
        RetrievedChunk(
            article_id=a.id,
            title=a.title,
            snippet=a.content[:280],
            section_reference=a.section_reference,
            source_url=a.source_url,
        )
        for a in articles
    ]
