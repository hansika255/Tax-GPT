"use client";

import { useQuery, useQueryClient } from "@tanstack/react-query";
import { dashboardService } from "@/services/dashboard.service";

export function useDashboard() {
  const query = useQuery({
    queryKey: ["dashboard-summary"],
    queryFn: dashboardService.getSummary,
  });

  return query;
}

export function useMarkNotificationRead() {
  const queryClient = useQueryClient();

  return async (notificationId: string) => {
    await dashboardService.markNotificationRead(notificationId);
    queryClient.invalidateQueries({ queryKey: ["dashboard-summary"] });
  };
}
