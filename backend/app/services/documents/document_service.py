"""
Orchestrates the full document upload pipeline: validate -> store -> extract text ->
parse fields -> summarize -> persist. Each stage failure is caught so the document
record always ends up in a terminal status (processed or failed) rather than stuck
mid-pipeline.
"""
from pathlib import Path

from fastapi import HTTPException, UploadFile, status
from loguru import logger

from app.models.document import DocumentInDB, DocumentStatus, DocumentType
from app.repositories.document_repository import DocumentRepository
from app.services.documents.ai_summary_service import generate_document_summary
from app.services.documents.parsers.dispatcher import parse_document
from app.services.documents.storage_service import store_file
from app.services.documents.text_extraction import extract_text

ALLOWED_EXTENSIONS = {".pdf", ".jpg", ".jpeg", ".png", ".csv"}
MAX_FILE_SIZE_BYTES = 10 * 1024 * 1024  # 10 MB


async def _validate_upload(file: UploadFile, file_bytes: bytes) -> None:
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported file type '{suffix}'. Allowed: {', '.join(sorted(ALLOWED_EXTENSIONS))}",
        )
    if len(file_bytes) > MAX_FILE_SIZE_BYTES:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="File exceeds the 10 MB upload limit.")
    if len(file_bytes) == 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Uploaded file is empty.")


class DocumentService:
    def __init__(self, repo: DocumentRepository):
        self.repo = repo

    async def upload_and_process(self, user_id: str, file: UploadFile, document_type: DocumentType) -> DocumentInDB:
        file_bytes = await file.read()
        await _validate_upload(file, file_bytes)

        file_name = file.filename or "document"
        record = await self.repo.create(
            {
                "user_id": user_id,
                "file_name": file_name,
                "document_type": document_type,
                "status": DocumentStatus.PROCESSING,
                "file_size_kb": round(len(file_bytes) / 1024),
                "extracted_fields": {},
                "warnings": [],
            }
        )

        try:
            file_url = await store_file(file_bytes, file_name, user_id)

            suffix = Path(file_name).suffix.lower()
            text, tables = extract_text(file_bytes, file_name)
            parse_result = parse_document(document_type, text, tables, is_csv=(suffix == ".csv"))

            summary = await generate_document_summary(document_type, parse_result["fields"], parse_result["warnings"])

            updated = await self.repo.update(
                record.id,
                {
                    "status": DocumentStatus.PROCESSED,
                    "file_url": file_url,
                    "extracted_fields": parse_result["fields"],
                    "warnings": parse_result["warnings"],
                    "extracted_summary": summary,
                },
            )
            return updated or record

        except Exception as exc:  # noqa: BLE001 — any pipeline failure should mark the doc failed, not crash the request
            logger.error(f"Document processing failed for {file_name}: {exc}")
            updated = await self.repo.update(
                record.id,
                {
                    "status": DocumentStatus.FAILED,
                    "warnings": ["Automatic processing failed for this document. You can still view the raw file."],
                },
            )
            return updated or record
