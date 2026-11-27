"use client";

import Link from "next/link";
import { FileText, Calculator } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Skeleton } from "@/components/ui/skeleton";
import { ReportHistoryItem } from "@/components/reports/report-history-item";
import { useReports } from "@/hooks/use-tax-report";

export default function ReportsPage() {
  const { data: reports, isLoading } = useReports();

  return (
    <div className="mx-auto max-w-4xl">
      <div className="mb-8 flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight">Tax Report</h1>
          <p className="mt-1 text-sm text-muted-foreground">
            Full income, deduction, and tax breakdowns — ready to export as PDF or Excel.
          </p>
        </div>
        <Button asChild size="sm">
          <Link href="/calculator">
            <Calculator className="h-3.5 w-3.5" /> New calculation
          </Link>
        </Button>
      </div>

      {isLoading ? (
        <div className="space-y-3">
          {Array.from({ length: 3 }).map((_, i) => (
            <Skeleton key={i} className="h-20 w-full rounded-2xl" />
          ))}
        </div>
      ) : reports && reports.length > 0 ? (
        <div className="space-y-3">
          {reports.map((report) => (
            <ReportHistoryItem key={report.id} report={report} />
          ))}
        </div>
      ) : (
        <div className="flex flex-col items-center gap-3 rounded-2xl border border-dashed border-border py-16 text-center">
          <FileText className="h-8 w-8 text-muted-foreground" />
          <p className="text-sm text-muted-foreground">No reports yet.</p>
          <Button size="sm" asChild>
            <Link href="/calculator">Run the Tax Calculator to generate one</Link>
          </Button>
        </div>
      )}
    </div>
  );
}
