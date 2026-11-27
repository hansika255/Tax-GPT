"""
Tax rule configuration, versioned by financial year.
This is the ONLY place slab rates, standard deductions, rebate thresholds, and surcharge
bands should live — everything else in the tax engine reads from here. When a new Union
Budget changes these figures, add a new FY key rather than editing calculation logic.

Source (verified July 2026): Finance Act 2025, retained unchanged by Union Budget 2026
for FY 2026-27. Old regime slabs unchanged for several years.
"""
from typing import TypedDict


class SlabBand(TypedDict):
    up_to: float | None  # None means "and above"
    rate: float  # as a decimal, e.g. 0.05 for 5%


class SurchargeBand(TypedDict):
    above_income: float
    rate: float


class RegimeRules(TypedDict):
    standard_deduction: float
    slabs: list[SlabBand]
    rebate_87a_income_limit: float
    rebate_87a_max_amount: float
    surcharge_bands: list[SurchargeBand]
    surcharge_cap: float | None
    cess_rate: float


class FYTaxRules(TypedDict):
    financial_year: str
    old_regime: RegimeRules
    new_regime: RegimeRules
    deduction_caps: dict[str, float]
    capital_gains: dict[str, float]


TAX_RULES_FY_2025_26: FYTaxRules = {
    "financial_year": "2025-26",
    "old_regime": {
        "standard_deduction": 50_000,
        "slabs": [
            {"up_to": 250_000, "rate": 0.0},
            {"up_to": 500_000, "rate": 0.05},
            {"up_to": 1_000_000, "rate": 0.20},
            {"up_to": None, "rate": 0.30},
        ],
        "rebate_87a_income_limit": 500_000,
        "rebate_87a_max_amount": 12_500,
        "surcharge_bands": [
            {"above_income": 5_000_000, "rate": 0.10},
            {"above_income": 10_000_000, "rate": 0.15},
            {"above_income": 20_000_000, "rate": 0.25},
            {"above_income": 50_000_000, "rate": 0.37},
        ],
        "surcharge_cap": None,
        "cess_rate": 0.04,
    },
    "new_regime": {
        "standard_deduction": 75_000,
        "slabs": [
            {"up_to": 400_000, "rate": 0.0},
            {"up_to": 800_000, "rate": 0.05},
            {"up_to": 1_200_000, "rate": 0.10},
            {"up_to": 1_600_000, "rate": 0.15},
            {"up_to": 2_000_000, "rate": 0.20},
            {"up_to": 2_400_000, "rate": 0.25},
            {"up_to": None, "rate": 0.30},
        ],
        "rebate_87a_income_limit": 1_200_000,
        "rebate_87a_max_amount": 60_000,
        "surcharge_bands": [
            {"above_income": 5_000_000, "rate": 0.10},
            {"above_income": 10_000_000, "rate": 0.15},
            {"above_income": 20_000_000, "rate": 0.25},
        ],
        "surcharge_cap": 0.25,  # New regime surcharge never exceeds 25%, unlike old regime's 37%
        "cess_rate": 0.04,
    },
    "deduction_caps": {
        "section_80c": 150_000,
        "section_80d_self_below_60": 25_000,
        "section_80d_self_senior": 50_000,
        "section_80d_parents_below_60": 25_000,
        "section_80d_parents_senior": 50_000,
        "section_80ccd_1b_nps": 50_000,
        "home_loan_interest_self_occupied": 200_000,
        # Section 80E (education loan interest) has no upper cap by design.
    },
    "capital_gains": {
        "ltcg_equity_exemption": 125_000,
        "ltcg_equity_rate": 0.125,
        "stcg_equity_rate": 0.20,
    },
}

# Alias — the engine always calculates against the currently active FY.
ACTIVE_TAX_RULES = TAX_RULES_FY_2025_26
