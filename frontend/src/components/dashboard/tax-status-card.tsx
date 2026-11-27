import Link from "next/link";
import { TrendingDown, ArrowRight } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import type { TaxStatus } from "@/types/dashboard";

function formatINR(value: number) {
  return new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 }).format(value);
}

export function TaxStatusCard({ taxStatus }: { taxStatus: TaxStatus | null }) {
  if (!taxStatus) {
    return (
      <Card className="bg-brand-gradient text-white">
        <CardContent className="flex flex-col items-start gap-3 py-8">
          <h3 className="text-lg font-semibold">Run your first tax calculation</h3>
          <p className="text-sm text-white/85">
            Enter your income and deductions to see your old vs. new regime comparison here.
          </p>
          <Button variant="outline" className="border-white/40 bg-white/10 text-white hover:bg-white/20" asChild>
            <Link href="/calculator">
              Go to calculator <ArrowRight className="h-4 w-4" />
            </Link>
          </Button>
        </CardContent>
      </Card>
    );
  }

  const recommended = taxStatus.recommended_regime;

  return (
    <Card className="overflow-hidden bg-brand-gradient text-white">
      <CardContent className="py-6">
        <div className="flex items-center justify-between">
          <span className="text-sm text-white/80">FY {taxStatus.financial_year}</span>
          <span className="rounded-full bg-white/15 px-3 py-1 text-xs font-medium">
            {recommended === "old" ? "Old Regime recommended" : "New Regime recommended"}
          </span>
        </div>

        <div className="mt-4 flex items-end gap-2">
          <span className="text-3xl font-semibold md:text-4xl">
            {formatINR(recommended === "old" ? taxStatus.tax_payable_old_regime : taxStatus.tax_payable_new_regime)}
          </span>
          <span className="mb-1 text-sm text-white/80">estimated tax payable</span>
        </div>

        {taxStatus.savings_by_recommended > 0 && (
          <div className="mt-2 flex items-center gap-1.5 text-sm text-white/90">
            <TrendingDown className="h-4 w-4" />
            You save {formatINR(taxStatus.savings_by_recommended)} vs. the other regime
          </div>
        )}

        <div className="mt-6 grid grid-cols-3 gap-4 border-t border-white/20 pt-4 text-sm">
          <div>
            <div className="text-white/70">Gross income</div>
            <div className="font-medium">{formatINR(taxStatus.gross_income)}</div>
          </div>
          <div>
            <div className="text-white/70">Deductions</div>
            <div className="font-medium">{formatINR(taxStatus.total_deductions)}</div>
          </div>
          <div>
            <div className="text-white/70">Refund est.</div>
            <div className="font-medium">{formatINR(taxStatus.refund_estimate)}</div>
          </div>
        </div>

        <Button variant="outline" className="mt-6 border-white/40 bg-white/10 text-white hover:bg-white/20" size="sm" asChild>
          <Link href="/calculator">
            View full breakdown <ArrowRight className="h-4 w-4" />
          </Link>
        </Button>
      </CardContent>
    </Card>
  );
}
