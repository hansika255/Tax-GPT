"""
Surcharge calculation with marginal relief, applied on top of slab tax (before cess).
"""
from app.services.tax_engine.config import SurchargeBand


def compute_surcharge_rate(total_income: float, bands: list[SurchargeBand], cap: float | None) -> float:
    """Returns the applicable surcharge rate (not amount) for the given income."""
    applicable_rate = 0.0
    for band in sorted(bands, key=lambda b: b["above_income"]):
        if total_income > band["above_income"]:
            applicable_rate = band["rate"]
    if cap is not None:
        applicable_rate = min(applicable_rate, cap)
    return applicable_rate


def compute_surcharge_with_marginal_relief(
    total_income: float, base_tax: float, bands: list[SurchargeBand], cap: float | None
) -> float:
    """
    Marginal relief ensures that a taxpayer just crossing a surcharge threshold doesn't
    pay disproportionately more than someone just below it. Surcharge + increase in tax
    is capped at the amount of income above the threshold.
    """
    rate = compute_surcharge_rate(total_income, bands, cap)
    if rate == 0:
        return 0.0

    raw_surcharge = base_tax * rate

    # Find the threshold that triggered this rate to apply marginal relief at that boundary.
    triggering_threshold = max(
        (b["above_income"] for b in bands if total_income > b["above_income"] and b["rate"] <= rate),
        default=None,
    )
    if triggering_threshold is None:
        return round(raw_surcharge, 2)

    income_over_threshold = total_income - triggering_threshold
    tax_plus_surcharge = base_tax + raw_surcharge
    # Tax at the threshold itself (no surcharge, since income == threshold means not > threshold)
    max_allowed = base_tax + income_over_threshold

    if tax_plus_surcharge > max_allowed:
        raw_surcharge = max(0.0, max_allowed - base_tax)

    return round(raw_surcharge, 2)
