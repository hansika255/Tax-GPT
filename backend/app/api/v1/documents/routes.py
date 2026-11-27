from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status

from app.core.database import get_database
from app.core.deps import get_current_user
from app.models.document import DocumentType
from app.models.user import UserInDB
from app.repositories.document_repository import DocumentRepository
from app.schemas.auth import MessageResponse
from app.schemas.document import DocumentListItem, DocumentResponse
from app.services.documents.document_service import DocumentService

router = APIRouter()


def _get_repo(db=Depends(get_database)) -> DocumentRepository:
    return DocumentRepository(db)


def _to_response(doc) -> DocumentResponse:
    return DocumentResponse(
        id=doc.id,
        file_name=doc.file_name,
        document_type=doc.document_type,
        status=doc.status,
        file_url=doc.file_url,
        file_size_kb=doc.file_size_kb,
        extracted_fields=doc.extracted_fields,
        warnings=doc.warnings,
        extracted_summary=doc.extracted_summary,
        uploaded_at=doc.uploaded_at,
    )


@router.post("/upload", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
async def upload_document(
    file: UploadFile = File(...),
    document_type: DocumentType = Form(...),
    current_user: UserInDB = Depends(get_current_user),
    repo: DocumentRepository = Depends(_get_repo),
):
    service = DocumentService(repo)
    document = await service.upload_and_process(current_user.id, file, document_type)
    return _to_response(document)


@router.get("", response_model=list[DocumentListItem])
async def list_documents(current_user: UserInDB = Depends(get_current_user), repo: DocumentRepository = Depends(_get_repo)):
    documents = await repo.list_all_for_user(current_user.id)
    return [
        DocumentListItem(id=d.id, file_name=d.file_name, document_type=d.document_type, status=d.status, uploaded_at=d.uploaded_at)
        for d in documents
    ]


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: str,
    current_user: UserInDB = Depends(get_current_user),
    repo: DocumentRepository = Depends(_get_repo),
):
    document = await repo.get_by_id(document_id, current_user.id)
    if not document:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
    return _to_response(document)


@router.delete("/{document_id}", response_model=MessageResponse)
async def delete_document(
    document_id: str,
    current_user: UserInDB = Depends(get_current_user),
    repo: DocumentRepository = Depends(_get_repo),
):
    await repo.delete(document_id, current_user.id)
    return MessageResponse(message="Document deleted.")
