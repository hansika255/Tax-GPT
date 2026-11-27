"use client";

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { toast } from "sonner";
import { documentService } from "@/services/document.service";
import type { DocumentType } from "@/types/document";

export function useDocuments() {
  return useQuery({
    queryKey: ["documents"],
    queryFn: documentService.list,
  });
}

export function useDocumentDetail(id: string | null) {
  return useQuery({
    queryKey: ["document", id],
    queryFn: () => documentService.getDetail(id as string),
    enabled: !!id,
  });
}

export function useUploadDocument() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: ({ file, documentType }: { file: File; documentType: DocumentType }) =>
      documentService.upload(file, documentType),
    onSuccess: (doc) => {
      queryClient.invalidateQueries({ queryKey: ["documents"] });
      queryClient.invalidateQueries({ queryKey: ["dashboard-summary"] });
      if (doc.status === "processed") {
        toast.success(`${doc.file_name} processed successfully.`);
      } else if (doc.status === "failed") {
        toast.error(`${doc.file_name} couldn't be automatically processed.`);
      }
    },
    onError: () => {
      toast.error("Upload failed. Please check the file and try again.");
    },
  });
}

export function useDeleteDocument() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (id: string) => documentService.delete(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["documents"] });
      queryClient.invalidateQueries({ queryKey: ["dashboard-summary"] });
      toast.success("Document deleted.");
    },
  });
}
