from pydantic import BaseModel, Field


class TaxCalculatorRequest(BaseModel):
    # --- Income ---
    annual_gross_salary: float = Field(ge=0, description="CTC minus employer PF/perquisites, before any deductions")
    basic_salary_annual: float = Field(default=0, ge=0)
    other_income: float = Field(default=0, ge=0, description="Interest, rental income, etc. taxed at slab rate")

    # --- HRA ---
    hra_received_annual: float = Field(default=0, ge=0)
    rent_paid_annual: float = Field(default=0, ge=0)
    is_metro_city: bool = False

    # --- Chapter VI-A deductions (old regime only) ---
    investments_80c: float = Field(default=0, ge=0)
    health_insurance_self: float = Field(default=0, ge=0)
    health_insurance_parents: float = Field(default=0, ge=0)
    self_is_senior_citizen: bool = False
    parents_are_senior_citizens: bool = False
    nps_contribution_80ccd1b: float = Field(default=0, ge=0)
    home_loan_interest: float = Field(default=0, ge=0)
    home_loan_is_self_occupied: bool = True
    education_loan_interest: float = Field(default=0, ge=0)

    # --- Capital gains (equity only, taxed separately under both regimes) ---
    stcg_equity: float = Field(default=0, ge=0)
    ltcg_equity: float = Field(default=0, ge=0)

    # --- TDS already paid, for refund estimate ---
    tds_paid: float = Field(default=0, ge=0)


class SlabBreakdownItem(BaseModel):
    from_amount: float
    to_amount: float | None
    rate: float
    taxable_amount: float
    tax: float


class RegimeResult(BaseModel):
    gross_income: float
    standard_deduction: float
    total_deductions: float
    taxable_income: float
    slab_tax: float
    rebate_87a: float
    tax_after_rebate: float
    surcharge: float
    cess: float
    capital_gains_tax: float
    total_tax_payable: float
    slab_breakdown: list[SlabBreakdownItem]
    deduction_breakdown: dict[str, float]


class TaxCalculatorResponse(BaseModel):
    financial_year: str
    old_regime: RegimeResult
    new_regime: RegimeResult
    recommended_regime: str  # "old" | "new"
    savings_by_recommended: float
    refund_estimate: float
