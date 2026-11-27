import { api } from "@/lib/api-client";
import type { AdminDocument, AdminFeedback, AdminLogEntry, AdminUser, AILogSession, AnalyticsData, TaxRuleSummary } from "@/types/admin";

export const adminService = {
  async getAnalytics() {
    const { data } = await api.get<AnalyticsData>("/admin/analytics");
    return data;
  },

  async listUsers() {
    const { data } = await api.get<AdminUser[]>("/admin/users");
    return data;
  },

  async updateUserRole(userId: string, role: "user" | "admin") {
    const { data } = await api.patch<AdminUser>(`/admin/users/${userId}/role`, { role });
    return data;
  },

  async deleteUser(userId: string) {
    const { data } = await api.delete<{ message: string }>(`/admin/users/${userId}`);
    return data;
  },

  async listDocuments() {
    const { data } = await api.get<AdminDocument[]>("/admin/documents");
    return data;
  },

  async deleteDocument(documentId: string) {
    const { data } = await api.delete<{ message: string }>(`/admin/documents/${documentId}`);
    return data;
  },

  async listAILogs() {
    const { data } = await api.get<AILogSession[]>("/admin/ai-logs");
    return data;
  },

  async listFeedback() {
    const { data } = await api.get<AdminFeedback[]>("/admin/feedback");
    return data;
  },

  async updateFeedbackStatus(feedbackId: string, status: "new" | "reviewed" | "resolved") {
    const { data } = await api.patch<{ message: string }>(`/admin/feedback/${feedbackId}/status`, { status });
    return data;
  },

  async getTaxRules() {
    const { data } = await api.get<TaxRuleSummary>("/admin/tax-rules");
    return data;
  },

  async listAdminLogs() {
    const { data } = await api.get<AdminLogEntry[]>("/admin/logs");
    return data;
  },
};
