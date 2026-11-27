"""
Thin wrapper around a persistent ChromaDB collection. Embeddings are always supplied
explicitly by the caller (see embedding_service.py) — the collection is created with
embedding_function=None so Chroma never tries to download its default ONNX model,
which fails in offline/sandboxed environments and is lower quality than OpenAI's
embeddings anyway.
"""
import chromadb
from chromadb.api.models.Collection import Collection

from app.core.config import settings

_client: chromadb.ClientAPI | None = None
_collection: Collection | None = None

COLLECTION_NAME = "knowledge_base"


def _get_client() -> chromadb.ClientAPI:
    global _client
    if _client is None:
        _client = chromadb.PersistentClient(path=settings.CHROMA_PERSIST_DIR)
    return _client


def get_collection() -> Collection:
    global _collection
    if _collection is None:
        _collection = _get_client().get_or_create_collection(COLLECTION_NAME, embedding_function=None)
    return _collection


def upsert_chunks(ids: list[str], embeddings: list[list[float]], documents: list[str], metadatas: list[dict]) -> None:
    get_collection().upsert(ids=ids, embeddings=embeddings, documents=documents, metadatas=metadatas)


def query(query_embedding: list[float], top_k: int = 5, where: dict | None = None) -> dict:
    return get_collection().query(query_embeddings=[query_embedding], n_results=top_k, where=where)


def delete_by_article_id(article_id: str) -> None:
    get_collection().delete(where={"article_id": article_id})


def count() -> int:
    return get_collection().count()
