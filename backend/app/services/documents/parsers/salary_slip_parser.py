from app.services.documents.parsers.regex_utils import find_amount_near_label


def parse_salary_slip(text: str) -> dict:
    extracted = {
        "basic_salary": find_amount_near_label(text, ["Basic Salary", "Basic"]),
        "hra": find_amount_near_label(text, ["HRA", "House Rent Allowance"]),
        "gross_pay": find_amount_near_label(text, ["Gross Pay", "Gross Salary", "Gross Earnings"]),
        "total_deductions": find_amount_near_label(text, ["Total Deductions", "Deductions"]),
        "net_pay": find_amount_near_label(text, ["Net Pay", "Net Salary", "Take Home"]),
        "provident_fund": find_amount_near_label(text, ["PF", "Provident Fund", "EPF"]),
        "professional_tax": find_amount_near_label(text, ["Professional Tax", "P.Tax"]),
    }

    warnings = []
    if not extracted["gross_pay"]:
        warnings.append("Gross pay not found — please check the payslip format.")
    if not extracted["basic_salary"]:
        warnings.append("Basic salary not found — needed for accurate HRA exemption calculation.")

    return {"fields": extracted, "warnings": warnings}
