from app.services.documents.parsers.regex_utils import find_amount_near_label


def parse_capital_gains_report(text: str) -> dict:
    extracted = {
        "stcg_equity": find_amount_near_label(text, ["Short Term Capital Gain", "STCG", "Short-term Gains"]),
        "ltcg_equity": find_amount_near_label(text, ["Long Term Capital Gain", "LTCG", "Long-term Gains"]),
        "total_realized_gain": find_amount_near_label(text, ["Total Realized Gain", "Net Gain", "Total Gain"]),
    }

    warnings = []
    if extracted["stcg_equity"] is None and extracted["ltcg_equity"] is None:
        warnings.append("Couldn't detect STCG/LTCG figures — this may not be a standard capital gains statement.")

    return {"fields": extracted, "warnings": warnings}
