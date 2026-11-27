"use client";

import { AlertTriangle, ExternalLink, Loader2, Sparkles } from "lucide-react";
import { Dialog, DialogContent, DialogHeader, DialogTitle } from "@/components/ui/dialog";
import { Button } from "@/components/ui/button";
import { DOCUMENT_TYPE_LABELS, fieldLabel } from "@/lib/document-constants";
import { useDocumentDetail } from "@/hooks/use-documents";

function formatFieldValue(value: string | number | boolean | null): string {
  if (value === null || value === undefined) return "Not found";
  if (typeof value === "boolean") return value ? "Yes" : "No";
  if (typeof value === "number") {
    return Number.isInteger(value) && value > 999
      ? new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 }).format(value)
      : String(value);
  }
  return value;
}

export function DocumentDetailDialog({ documentId, onClose }: { documentId: string | null; onClose: () => void }) {
  const { data: doc, isLoading } = useDocumentDetail(documentId);

  return (
    <Dialog open={!!documentId} onOpenChange={(open) => !open && onClose()}>
      <DialogContent>
        {isLoading && (
          <div className="flex justify-center py-12">
            <Loader2 className="h-6 w-6 animate-spin text-muted-foreground" />
          </div>
        )}

        {doc && (
          <>
            <DialogHeader>
              <DialogTitle>{doc.file_name}</DialogTitle>
              <p className="mt-1 text-xs text-muted-foreground">
                {DOCUMENT_TYPE_LABELS[doc.document_type]} · {doc.file_size_kb ? `${doc.file_size_kb} KB` : ""}
              </p>
            </DialogHeader>

            {doc.extracted_summary && (
              <div className="mb-4 flex items-start gap-2 rounded-xl bg-brand-gradient p-3 text-sm text-white">
                <Sparkles className="mt-0.5 h-4 w-4 shrink-0" />
                <p>{doc.extracted_summary}</p>
              </div>
            )}

            {doc.warnings.length > 0 && (
              <div className="mb-4 space-y-1.5 rounded-xl border border-amber-200 bg-amber-50 p-3 text-xs text-amber-700 dark:border-amber-900 dark:bg-amber-950/30 dark:text-amber-400">
                {doc.warnings.map((w, i) => (
                  <div key={i} className="flex items-start gap-1.5">
                    <AlertTriangle className="mt-0.5 h-3 w-3 shrink-0" />
                    <span>{w}</span>
                  </div>
                ))}
              </div>
            )}

            <div>
              <h4 className="mb-2 text-xs font-medium uppercase tracking-wide text-muted-foreground">Extracted data</h4>
              {Object.keys(doc.extracted_fields).length === 0 ? (
                <p className="text-sm text-muted-foreground">No fields were extracted from this document.</p>
              ) : (
                <ul className="divide-y divide-border">
                  {Object.entries(doc.extracted_fields).map(([key, value]) => (
                    <li key={key} className="flex justify-between py-2 text-sm">
                      <span className="text-muted-foreground">{fieldLabel(key)}</span>
                      <span className="font-medium">{formatFieldValue(value)}</span>
                    </li>
                  ))}
                </ul>
              )}
            </div>

            {doc.file_url && !doc.file_url.startsWith("local://") && (
              <Button variant="outline" size="sm" className="mt-4 w-full" asChild>
                <a href={doc.file_url} target="_blank" rel="noopener noreferrer">
                  View original file <ExternalLink className="h-3.5 w-3.5" />
                </a>
              </Button>
            )}
          </>
        )}
      </DialogContent>
    </Dialog>
  );
}
