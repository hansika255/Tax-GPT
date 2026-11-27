"""
Extracts raw text (and tables, where useful) from an uploaded document. Tries the fast
path first (pdfplumber for text-layer PDFs); falls back to OCR when the PDF has no
extractable text (i.e. it's a scan) or the upload is an image.
"""
import io
from pathlib import Path

import cv2
import numpy as np
import pdfplumber
import pytesseract
from PIL import Image


def _preprocess_for_ocr(image: Image.Image) -> np.ndarray:
    """Grayscale + adaptive threshold improves OCR accuracy on scanned/photographed documents."""
    arr = np.array(image.convert("L"))
    arr = cv2.adaptiveThreshold(arr, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 31, 11)
    return arr


def _ocr_image(image: Image.Image) -> str:
    processed = _preprocess_for_ocr(image)
    return pytesseract.image_to_string(processed)


def extract_text_from_pdf(file_bytes: bytes) -> tuple[str, list[list[list[str]]]]:
    """Returns (full_text, tables_per_page). Falls back to OCR per-page if a page has no text layer."""
    text_parts: list[str] = []
    all_tables: list[list[list[str]]] = []

    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            if len(page_text.strip()) < 20:
                # Likely a scanned page with no text layer — OCR it instead.
                pil_image = page.to_image(resolution=200).original
                page_text = _ocr_image(pil_image)

            text_parts.append(page_text)

            for table in page.extract_tables() or []:
                all_tables.append(table)

    return "\n".join(text_parts), all_tables


def extract_text_from_image(file_bytes: bytes) -> str:
    image = Image.open(io.BytesIO(file_bytes))
    return _ocr_image(image)


def extract_text(file_bytes: bytes, file_name: str) -> tuple[str, list[list[list[str]]]]:
    suffix = Path(file_name).suffix.lower()
    if suffix == ".pdf":
        return extract_text_from_pdf(file_bytes)
    if suffix in (".jpg", ".jpeg", ".png"):
        return extract_text_from_image(file_bytes), []
    if suffix in (".csv",):
        return file_bytes.decode("utf-8", errors="ignore"), []
    raise ValueError(f"Unsupported file type: {suffix}")
