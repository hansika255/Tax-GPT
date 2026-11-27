"""
Small, reusable regex helpers for pulling labeled values out of loosely-structured
document text. These are heuristics tuned for common Indian tax document formats —
extraction accuracy depends on the source document's layout, which is why every
parser also returns a list of `warnings` for fields it couldn't confidently find.
"""
import re

PAN_PATTERN = re.compile(r"\b[A-Z]{5}[0-9]{4}[A-Z]\b")


def find_amount_near_label(text: str, labels: list[str]) -> float | None:
    """
    Looks for a rupee amount on the same line as (or immediately after) any of the given
    labels. Handles formats like "Gross Salary: 12,50,000", "Gross Salary Rs. 12,50,000.00",
    "Gross Salary  1250000".
    """
    for label in labels:
        pattern = re.compile(
            rf"{re.escape(label)}\s*[:\-]?\s*(?:Rs\.?|₹|INR)?\s*([\d,]+(?:\.\d{{1,2}})?)",
            re.IGNORECASE,
        )
        match = pattern.search(text)
        if match:
            raw = match.group(1).replace(",", "")
            try:
                return float(raw)
            except ValueError:
                continue
    return None


def find_pan(text: str) -> str | None:
    match = PAN_PATTERN.search(text)
    return match.group(0) if match else None


def find_financial_year(text: str) -> str | None:
    match = re.search(r"(20\d{2})\s*[-–]\s*(\d{2,4})", text)
    if not match:
        return None
    start, end = match.group(1), match.group(2)
    end_short = end[-2:] if len(end) >= 2 else end
    return f"{start}-{end_short}"
