"""
Simple sentence-aware chunking. Knowledge base articles here are short enough (one
paragraph) that most fit in a single chunk, but this keeps ingestion correct if
longer articles (full circulars, budget documents) are added later.
"""
import re

SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")


def chunk_text(text: str, max_chars: int = 800) -> list[str]:
    sentences = SENTENCE_SPLIT.split(text.strip())
    chunks: list[str] = []
    current = ""

    for sentence in sentences:
        if len(current) + len(sentence) + 1 <= max_chars:
            current = f"{current} {sentence}".strip()
        else:
            if current:
                chunks.append(current)
            current = sentence

    if current:
        chunks.append(current)

    return chunks or [text]
