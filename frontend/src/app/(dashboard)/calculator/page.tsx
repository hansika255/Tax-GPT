"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { motion, AnimatePresence } from "framer-motion";
import { Download, FileText, Calculator as CalculatorIcon } from "lucide-react";
import { Button } from "@/components/ui/button";
import { TaxCalculatorForm } from "@/components/calculator/tax-calculator-form";
import { RegimeComparisonSummary } from "@/components/calculator/regime-comparison-summary";
import { RegimeComparisonChart } from "@/components/calculator/regime-comparison-chart";
import { SlabBreakdownCard } from "@/components/calculator/slab-breakdown-card";
import { useTaxCalculator } from "@/hooks/use-tax-calculator";
import { useGenerateReport } from "@/hooks/use-tax-report";
import type { TaxCalculatorFormValues } from "@/lib/validators/tax-calculator";

export default function CalculatorPage() {
  const router = useRouter();
  const { mutate, data: result, isPending } = useTaxCalculator();
  const { mutate: generateReport, isPending: isGeneratingReport } = useGenerateReport();
  const [lastValues, setLastValues] = useState<TaxCalculatorFormValues | null>(null);

  function handleSubmit(values: TaxCalculatorFormValues) {
    setLastValues(values);
    mutate(values);
  }

  function handleGenerateReport() {
    if (!lastValues) return;
    generateReport(lastValues, {
      onSuccess: (report) => router.push(`/reports/${report.id}`),
    });
  }

  return (
    <div className="mx-auto max-w-6xl">
      <div className="mb-8 flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight">Tax Calculator</h1>
          <p className="mt-1 text-sm text-muted-foreground">
            Compare old vs. new regime with a full slab-by-slab breakdown.
          </p>
        </div>
        {result && (
          <div className="flex gap-2">
            <Button variant="outline" size="sm" onClick={() => window.print()}>
              <Download className="h-3.5 w-3.5" /> Print
            </Button>
            <Button size="sm" onClick={handleGenerateReport} isLoading={isGeneratingReport}>
              <FileText className="h-3.5 w-3.5" /> Generate full report
            </Button>
          </div>
        )}
      </div>

      <div className="grid gap-8 lg:grid-cols-2">
        <div>
          <TaxCalculatorForm onSubmit={handleSubmit} isLoading={isPending} />
        </div>

        <div className="lg:sticky lg:top-8 lg:self-start">
          <AnimatePresence mode="wait">
            {!result ? (
              <motion.div
                key="empty"
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                exit={{ opacity: 0 }}
                className="flex h-full min-h-[400px] flex-col items-center justify-center gap-3 rounded-2xl border border-dashed border-border text-center"
              >
                <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-brand-gradient text-white">
                  <CalculatorIcon className="h-6 w-6" />
                </div>
                <p className="max-w-xs text-sm text-muted-foreground">
                  Fill in your income and deductions to see your old vs. new regime comparison here.
                </p>
              </motion.div>
            ) : (
              <motion.div
                key="results"
                initial={{ opacity: 0, y: 12 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0 }}
                className="space-y-6"
              >
                <RegimeComparisonSummary result={result} />
                <RegimeComparisonChart result={result} />
              </motion.div>
            )}
          </AnimatePresence>
        </div>
      </div>

      {result && (
        <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.1 }} className="mt-8">
          <SlabBreakdownCard result={result} />
        </motion.div>
      )}
    </div>
  );
}
