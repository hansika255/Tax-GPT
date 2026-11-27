"use client";

import { Users, FileText, MessageSquareText, MessageCircle, FileBarChart, UserPlus } from "lucide-react";
import { StatCard } from "@/components/admin/stat-card";
import { Skeleton } from "@/components/ui/skeleton";
import { useAdminAnalytics } from "@/hooks/use-admin";

export default function AdminOverviewPage() {
  const { data, isLoading } = useAdminAnalytics();

  return (
    <div className="mx-auto max-w-6xl">
      <div className="mb-8">
        <h1 className="text-2xl font-semibold tracking-tight">Admin Overview</h1>
        <p className="mt-1 text-sm text-muted-foreground">Platform-wide usage and activity at a glance.</p>
      </div>

      {isLoading ? (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {Array.from({ length: 7 }).map((_, i) => (
            <Skeleton key={i} className="h-28 w-full rounded-2xl" />
          ))}
        </div>
      ) : data ? (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          <StatCard label="Total Users" value={data.total_users} icon={Users} />
          <StatCard label="New Users (7d)" value={data.new_users_last_7_days} icon={UserPlus} />
          <StatCard label="Documents Uploaded" value={data.total_documents} icon={FileText} />
          <StatCard label="Chat Sessions" value={data.total_chat_sessions} icon={MessageSquareText} />
          <StatCard label="Chat Messages" value={data.total_chat_messages} icon={MessageSquareText} />
          <StatCard label="Tax Reports Generated" value={data.total_reports_generated} icon={FileBarChart} />
          <StatCard label="Feedback Submitted" value={data.total_feedback_submitted} icon={MessageCircle} />
        </div>
      ) : null}
    </div>
  );
}
