from app.services.documents.parsers.regex_utils import find_amount_near_label, find_financial_year, find_pan


def parse_form_16(text: str) -> dict:
    extracted = {
        "employee_pan": find_pan(text),
        "financial_year": find_financial_year(text),
        "gross_salary": find_amount_near_label(text, ["Gross Salary", "Gross Total Income", "Total Gross Salary"]),
        "total_tds": find_amount_near_label(
            text, ["Total Tax Deducted", "Total TDS", "Tax Deducted at Source", "Total amount of tax deducted"]
        ),
        "standard_deduction": find_amount_near_label(text, ["Standard Deduction"]),
        "section_80c_claimed": find_amount_near_label(text, ["80C", "Section 80C", "Deduction under section 80C"]),
        "taxable_income": find_amount_near_label(text, ["Total Taxable Income", "Taxable Income"]),
    }

    warnings = []
    if not extracted["employee_pan"]:
        warnings.append("Could not detect a PAN on this document — please verify manually.")
    if not extracted["gross_salary"]:
        warnings.append("Gross salary figure not found — this document may use a non-standard Form 16 layout.")
    if not extracted["total_tds"]:
        warnings.append("Total TDS not found — check Part A/Part B of your Form 16 for this figure.")

    return {"fields": extracted, "warnings": warnings}
