"use client";

import { motion } from "framer-motion";
import { AlertTriangle } from "lucide-react";
import { useAuthStore } from "@/store/auth-store";
import { useDashboard } from "@/hooks/use-dashboard";
import { DashboardSkeleton } from "@/components/dashboard/dashboard-skeleton";
import { TaxStatusCard } from "@/components/dashboard/tax-status-card";
import { RecommendationsCard } from "@/components/dashboard/recommendations-card";
import { SavedDocumentsCard } from "@/components/dashboard/saved-documents-card";
import { ProgressTrackerCard } from "@/components/dashboard/progress-tracker-card";
import { DeadlinesCard } from "@/components/dashboard/deadlines-card";
import { QuickActionsCard } from "@/components/dashboard/quick-actions-card";

export default function DashboardPage() {
  const { user } = useAuthStore();
  const { data, isLoading, isError } = useDashboard();

  return (
    <div className="mx-auto max-w-6xl">
      <motion.div initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.4 }}>
        <h1 className="text-2xl font-semibold tracking-tight">
          Welcome back{user?.full_name ? `, ${user.full_name.split(" ")[0]}` : ""}
        </h1>
        <p className="mt-1 text-sm text-muted-foreground">Here&apos;s where things stand with your taxes today.</p>
      </motion.div>

      <div className="mt-8">
        {isLoading && <DashboardSkeleton />}

        {isError && (
          <div className="flex flex-col items-center gap-3 rounded-2xl border border-dashed border-border py-16 text-center">
            <AlertTriangle className="h-8 w-8 text-amber-500" />
            <p className="text-sm text-muted-foreground">Couldn&apos;t load your dashboard. Please refresh the page.</p>
          </div>
        )}

        {data && (
          <div className="grid gap-6 lg:grid-cols-3">
            <div className="space-y-6 lg:col-span-2">
              <TaxStatusCard taxStatus={data.tax_status} />
              <RecommendationsCard recommendations={data.recommendations} />
              <SavedDocumentsCard documents={data.documents} />
            </div>
            <div className="space-y-6">
              <QuickActionsCard actions={data.quick_actions} />
              <ProgressTrackerCard progress={data.progress} />
              <DeadlinesCard deadlines={data.deadlines} />
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
