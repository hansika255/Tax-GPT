"use client";

import { useMutation } from "@tanstack/react-query";
import { useQueryClient } from "@tanstack/react-query";
import { toast } from "sonner";
import { taxCalculatorService } from "@/services/tax-calculator.service";
import type { TaxCalculatorInput } from "@/types/tax-calculator";

export function useTaxCalculator() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (input: TaxCalculatorInput) => taxCalculatorService.calculate(input),
    onSuccess: () => {
      // The dashboard's tax status card should reflect the new calculation.
      queryClient.invalidateQueries({ queryKey: ["dashboard-summary"] });
    },
    onError: () => {
      toast.error("Couldn't calculate your tax. Please check your inputs and try again.");
    },
  });
}
