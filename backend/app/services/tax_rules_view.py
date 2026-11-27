"""
Exposes the active tax rule configuration for read-only admin viewing. Rules
themselves are versioned in code (app/services/tax_engine/config.py) by design — see
that file's docstring — so this is a transparency/audit view, not an editing surface.
Changing tax rules for a new financial year means adding a new FY entry in code and
redeploying, which is intentional: tax law changes should go through code review, not
a runtime admin toggle.
"""
from app.services.tax_engine.config import ACTIVE_TAX_RULES


def get_active_tax_rules_summary() -> dict:
    return {
        "financial_year": ACTIVE_TAX_RULES["financial_year"],
        "old_regime_slabs": ACTIVE_TAX_RULES["old_regime"]["slabs"],
        "new_regime_slabs": ACTIVE_TAX_RULES["new_regime"]["slabs"],
        "deduction_caps": ACTIVE_TAX_RULES["deduction_caps"],
        "capital_gains": ACTIVE_TAX_RULES["capital_gains"],
    }
