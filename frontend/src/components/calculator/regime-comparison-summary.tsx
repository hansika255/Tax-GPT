import { CheckCircle2, TrendingDown } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { cn } from "@/lib/utils";
import type { TaxCalculatorResult } from "@/types/tax-calculator";

function formatINR(value: number) {
  return new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 }).format(value);
}

export function RegimeComparisonSummary({ result }: { result: TaxCalculatorResult }) {
  const regimes: { key: "old" | "new"; label: string }[] = [
    { key: "old", label: "Old Regime" },
    { key: "new", label: "New Regime" },
  ];

  return (
    <div className="space-y-4">
      <div className="flex items-center gap-2 rounded-2xl bg-brand-gradient p-4 text-white">
        <CheckCircle2 className="h-5 w-5 shrink-0" />
        <div>
          <div className="text-sm font-medium">
            {result.recommended_regime === "old" ? "Old Regime" : "New Regime"} saves you more
          </div>
          <div className="text-xs text-white/85">
            You save {formatINR(result.savings_by_recommended)} compared to the other regime for FY {result.financial_year}
          </div>
        </div>
      </div>

      <div className="grid gap-4 sm:grid-cols-2">
        {regimes.map(({ key, label }) => {
          const regime = key === "old" ? result.old_regime : result.new_regime;
          const isRecommended = result.recommended_regime === key;
          return (
            <Card
              key={key}
              className={cn(isRecommended && "border-primary-500 shadow-glow")}
            >
              <CardContent className="py-5">
                <div className="flex items-center justify-between">
                  <span className="text-sm font-medium">{label}</span>
                  {isRecommended && (
                    <span className="rounded-full bg-primary-50 px-2.5 py-0.5 text-[10px] font-medium text-primary-700 dark:bg-primary-900/30 dark:text-primary-300">
                      Recommended
                    </span>
                  )}
                </div>
                <div className="mt-3 text-2xl font-semibold">{formatINR(regime.total_tax_payable)}</div>
                <div className="mt-1 text-xs text-muted-foreground">total tax payable</div>

                <div className="mt-4 space-y-1.5 border-t border-border pt-3 text-xs">
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Taxable income</span>
                    <span>{formatINR(regime.taxable_income)}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Deductions claimed</span>
                    <span>{formatINR(regime.total_deductions)}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Rebate (Sec 87A)</span>
                    <span>{formatINR(regime.rebate_87a)}</span>
                  </div>
                  {regime.surcharge > 0 && (
                    <div className="flex justify-between">
                      <span className="text-muted-foreground">Surcharge</span>
                      <span>{formatINR(regime.surcharge)}</span>
                    </div>
                  )}
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Health & education cess</span>
                    <span>{formatINR(regime.cess)}</span>
                  </div>
                  {regime.capital_gains_tax > 0 && (
                    <div className="flex justify-between">
                      <span className="text-muted-foreground">Capital gains tax</span>
                      <span>{formatINR(regime.capital_gains_tax)}</span>
                    </div>
                  )}
                </div>
              </CardContent>
            </Card>
          );
        })}
      </div>

      {result.refund_estimate > 0 && (
        <div className="flex items-center gap-2 rounded-xl border border-emerald-200 bg-emerald-50 p-3 text-sm text-emerald-700 dark:border-emerald-900 dark:bg-emerald-950/30 dark:text-emerald-400">
          <TrendingDown className="h-4 w-4 shrink-0" />
          Based on your TDS paid, you&apos;re due an estimated refund of {formatINR(result.refund_estimate)}.
        </div>
      )}
    </div>
  );
}
