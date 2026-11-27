import { api } from "@/lib/api-client";
import type { DashboardSummary } from "@/types/dashboard";

export const dashboardService = {
  async getSummary() {
    const { data } = await api.get<DashboardSummary>("/dashboard/summary");
    return data;
  },

  async markNotificationRead(notificationId: string) {
    const { data } = await api.post<{ message: string }>(`/dashboard/notifications/${notificationId}/read`);
    return data;
  },
};
