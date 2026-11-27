import io

import pandas as pd

from app.services.documents.parsers.regex_utils import find_amount_near_label

CREDIT_COLUMN_HINTS = ["credit", "deposit", "cr"]
DEBIT_COLUMN_HINTS = ["debit", "withdrawal", "dr"]
DESCRIPTION_HINTS = ["narration", "description", "particulars", "remarks"]


def _find_column(columns: list[str], hints: list[str]) -> str | None:
    for col in columns:
        col_lower = str(col).strip().lower()
        if any(hint in col_lower for hint in hints):
            return col
    return None


def _summarize_dataframe(df: pd.DataFrame) -> dict:
    df.columns = [str(c).strip() for c in df.columns]
    credit_col = _find_column(list(df.columns), CREDIT_COLUMN_HINTS)
    debit_col = _find_column(list(df.columns), DEBIT_COLUMN_HINTS)
    desc_col = _find_column(list(df.columns), DESCRIPTION_HINTS)

    def _to_numeric(series: pd.Series) -> pd.Series:
        return pd.to_numeric(series.astype(str).str.replace(",", "").str.replace("₹", ""), errors="coerce").fillna(0)

    total_credits = round(float(_to_numeric(df[credit_col]).sum()), 2) if credit_col else None
    total_debits = round(float(_to_numeric(df[debit_col]).sum()), 2) if debit_col else None

    interest_credited = None
    if credit_col and desc_col:
        interest_rows = df[df[desc_col].astype(str).str.contains("interest", case=False, na=False)]
        if not interest_rows.empty:
            interest_credited = round(float(_to_numeric(interest_rows[credit_col]).sum()), 2)

    return {
        "total_credits": total_credits,
        "total_debits": total_debits,
        "interest_credited": interest_credited,
        "transaction_count": len(df),
    }


def parse_bank_statement_csv(csv_text: str) -> dict:
    try:
        df = pd.read_csv(io.StringIO(csv_text))
    except Exception:
        return {"fields": {}, "warnings": ["Couldn't parse this CSV — please check the file format."]}

    summary = _summarize_dataframe(df)
    warnings = []
    if summary["total_credits"] is None:
        warnings.append("No credit/deposit column detected — totals may be incomplete.")

    return {"fields": summary, "warnings": warnings}


def parse_bank_statement_pdf(text: str, tables: list[list[list[str]]]) -> dict:
    if not tables:
        # No structured table — fall back to whatever summary line the statement itself provides.
        fields = {
            "total_credits": find_amount_near_label(text, ["Total Credit", "Total Deposits"]),
            "total_debits": find_amount_near_label(text, ["Total Debit", "Total Withdrawals"]),
            "interest_credited": find_amount_near_label(text, ["Interest Credited", "Interest Earned"]),
            "transaction_count": None,
        }
        warnings = ["No transaction table detected — totals were read from summary text only, and may be incomplete."]
        return {"fields": fields, "warnings": warnings}

    # Combine all page tables into one DataFrame, assuming the first table's header applies.
    header = tables[0][0]
    rows = [row for table in tables for row in table[1:] if len(row) == len(header)]
    df = pd.DataFrame(rows, columns=header)
    summary = _summarize_dataframe(df)

    warnings = []
    if summary["total_credits"] is None and summary["total_debits"] is None:
        warnings.append("Couldn't identify credit/debit columns in the extracted table — please review manually.")

    return {"fields": summary, "warnings": warnings}
