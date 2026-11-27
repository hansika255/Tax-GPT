"use client";

import { useParams } from "next/navigation";
import { useState } from "react";
import { AlertTriangle, CheckCircle2, Download, FileSpreadsheet, Sparkles } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { RegimeComparisonSummary } from "@/components/calculator/regime-comparison-summary";
import { RegimeComparisonChart } from "@/components/calculator/regime-comparison-chart";
import { SlabBreakdownCard } from "@/components/calculator/slab-breakdown-card";
import { useReportDetail } from "@/hooks/use-tax-report";
import { taxReportService } from "@/services/tax-report.service";

export default function ReportDetailPage() {
  const params = useParams<{ id: string }>();
  const { data: report, isLoading } = useReportDetail(params.id);
  const [downloading, setDownloading] = useState<"pdf" | "excel" | null>(null);

  async function handleDownload(format: "pdf" | "excel") {
    if (!report) return;
    setDownloading(format);
    try {
      if (format === "pdf") {
        await taxReportService.downloadPdf(report.id, report.financial_year);
      } else {
        await taxReportService.downloadExcel(report.id, report.financial_year);
      }
    } finally {
      setDownloading(null);
    }
  }

  if (isLoading) {
    return (
      <div className="mx-auto max-w-6xl space-y-6">
        <Skeleton className="h-10 w-64" />
        <Skeleton className="h-56 w-full rounded-2xl" />
      </div>
    );
  }

  if (!report) return null;

  return (
    <div className="mx-auto max-w-6xl">
      <div className="mb-8 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight">Tax Report — FY {report.financial_year}</h1>
          <p className="mt-1 text-sm text-muted-foreground">
            Generated {new Date(report.generated_at).toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric" })}
          </p>
        </div>
        <div className="flex gap-2">
          <Button variant="outline" size="sm" onClick={() => handleDownload("excel")} isLoading={downloading === "excel"}>
            <FileSpreadsheet className="h-3.5 w-3.5" /> Export Excel
          </Button>
          <Button size="sm" onClick={() => handleDownload("pdf")} isLoading={downloading === "pdf"}>
            <Download className="h-3.5 w-3.5" /> Export PDF
          </Button>
        </div>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <RegimeComparisonSummary result={report.calculation_result} />
        <RegimeComparisonChart result={report.calculation_result} />
      </div>

      <div className="mt-6">
        <SlabBreakdownCard result={report.calculation_result} />
      </div>

      <div className="mt-6 grid gap-6 lg:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <AlertTriangle className="h-4 w-4 text-amber-500" />
              Missing Documents
            </CardTitle>
          </CardHeader>
          <CardContent>
            {report.missing_documents.length === 0 ? (
              <div className="flex items-center gap-2 text-sm text-emerald-600 dark:text-emerald-400">
                <CheckCircle2 className="h-4 w-4" />
                All required documents are on file.
              </div>
            ) : (
              <ul className="space-y-2">
                {report.missing_documents.map((item, i) => (
                  <li key={i} className="flex items-start gap-2 text-sm">
                    <AlertTriangle className="mt-0.5 h-3.5 w-3.5 shrink-0 text-amber-500" />
                    <span className="text-foreground/80">{item}</span>
                  </li>
                ))}
              </ul>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Sparkles className="h-4 w-4 text-primary-500" />
              Recommended Actions
            </CardTitle>
          </CardHeader>
          <CardContent>
            <ul className="space-y-2">
              {report.recommended_actions.map((action, i) => (
                <li key={i} className="flex items-start gap-2 text-sm">
                  <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-primary-500" />
                  <span className="text-foreground/80">{action}</span>
                </li>
              ))}
            </ul>
          </CardContent>
        </Card>
      </div>

      <p className="mt-6 text-center text-xs text-muted-foreground">
        This report is generated for informational purposes and does not constitute professional tax advice.
        Please verify figures against official documents and consult a chartered accountant for complex situations.
      </p>
    </div>
  );
}
