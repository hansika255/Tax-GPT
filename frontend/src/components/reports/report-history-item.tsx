import Link from "next/link";
import { FileText, ChevronRight } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import type { TaxReportSummary } from "@/types/tax-report";

function formatINR(value: number) {
  return new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 }).format(value);
}

export function ReportHistoryItem({ report }: { report: TaxReportSummary }) {
  return (
    <Link href={`/reports/${report.id}`}>
      <Card className="transition-all hover:-translate-y-0.5 hover:shadow-glow">
        <CardContent className="flex items-center justify-between py-4">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-muted">
              <FileText className="h-5 w-5 text-muted-foreground" />
            </div>
            <div>
              <div className="text-sm font-medium">FY {report.financial_year} Tax Report</div>
              <div className="text-xs text-muted-foreground">
                {report.recommended_regime === "old" ? "Old" : "New"} Regime · {formatINR(report.total_tax_payable)} ·{" "}
                {new Date(report.generated_at).toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" })}
              </div>
            </div>
          </div>
          <ChevronRight className="h-4 w-4 text-muted-foreground" />
        </CardContent>
      </Card>
    </Link>
  );
}
