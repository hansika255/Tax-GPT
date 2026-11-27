"use client";

import { useCallback, useState } from "react";
import { useDropzone } from "react-dropzone";
import { UploadCloud, FileText, Loader2 } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { cn } from "@/lib/utils";
import { DOCUMENT_TYPE_OPTIONS } from "@/lib/document-constants";
import { useUploadDocument } from "@/hooks/use-documents";
import type { DocumentType } from "@/types/document";

export function DocumentUploadZone() {
  const [selectedType, setSelectedType] = useState<DocumentType>("form_16");
  const { mutate: upload, isPending } = useUploadDocument();

  const onDrop = useCallback(
    (acceptedFiles: File[]) => {
      const file = acceptedFiles[0];
      if (!file) return;
      upload({ file, documentType: selectedType });
    },
    [selectedType, upload]
  );

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    maxFiles: 1,
    maxSize: 10 * 1024 * 1024,
    accept: {
      "application/pdf": [".pdf"],
      "image/jpeg": [".jpg", ".jpeg"],
      "image/png": [".png"],
      "text/csv": [".csv"],
    },
    disabled: isPending,
  });

  return (
    <Card>
      <CardContent className="py-6">
        <div className="mb-4">
          <p className="mb-2 text-xs font-medium uppercase tracking-wide text-muted-foreground">Document type</p>
          <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">
            {DOCUMENT_TYPE_OPTIONS.map((opt) => (
              <button
                key={opt.value}
                type="button"
                onClick={() => setSelectedType(opt.value)}
                className={cn(
                  "rounded-xl border px-3 py-2 text-left text-xs transition-colors",
                  selectedType === opt.value
                    ? "border-primary-500 bg-primary-50 text-primary-700 dark:bg-primary-900/20 dark:text-primary-300"
                    : "border-border hover:bg-muted"
                )}
              >
                <div className="font-medium">{opt.label}</div>
              </button>
            ))}
          </div>
        </div>

        <div
          {...getRootProps()}
          className={cn(
            "flex cursor-pointer flex-col items-center justify-center gap-3 rounded-2xl border-2 border-dashed p-10 text-center transition-colors",
            isDragActive ? "border-primary-500 bg-primary-50/50 dark:bg-primary-900/10" : "border-border hover:border-primary-400"
          )}
        >
          <input {...getInputProps()} />
          {isPending ? (
            <>
              <Loader2 className="h-8 w-8 animate-spin text-primary-500" />
              <p className="text-sm text-muted-foreground">Uploading and extracting data…</p>
            </>
          ) : (
            <>
              <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-brand-gradient text-white">
                {isDragActive ? <FileText className="h-6 w-6" /> : <UploadCloud className="h-6 w-6" />}
              </div>
              <div>
                <p className="text-sm font-medium">{isDragActive ? "Drop your file here" : "Drag & drop or click to upload"}</p>
                <p className="mt-1 text-xs text-muted-foreground">PDF, JPG, PNG, or CSV — up to 10 MB</p>
              </div>
            </>
          )}
        </div>
      </CardContent>
    </Card>
  );
}
