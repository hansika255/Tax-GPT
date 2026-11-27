"use client";

import { FileText, CheckCircle2, Loader2, XCircle, Clock, Trash2 } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { DOCUMENT_TYPE_LABELS } from "@/lib/document-constants";
import { useDeleteDocument } from "@/hooks/use-documents";
import { cn } from "@/lib/utils";
import type { DocumentListItem, DocumentStatus } from "@/types/document";

const STATUS_CONFIG: Record<DocumentStatus, { icon: typeof CheckCircle2; className: string; label: string }> = {
  processed: { icon: CheckCircle2, className: "text-emerald-500", label: "Processed" },
  processing: { icon: Loader2, className: "text-amber-500 animate-spin", label: "Processing" },
  uploaded: { icon: Clock, className: "text-muted-foreground", label: "Uploaded" },
  failed: { icon: XCircle, className: "text-red-500", label: "Failed" },
};

export function DocumentGrid({
  documents,
  onSelect,
}: {
  documents: DocumentListItem[];
  onSelect: (id: string) => void;
}) {
  const { mutate: deleteDoc } = useDeleteDocument();

  if (documents.length === 0) {
    return (
      <div className="flex flex-col items-center gap-2 rounded-2xl border border-dashed border-border py-16 text-center">
        <FileText className="h-8 w-8 text-muted-foreground" />
        <p className="text-sm text-muted-foreground">No documents uploaded yet.</p>
      </div>
    );
  }

  return (
    <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
      {documents.map((doc) => {
        const status = STATUS_CONFIG[doc.status];
        return (
          <Card
            key={doc.id}
            className="group cursor-pointer transition-all hover:-translate-y-0.5 hover:shadow-glow"
            onClick={() => onSelect(doc.id)}
          >
            <CardContent className="py-4">
              <div className="flex items-start justify-between">
                <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-muted">
                  <FileText className="h-5 w-5 text-muted-foreground" />
                </div>
                <button
                  onClick={(e) => {
                    e.stopPropagation();
                    deleteDoc(doc.id);
                  }}
                  className="hidden rounded-md p-1.5 text-muted-foreground hover:bg-red-50 hover:text-red-500 group-hover:block dark:hover:bg-red-950/30"
                >
                  <Trash2 className="h-3.5 w-3.5" />
                </button>
              </div>
              <div className="mt-3 truncate text-sm font-medium">{doc.file_name}</div>
              <div className="mt-0.5 text-xs text-muted-foreground">{DOCUMENT_TYPE_LABELS[doc.document_type]}</div>
              <div className={cn("mt-3 flex items-center gap-1.5 text-xs", status.className)}>
                <status.icon className="h-3.5 w-3.5" />
                {status.label}
              </div>
            </CardContent>
          </Card>
        );
      })}
    </div>
  );
}
