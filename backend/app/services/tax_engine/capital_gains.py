"""
Equity capital gains are taxed at special flat rates under Section 111A (STCG) and
112A (LTCG), separate from slab-rate income, under BOTH regimes. Scope: listed equity
shares and equity mutual funds only — other asset classes (debt funds, property, gold)
follow different holding-period and indexation rules not covered by this MVP.
"""
from app.services.tax_engine.config import ACTIVE_TAX_RULES


def compute_equity_capital_gains_tax(stcg_equity: float, ltcg_equity: float) -> dict:
    rules = ACTIVE_TAX_RULES["capital_gains"]

    stcg_tax = round(max(0.0, stcg_equity) * rules["stcg_equity_rate"], 2)

    taxable_ltcg = max(0.0, ltcg_equity - rules["ltcg_equity_exemption"])
    ltcg_tax = round(taxable_ltcg * rules["ltcg_equity_rate"], 2)

    return {
        "stcg_equity": stcg_equity,
        "ltcg_equity": ltcg_equity,
        "ltcg_exemption_applied": min(ltcg_equity, rules["ltcg_equity_exemption"]),
        "stcg_tax": stcg_tax,
        "ltcg_tax": ltcg_tax,
        "total_capital_gains_tax": round(stcg_tax + ltcg_tax, 2),
    }
