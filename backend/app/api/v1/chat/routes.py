import json

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse

from app.core.database import get_database
from app.core.deps import get_current_user
from app.models.user import UserInDB
from app.repositories.chat_repository import ChatRepository
from app.repositories.knowledge_base_repository import KnowledgeBaseRepository
from app.schemas.auth import MessageResponse
from app.schemas.chat import ChatSessionDetail, ChatSessionSummary, SendMessageRequest
from app.services.ai.chat_service import ChatService

router = APIRouter()


def _get_repo(db=Depends(get_database)) -> ChatRepository:
    return ChatRepository(db)


def _get_kb_repo(db=Depends(get_database)) -> KnowledgeBaseRepository:
    return KnowledgeBaseRepository(db)


@router.get("/sessions", response_model=list[ChatSessionSummary])
async def list_sessions(current_user: UserInDB = Depends(get_current_user), repo: ChatRepository = Depends(_get_repo)):
    sessions = await repo.list_sessions(current_user.id)
    return [
        ChatSessionSummary(
            id=s.id,
            title=s.title,
            updated_at=s.updated_at,
            last_message_preview=(s.messages[-1].content[:80] if s.messages else None),
        )
        for s in sessions
    ]


@router.get("/sessions/{session_id}", response_model=ChatSessionDetail)
async def get_session(
    session_id: str,
    current_user: UserInDB = Depends(get_current_user),
    repo: ChatRepository = Depends(_get_repo),
):
    session = await repo.get_session(session_id, current_user.id)
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Chat session not found")
    return ChatSessionDetail(
        id=session.id, title=session.title, messages=session.messages, created_at=session.created_at, updated_at=session.updated_at
    )


@router.delete("/sessions/{session_id}", response_model=MessageResponse)
async def delete_session(
    session_id: str,
    current_user: UserInDB = Depends(get_current_user),
    repo: ChatRepository = Depends(_get_repo),
):
    await repo.delete_session(session_id, current_user.id)
    return MessageResponse(message="Conversation deleted.")


@router.post("/messages")
async def send_message(
    payload: SendMessageRequest,
    current_user: UserInDB = Depends(get_current_user),
    repo: ChatRepository = Depends(_get_repo),
    kb_repo: KnowledgeBaseRepository = Depends(_get_kb_repo),
):
    """
    Streams the assistant's reply as Server-Sent Events. Each event is a JSON payload:
      {"type": "session", "session_id": "..."}                 -- sent once, first
      {"type": "sources", "sources": [{"title", "snippet", "url"}]}  -- sent once, before deltas
      {"type": "delta", "content": "..."}                       -- sent for each token/chunk
      {"type": "done"}                                          -- sent once streaming completes
    """
    service = ChatService(repo, kb_repo)
    session = await service.get_or_create_session(current_user.id, payload.session_id)

    async def event_stream():
        yield f"data: {json.dumps({'type': 'session', 'session_id': session.id})}\n\n"
        async for event in service.stream_reply(current_user.id, session, payload.message):
            yield f"data: {json.dumps(event)}\n\n"
        yield f"data: {json.dumps({'type': 'done'})}\n\n"

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )
