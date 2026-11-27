"""
Generates a short, plain-English summary of what was extracted from a document, using
the same OpenAI client as the chat assistant. Falls back to a templated summary when
no API key is configured, so document upload remains fully functional without one.
"""
import json

from app.ai.openai_client import get_openai_client
from app.core.config import settings
from app.models.document import DocumentType

SUMMARY_SYSTEM_PROMPT = (
    "You summarize extracted Indian tax document data in 2-3 plain-English sentences for a "
    "salaried taxpayer. Mention the key figures found. If a `warnings` list is provided, "
    "briefly note what's missing. Do not invent figures that aren't in the data."
)


def _fallback_summary(document_type: DocumentType, fields: dict, warnings: list[str]) -> str:
    present = {k: v for k, v in fields.items() if v not in (None, "", 0)}
    if not present:
        return f"This {document_type.value.replace('_', ' ')} was uploaded, but no fields could be automatically extracted."

    parts = [f"{k.replace('_', ' ')}: {v}" for k, v in list(present.items())[:4]]
    summary = f"Extracted from this {document_type.value.replace('_', ' ')} — " + ", ".join(parts) + "."
    if warnings:
        summary += f" Note: {warnings[0]}"
    return summary


async def generate_document_summary(document_type: DocumentType, fields: dict, warnings: list[str]) -> str:
    if not settings.OPENAI_API_KEY:
        return _fallback_summary(document_type, fields, warnings)

    client = get_openai_client()
    payload = json.dumps({"document_type": document_type.value, "extracted_fields": fields, "warnings": warnings})

    try:
        response = await client.chat.completions.create(
            model=settings.OPENAI_CHAT_MODEL,
            messages=[
                {"role": "system", "content": SUMMARY_SYSTEM_PROMPT},
                {"role": "user", "content": payload},
            ],
            temperature=0.3,
            max_tokens=150,
        )
        return response.choices[0].message.content or _fallback_summary(document_type, fields, warnings)
    except Exception:
        return _fallback_summary(document_type, fields, warnings)
