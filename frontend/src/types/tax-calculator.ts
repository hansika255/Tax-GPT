export interface TaxCalculatorInput {
  annual_gross_salary: number;
  basic_salary_annual: number;
  other_income: number;
  hra_received_annual: number;
  rent_paid_annual: number;
  is_metro_city: boolean;
  investments_80c: number;
  health_insurance_self: number;
  health_insurance_parents: number;
  self_is_senior_citizen: boolean;
  parents_are_senior_citizens: boolean;
  nps_contribution_80ccd1b: number;
  home_loan_interest: number;
  home_loan_is_self_occupied: boolean;
  education_loan_interest: number;
  stcg_equity: number;
  ltcg_equity: number;
  tds_paid: number;
}

export interface SlabBreakdownItem {
  from_amount: number;
  to_amount: number | null;
  rate: number;
  taxable_amount: number;
  tax: number;
}

export interface RegimeResult {
  gross_income: number;
  standard_deduction: number;
  total_deductions: number;
  taxable_income: number;
  slab_tax: number;
  rebate_87a: number;
  tax_after_rebate: number;
  surcharge: number;
  cess: number;
  capital_gains_tax: number;
  total_tax_payable: number;
  slab_breakdown: SlabBreakdownItem[];
  deduction_breakdown: Record<string, number>;
}

export interface TaxCalculatorResult {
  financial_year: string;
  old_regime: RegimeResult;
  new_regime: RegimeResult;
  recommended_regime: "old" | "new";
  savings_by_recommended: number;
  refund_estimate: number;
}
