import Link from "next/link";
import { FileText, Upload, CheckCircle2, Loader2, XCircle } from "lucide-react";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import type { DocumentItem } from "@/types/dashboard";

const STATUS_CONFIG: Record<DocumentItem["status"], { icon: typeof CheckCircle2; className: string; label: string }> = {
  processed: { icon: CheckCircle2, className: "text-emerald-500", label: "Processed" },
  processing: { icon: Loader2, className: "text-amber-500 animate-spin", label: "Processing" },
  uploaded: { icon: FileText, className: "text-muted-foreground", label: "Uploaded" },
  failed: { icon: XCircle, className: "text-red-500", label: "Failed" },
};

const DOC_TYPE_LABELS: Record<string, string> = {
  form_16: "Form 16",
  salary_slip: "Salary Slip",
  ais: "AIS",
  tis: "TIS",
  bank_statement: "Bank Statement",
  investment_proof: "Investment Proof",
  capital_gains_report: "Capital Gains Report",
  other: "Document",
};

export function SavedDocumentsCard({ documents }: { documents: DocumentItem[] }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Saved Documents</CardTitle>
        <Button size="sm" variant="outline" asChild>
          <Link href="/documents">
            <Upload className="h-3.5 w-3.5" /> Upload
          </Link>
        </Button>
      </CardHeader>
      <CardContent>
        {documents.length === 0 ? (
          <div className="flex flex-col items-center gap-2 py-8 text-center">
            <FileText className="h-8 w-8 text-muted-foreground" />
            <p className="text-sm text-muted-foreground">No documents uploaded yet.</p>
            <Button size="sm" asChild>
              <Link href="/documents">Upload your first document</Link>
            </Button>
          </div>
        ) : (
          <ul className="divide-y divide-border">
            {documents.map((doc) => {
              const status = STATUS_CONFIG[doc.status];
              return (
                <li key={doc.id} className="flex items-center justify-between py-3">
                  <div className="flex items-center gap-3">
                    <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-muted">
                      <FileText className="h-4 w-4 text-muted-foreground" />
                    </div>
                    <div>
                      <div className="text-sm font-medium">{doc.file_name}</div>
                      <div className="text-xs text-muted-foreground">{DOC_TYPE_LABELS[doc.document_type] ?? doc.document_type}</div>
                    </div>
                  </div>
                  <div className="flex items-center gap-1.5 text-xs text-muted-foreground">
                    <status.icon className={`h-3.5 w-3.5 ${status.className}`} />
                    {status.label}
                  </div>
                </li>
              );
            })}
          </ul>
        )}
      </CardContent>
    </Card>
  );
}
