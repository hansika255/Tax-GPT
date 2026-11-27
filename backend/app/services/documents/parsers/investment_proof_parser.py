import re

from app.services.documents.parsers.regex_utils import find_amount_near_label

INVESTMENT_TYPE_KEYWORDS = {
    "ELSS": ["ELSS", "Equity Linked Savings"],
    "PPF": ["PPF", "Public Provident Fund"],
    "Life Insurance": ["Life Insurance", "LIC", "Term Insurance"],
    "NPS": ["NPS", "National Pension"],
    "Fixed Deposit (tax-saving)": ["Tax Saving FD", "5 Year FD", "Tax Saver Deposit"],
    "Sukanya Samriddhi": ["Sukanya Samriddhi"],
}


def _detect_investment_type(text: str) -> str | None:
    for label, keywords in INVESTMENT_TYPE_KEYWORDS.items():
        if any(re.search(re.escape(kw), text, re.IGNORECASE) for kw in keywords):
            return label
    return None


def parse_investment_proof(text: str) -> dict:
    extracted = {
        "investment_type": _detect_investment_type(text),
        "amount_invested": find_amount_near_label(
            text, ["Amount Invested", "Investment Amount", "Premium Paid", "Contribution Amount"]
        ),
    }

    warnings = []
    if not extracted["investment_type"]:
        warnings.append("Couldn't identify the investment type — please tag it manually for accurate 80C credit.")
    if not extracted["amount_invested"]:
        warnings.append("Investment amount not found on this document.")

    return {"fields": extracted, "warnings": warnings}
