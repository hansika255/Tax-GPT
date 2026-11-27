"""
Computes upcoming Indian tax compliance deadlines for the current financial year.
Not user-specific data — derived from statutory dates, so no DB collection needed.
Kept in `utils` so both the dashboard and compliance-center phases can reuse it.
"""
from datetime import date


def _financial_year_for(today: date) -> tuple[int, int]:
    """Returns (start_year, end_year) of the FY containing `today`. Indian FY runs Apr 1 - Mar 31."""
    if today.month >= 4:
        return today.year, today.year + 1
    return today.year - 1, today.year


def get_upcoming_deadlines(today: date | None = None) -> list[dict]:
    today = today or date.today()
    start_year, end_year = _financial_year_for(today)

    candidates = [
        {"id": "advance-tax-q1", "title": "Advance Tax — 1st Installment (15%)", "due_date": date(start_year, 6, 15), "category": "advance_tax"},
        {"id": "advance-tax-q2", "title": "Advance Tax — 2nd Installment (45%)", "due_date": date(start_year, 9, 15), "category": "advance_tax"},
        {"id": "advance-tax-q3", "title": "Advance Tax — 3rd Installment (75%)", "due_date": date(start_year, 12, 15), "category": "advance_tax"},
        {"id": "advance-tax-q4", "title": "Advance Tax — 4th Installment (100%)", "due_date": date(end_year, 3, 15), "category": "advance_tax"},
        {"id": "itr-filing", "title": f"ITR Filing Deadline (FY {start_year}-{str(end_year)[2:]})", "due_date": date(end_year, 7, 31), "category": "itr"},
        {"id": "tds-q4", "title": "TDS Return Filing — Q4", "due_date": date(end_year, 5, 31), "category": "tds"},
    ]

    upcoming = [c for c in candidates if c["due_date"] >= today]
    upcoming.sort(key=lambda c: c["due_date"])

    for item in upcoming:
        item["days_remaining"] = (item["due_date"] - today).days

    return upcoming[:4]
