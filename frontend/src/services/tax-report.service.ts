import { api } from "@/lib/api-client";
import type { TaxCalculatorInput } from "@/types/tax-calculator";
import type { TaxReportDetail, TaxReportSummary } from "@/types/tax-report";

function triggerDownload(blob: Blob, filename: string) {
  const url = window.URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  window.URL.revokeObjectURL(url);
}

export const taxReportService = {
  async generate(calculationInput: TaxCalculatorInput) {
    const { data } = await api.post<TaxReportDetail>("/reports/generate", { calculation_input: calculationInput });
    return data;
  },

  async list() {
    const { data } = await api.get<TaxReportSummary[]>("/reports");
    return data;
  },

  async getDetail(id: string) {
    const { data } = await api.get<TaxReportDetail>(`/reports/${id}`);
    return data;
  },

  async downloadPdf(id: string, financialYear: string) {
    const { data } = await api.get(`/reports/${id}/pdf`, { responseType: "blob" });
    triggerDownload(data, `TaxGPT-Report-FY${financialYear}.pdf`);
  },

  async downloadExcel(id: string, financialYear: string) {
    const { data } = await api.get(`/reports/${id}/excel`, { responseType: "blob" });
    triggerDownload(data, `TaxGPT-Report-FY${financialYear}.xlsx`);
  },
};
