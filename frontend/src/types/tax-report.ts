import type { TaxCalculatorInput, TaxCalculatorResult } from "@/types/tax-calculator";

export interface TaxReportSummary {
  id: string;
  financial_year: string;
  recommended_regime: "old" | "new";
  total_tax_payable: number;
  generated_at: string;
}

export interface TaxReportDetail {
  id: string;
  financial_year: string;
  calculation_result: TaxCalculatorResult;
  missing_documents: string[];
  recommended_actions: string[];
  generated_at: string;
}

export interface GenerateReportRequest {
  calculation_input: TaxCalculatorInput;
}
