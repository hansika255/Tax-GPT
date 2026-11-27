"""
Deduction and exemption calculators for the old regime. The new regime disallows
almost all of these (see config.py comment); only NPS employer contribution and
home-loan interest on let-out property survive there, which is out of scope for
this MVP calculator focused on salaried individuals.
"""
from app.services.tax_engine.config import ACTIVE_TAX_RULES


def compute_hra_exemption(basic_salary_annual: float, hra_received_annual: float, rent_paid_annual: float, is_metro: bool) -> float:
    """
    HRA exemption is the LEAST of:
      1. Actual HRA received
      2. Rent paid minus 10% of basic salary
      3. 50% of basic salary (metro) or 40% (non-metro)
    """
    if hra_received_annual <= 0 or rent_paid_annual <= 0:
        return 0.0

    rent_minus_basic = max(0.0, rent_paid_annual - 0.10 * basic_salary_annual)
    salary_percent_limit = (0.50 if is_metro else 0.40) * basic_salary_annual

    exemption = min(hra_received_annual, rent_minus_basic, salary_percent_limit)
    return round(max(0.0, exemption), 2)


def compute_80c_deduction(investments_80c: float) -> float:
    return round(min(investments_80c, ACTIVE_TAX_RULES["deduction_caps"]["section_80c"]), 2)


def compute_80d_deduction(
    self_premium: float, parents_premium: float, self_is_senior: bool, parents_are_senior: bool
) -> float:
    caps = ACTIVE_TAX_RULES["deduction_caps"]
    self_cap = caps["section_80d_self_senior"] if self_is_senior else caps["section_80d_self_below_60"]
    parents_cap = caps["section_80d_parents_senior"] if parents_are_senior else caps["section_80d_parents_below_60"]

    return round(min(self_premium, self_cap) + min(parents_premium, parents_cap), 2)


def compute_nps_80ccd1b_deduction(nps_contribution: float) -> float:
    return round(min(nps_contribution, ACTIVE_TAX_RULES["deduction_caps"]["section_80ccd_1b_nps"]), 2)


def compute_home_loan_interest_deduction(interest_paid: float, is_self_occupied: bool) -> float:
    if not is_self_occupied:
        # Let-out property has no cap under the old regime, but that's an edge case
        # outside this MVP's salaried-individual focus — treat as fully deductible.
        return round(interest_paid, 2)
    return round(min(interest_paid, ACTIVE_TAX_RULES["deduction_caps"]["home_loan_interest_self_occupied"]), 2)


def compute_education_loan_interest_deduction(interest_paid: float) -> float:
    # Section 80E: no cap, but only the interest component (not principal) qualifies.
    return round(max(0.0, interest_paid), 2)
