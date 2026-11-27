export type DocumentType =
  | "form_16"
  | "salary_slip"
  | "ais"
  | "tis"
  | "bank_statement"
  | "investment_proof"
  | "capital_gains_report"
  | "other";

export type DocumentStatus = "uploaded" | "processing" | "processed" | "failed";

export interface DocumentListItem {
  id: string;
  file_name: string;
  document_type: DocumentType;
  status: DocumentStatus;
  uploaded_at: string;
}

export interface DocumentDetail {
  id: string;
  file_name: string;
  document_type: DocumentType;
  status: DocumentStatus;
  file_url: string | null;
  file_size_kb: number | null;
  extracted_fields: Record<string, string | number | boolean | null>;
  warnings: string[];
  extracted_summary: string | null;
  uploaded_at: string;
}
