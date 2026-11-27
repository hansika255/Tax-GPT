"""
Generic progressive-slab tax calculation, shared by both regimes.
"""
from app.services.tax_engine.config import SlabBand


def compute_slab_tax(taxable_income: float, slabs: list[SlabBand]) -> float:
    """Applies progressive slab rates to taxable_income. Slabs must be ordered ascending by up_to."""
    if taxable_income <= 0:
        return 0.0

    tax = 0.0
    lower_bound = 0.0

    for band in slabs:
        upper_bound = band["up_to"] if band["up_to"] is not None else float("inf")
        if taxable_income <= lower_bound:
            break

        taxed_in_band = min(taxable_income, upper_bound) - lower_bound
        if taxed_in_band > 0:
            tax += taxed_in_band * band["rate"]

        lower_bound = upper_bound

    return round(tax, 2)


def build_slab_breakdown(taxable_income: float, slabs: list[SlabBand]) -> list[dict]:
    """Returns a per-band breakdown for UI display (which slabs were hit and how much tax each contributed)."""
    breakdown = []
    lower_bound = 0.0

    for band in slabs:
        upper_bound = band["up_to"] if band["up_to"] is not None else float("inf")
        if taxable_income <= lower_bound:
            break

        taxed_in_band = max(0.0, min(taxable_income, upper_bound) - lower_bound)
        breakdown.append(
            {
                "from": lower_bound,
                "to": None if upper_bound == float("inf") else upper_bound,
                "rate": band["rate"],
                "taxable_amount": round(taxed_in_band, 2),
                "tax": round(taxed_in_band * band["rate"], 2),
            }
        )
        lower_bound = upper_bound

    return breakdown
