import { api } from "@/lib/api-client";
import type { TaxCalculatorInput, TaxCalculatorResult } from "@/types/tax-calculator";

export const taxCalculatorService = {
  async calculate(input: TaxCalculatorInput) {
    const { data } = await api.post<TaxCalculatorResult>("/tax-calculations/calculate", input);
    return data;
  },
};
