"""
Orchestrates a full tax computation for one regime, and compares both regimes.
This is the only module that should be called from the API layer.
"""
from app.schemas.tax_calculator import RegimeResult, SlabBreakdownItem, TaxCalculatorRequest, TaxCalculatorResponse
from app.services.tax_engine.capital_gains import compute_equity_capital_gains_tax
from app.services.tax_engine.config import ACTIVE_TAX_RULES, RegimeRules
from app.services.tax_engine.deductions import (
    compute_80c_deduction,
    compute_80d_deduction,
    compute_education_loan_interest_deduction,
    compute_hra_exemption,
    compute_home_loan_interest_deduction,
    compute_nps_80ccd1b_deduction,
)
from app.services.tax_engine.slabs import build_slab_breakdown, compute_slab_tax
from app.services.tax_engine.surcharge import compute_surcharge_with_marginal_relief


def _compute_regime(payload: TaxCalculatorRequest, rules: RegimeRules, allow_deductions: bool) -> RegimeResult:
    gross_income = payload.annual_gross_salary + payload.other_income

    deduction_breakdown: dict[str, float] = {"standard_deduction": rules["standard_deduction"]}

    if allow_deductions:
        hra_exemption = compute_hra_exemption(
            payload.basic_salary_annual, payload.hra_received_annual, payload.rent_paid_annual, payload.is_metro_city
        )
        deduction_breakdown["hra_exemption"] = hra_exemption
        deduction_breakdown["section_80c"] = compute_80c_deduction(payload.investments_80c)
        deduction_breakdown["section_80d"] = compute_80d_deduction(
            payload.health_insurance_self,
            payload.health_insurance_parents,
            payload.self_is_senior_citizen,
            payload.parents_are_senior_citizens,
        )
        deduction_breakdown["nps_80ccd1b"] = compute_nps_80ccd1b_deduction(payload.nps_contribution_80ccd1b)
        deduction_breakdown["home_loan_interest"] = compute_home_loan_interest_deduction(
            payload.home_loan_interest, payload.home_loan_is_self_occupied
        )
        deduction_breakdown["education_loan_interest"] = compute_education_loan_interest_deduction(
            payload.education_loan_interest
        )

    total_deductions = round(sum(deduction_breakdown.values()), 2)
    taxable_income = max(0.0, round(gross_income - total_deductions, 2))

    slab_tax = compute_slab_tax(taxable_income, rules["slabs"])
    breakdown_raw = build_slab_breakdown(taxable_income, rules["slabs"])
    slab_breakdown = [
        SlabBreakdownItem(from_amount=b["from"], to_amount=b["to"], rate=b["rate"], taxable_amount=b["taxable_amount"], tax=b["tax"])
        for b in breakdown_raw
    ]

    if taxable_income <= rules["rebate_87a_income_limit"]:
        rebate = min(slab_tax, rules["rebate_87a_max_amount"])
        tax_after_rebate = max(0.0, round(slab_tax - rebate, 2))
    else:
        # Marginal relief: tax is capped at the amount of income exceeding the rebate
        # threshold, for as long as that's less than the uncapped slab tax. This prevents
        # a cliff-edge jump in liability for income just above the threshold.
        excess_income = round(taxable_income - rules["rebate_87a_income_limit"], 2)
        if slab_tax > excess_income:
            tax_after_rebate = excess_income
            rebate = round(slab_tax - excess_income, 2)
        else:
            tax_after_rebate = slab_tax
            rebate = 0.0

    surcharge = compute_surcharge_with_marginal_relief(
        taxable_income, tax_after_rebate, rules["surcharge_bands"], rules["surcharge_cap"]
    )

    cess = round((tax_after_rebate + surcharge) * rules["cess_rate"], 2)

    cg_result = compute_equity_capital_gains_tax(payload.stcg_equity, payload.ltcg_equity)
    capital_gains_tax = cg_result["total_capital_gains_tax"]

    total_tax_payable = round(tax_after_rebate + surcharge + cess + capital_gains_tax, 2)

    return RegimeResult(
        gross_income=gross_income,
        standard_deduction=rules["standard_deduction"],
        total_deductions=total_deductions,
        taxable_income=taxable_income,
        slab_tax=slab_tax,
        rebate_87a=rebate,
        tax_after_rebate=tax_after_rebate,
        surcharge=surcharge,
        cess=cess,
        capital_gains_tax=capital_gains_tax,
        total_tax_payable=total_tax_payable,
        slab_breakdown=slab_breakdown,
        deduction_breakdown=deduction_breakdown,
    )


def calculate_tax_comparison(payload: TaxCalculatorRequest) -> TaxCalculatorResponse:
    rules = ACTIVE_TAX_RULES

    old_result = _compute_regime(payload, rules["old_regime"], allow_deductions=True)
    new_result = _compute_regime(payload, rules["new_regime"], allow_deductions=False)

    recommended = "old" if old_result.total_tax_payable <= new_result.total_tax_payable else "new"
    savings = round(abs(old_result.total_tax_payable - new_result.total_tax_payable), 2)

    recommended_tax = old_result.total_tax_payable if recommended == "old" else new_result.total_tax_payable
    refund_estimate = round(max(0.0, payload.tds_paid - recommended_tax), 2)

    return TaxCalculatorResponse(
        financial_year=rules["financial_year"],
        old_regime=old_result,
        new_regime=new_result,
        recommended_regime=recommended,
        savings_by_recommended=savings,
        refund_estimate=refund_estimate,
    )
