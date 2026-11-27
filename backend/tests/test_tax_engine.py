from app.schemas.tax_calculator import TaxCalculatorRequest
from app.services.tax_engine.capital_gains import compute_equity_capital_gains_tax
from app.services.tax_engine.deductions import compute_80c_deduction, compute_hra_exemption
from app.services.tax_engine.engine import calculate_tax_comparison


def test_new_regime_zero_tax_up_to_12l_taxable():
    # 12.75L salary - 75k standard deduction = 12L taxable -> 87A rebate wipes out all tax
    result = calculate_tax_comparison(TaxCalculatorRequest(annual_gross_salary=1_275_000))
    assert result.new_regime.taxable_income == 1_200_000
    assert result.new_regime.total_tax_payable == 0


def test_new_regime_marginal_relief_just_above_12l():
    # 12.25L taxable: tax is capped at the 25,000 excess over 12L, plus 4% cess
    result = calculate_tax_comparison(TaxCalculatorRequest(annual_gross_salary=1_300_000))
    assert result.new_regime.total_tax_payable == 26_000


def test_marginal_relief_ends_once_excess_exceeds_slab_tax():
    result = calculate_tax_comparison(TaxCalculatorRequest(annual_gross_salary=1_350_000))
    assert result.new_regime.slab_tax == 71_250
    assert result.new_regime.total_tax_payable == 74_100  # no relief: 71,250 + 4% cess


def test_old_regime_marginal_relief_near_5l():
    result = calculate_tax_comparison(TaxCalculatorRequest(annual_gross_salary=560_000))
    assert result.old_regime.taxable_income == 510_000
    assert result.old_regime.total_tax_payable == 10_400


def test_old_regime_wins_with_heavy_deductions():
    result = calculate_tax_comparison(
        TaxCalculatorRequest(
            annual_gross_salary=1_500_000,
            basic_salary_annual=750_000,
            hra_received_annual=300_000,
            rent_paid_annual=360_000,
            is_metro_city=True,
            investments_80c=150_000,
            health_insurance_self=25_000,
            nps_contribution_80ccd1b=50_000,
            home_loan_interest=200_000,
        )
    )
    assert result.recommended_regime == "old"
    assert result.old_regime.taxable_income == 740_000


def test_surcharge_applies_above_50l():
    result = calculate_tax_comparison(TaxCalculatorRequest(annual_gross_salary=6_000_000))
    assert result.new_regime.surcharge > 0


def test_hra_exemption_is_least_of_three():
    assert compute_hra_exemption(600_000, 240_000, 300_000, True) == 240_000
    assert compute_hra_exemption(600_000, 240_000, 100_000, True) == 40_000  # rent - 10% basic
    assert compute_hra_exemption(600_000, 240_000, 0, True) == 0


def test_80c_is_capped():
    assert compute_80c_deduction(400_000) == 150_000


def test_equity_capital_gains():
    result = compute_equity_capital_gains_tax(stcg_equity=100_000, ltcg_equity=200_000)
    assert result["stcg_tax"] == 20_000
    assert result["ltcg_tax"] == 9_375  # (200k - 125k exemption) * 12.5%
