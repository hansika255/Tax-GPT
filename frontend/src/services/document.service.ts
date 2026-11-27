import { api } from "@/lib/api-client";
import type { DocumentDetail, DocumentListItem, DocumentType } from "@/types/document";

export const documentService = {
  async list() {
    const { data } = await api.get<DocumentListItem[]>("/documents");
    return data;
  },

  async getDetail(id: string) {
    const { data } = await api.get<DocumentDetail>(`/documents/${id}`);
    return data;
  },

  async upload(file: File, documentType: DocumentType) {
    const formData = new FormData();
    formData.append("file", file);
    formData.append("document_type", documentType);

    const { data } = await api.post<DocumentDetail>("/documents/upload", formData, {
      headers: { "Content-Type": "multipart/form-data" },
    });
    return data;
  },

  async delete(id: string) {
    const { data } = await api.delete<{ message: string }>(`/documents/${id}`);
    return data;
  },
};
