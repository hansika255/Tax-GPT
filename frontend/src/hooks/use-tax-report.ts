"use client";

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { toast } from "sonner";
import { taxReportService } from "@/services/tax-report.service";
import type { TaxCalculatorInput } from "@/types/tax-calculator";

export function useReports() {
  return useQuery({
    queryKey: ["reports"],
    queryFn: taxReportService.list,
  });
}

export function useReportDetail(id: string | null) {
  return useQuery({
    queryKey: ["report", id],
    queryFn: () => taxReportService.getDetail(id as string),
    enabled: !!id,
  });
}

export function useGenerateReport() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (calculationInput: TaxCalculatorInput) => taxReportService.generate(calculationInput),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["reports"] });
      toast.success("Tax report generated.");
    },
    onError: () => {
      toast.error("Couldn't generate the report. Please try again.");
    },
  });
}
