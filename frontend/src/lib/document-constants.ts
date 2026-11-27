import type { DocumentType } from "@/types/document";

export const DOCUMENT_TYPE_LABELS: Record<DocumentType, string> = {
  form_16: "Form 16",
  salary_slip: "Salary Slip",
  ais: "AIS",
  tis: "TIS",
  bank_statement: "Bank Statement",
  investment_proof: "Investment Proof",
  capital_gains_report: "Capital Gains Report",
  other: "Other Document",
};

export const DOCUMENT_TYPE_OPTIONS: { value: DocumentType; label: string; description: string }[] = [
  { value: "form_16", label: "Form 16", description: "Annual TDS certificate from your employer" },
  { value: "salary_slip", label: "Salary Slip", description: "Monthly payslip" },
  { value: "ais", label: "AIS", description: "Annual Information Statement" },
  { value: "tis", label: "TIS", description: "Taxpayer Information Summary" },
  { value: "bank_statement", label: "Bank Statement", description: "PDF or CSV export" },
  { value: "investment_proof", label: "Investment Proof", description: "ELSS, PPF, insurance, NPS receipts" },
  { value: "capital_gains_report", label: "Capital Gains Report", description: "Broker or AMC-issued statement" },
  { value: "other", label: "Other", description: "Any other tax-related document" },
];

export function fieldLabel(key: string): string {
  return key.replace(/_/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());
}
