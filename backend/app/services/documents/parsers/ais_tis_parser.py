from app.services.documents.parsers.regex_utils import find_amount_near_label


def parse_ais_tis(text: str, tables: list[list[list[str]]]) -> dict:
    extracted = {
        "interest_income": find_amount_near_label(text, ["Interest Income", "Interest from Deposits", "Interest"]),
        "dividend_income": find_amount_near_label(text, ["Dividend", "Dividend Income"]),
        "tds_entries_total": find_amount_near_label(text, ["Total TDS", "TDS Deducted", "Tax Deducted"]),
        "high_value_transactions_count": None,
        "salary_reported": find_amount_near_label(text, ["Salary", "Salary Received"]),
    }

    # AIS/TIS reports are heavily tabular — count rows across all extracted tables as a
    # rough proxy for "how many transaction line items are on this statement".
    if tables:
        row_count = sum(max(0, len(table) - 1) for table in tables)  # minus header row per table
        extracted["high_value_transactions_count"] = row_count

    warnings = []
    if extracted["interest_income"] is None:
        warnings.append("No interest income figure detected — verify the SFT-016 (interest) section manually.")
    if not tables:
        warnings.append("No structured transaction tables detected — this AIS/TIS may need manual review.")

    return {"fields": extracted, "warnings": warnings}
