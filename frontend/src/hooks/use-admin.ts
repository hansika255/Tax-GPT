"use client";

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { toast } from "sonner";
import { adminService } from "@/services/admin.service";

export function useAdminAnalytics() {
  return useQuery({ queryKey: ["admin-analytics"], queryFn: adminService.getAnalytics });
}

export function useAdminUsers() {
  return useQuery({ queryKey: ["admin-users"], queryFn: adminService.listUsers });
}

export function useUpdateUserRole() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ userId, role }: { userId: string; role: "user" | "admin" }) => adminService.updateUserRole(userId, role),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-users"] });
      toast.success("User role updated.");
    },
    onError: () => toast.error("Couldn't update role."),
  });
}

export function useDeleteUser() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (userId: string) => adminService.deleteUser(userId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-users"] });
      toast.success("User deleted.");
    },
    onError: (error: unknown) => {
      const message = (error as { response?: { data?: { detail?: string } } })?.response?.data?.detail;
      toast.error(message ?? "Couldn't delete user.");
    },
  });
}

export function useAdminDocuments() {
  return useQuery({ queryKey: ["admin-documents"], queryFn: adminService.listDocuments });
}

export function useDeleteAdminDocument() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (documentId: string) => adminService.deleteDocument(documentId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-documents"] });
      toast.success("Document deleted.");
    },
  });
}

export function useAdminAILogs() {
  return useQuery({ queryKey: ["admin-ai-logs"], queryFn: adminService.listAILogs });
}

export function useAdminFeedback() {
  return useQuery({ queryKey: ["admin-feedback"], queryFn: adminService.listFeedback });
}

export function useUpdateFeedbackStatus() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, status }: { id: string; status: "new" | "reviewed" | "resolved" }) => adminService.updateFeedbackStatus(id, status),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-feedback"] });
    },
  });
}

export function useAdminTaxRules() {
  return useQuery({ queryKey: ["admin-tax-rules"], queryFn: adminService.getTaxRules });
}

export function useAdminLogs() {
  return useQuery({ queryKey: ["admin-logs"], queryFn: adminService.listAdminLogs });
}
