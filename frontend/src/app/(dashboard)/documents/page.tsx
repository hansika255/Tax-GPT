"use client";

import { useState } from "react";
import { DocumentUploadZone } from "@/components/documents/document-upload-zone";
import { DocumentGrid } from "@/components/documents/document-grid";
import { DocumentDetailDialog } from "@/components/documents/document-detail-dialog";
import { useDocuments } from "@/hooks/use-documents";
import { Skeleton } from "@/components/ui/skeleton";

export default function DocumentsPage() {
  const { data: documents, isLoading } = useDocuments();
  const [selectedId, setSelectedId] = useState<string | null>(null);

  return (
    <div className="mx-auto max-w-6xl">
      <div className="mb-8">
        <h1 className="text-2xl font-semibold tracking-tight">Document Upload</h1>
        <p className="mt-1 text-sm text-muted-foreground">
          Upload Form 16, salary slips, AIS/TIS, bank statements, and more — TaxGPT extracts the key figures automatically.
        </p>
      </div>

      <div className="mb-8">
        <DocumentUploadZone />
      </div>

      {isLoading ? (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {Array.from({ length: 3 }).map((_, i) => (
            <Skeleton key={i} className="h-32 w-full rounded-2xl" />
          ))}
        </div>
      ) : (
        <DocumentGrid documents={documents ?? []} onSelect={setSelectedId} />
      )}

      <DocumentDetailDialog documentId={selectedId} onClose={() => setSelectedId(null)} />
    </div>
  );
}
