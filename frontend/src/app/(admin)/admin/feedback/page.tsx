"use client";

import { Star, MessageCircle } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { useAdminFeedback, useUpdateFeedbackStatus } from "@/hooks/use-admin";
import { cn } from "@/lib/utils";
import type { AdminFeedback } from "@/types/admin";

const CATEGORY_LABELS: Record<string, string> = {
  bug: "Bug",
  feature_request: "Feature Request",
  ai_accuracy: "AI Accuracy",
  general: "General",
};

const STATUS_OPTIONS: AdminFeedback["status"][] = ["new", "reviewed", "resolved"];

const STATUS_STYLES: Record<string, string> = {
  new: "bg-amber-50 text-amber-700 dark:bg-amber-900/20 dark:text-amber-400",
  reviewed: "bg-primary-50 text-primary-700 dark:bg-primary-900/20 dark:text-primary-300",
  resolved: "bg-emerald-50 text-emerald-700 dark:bg-emerald-900/20 dark:text-emerald-400",
};

export default function AdminFeedbackPage() {
  const { data: feedback, isLoading } = useAdminFeedback();
  const { mutate: updateStatus } = useUpdateFeedbackStatus();

  return (
    <div className="mx-auto max-w-4xl">
      <div className="mb-8">
        <h1 className="text-2xl font-semibold tracking-tight">Feedback</h1>
        <p className="mt-1 text-sm text-muted-foreground">{feedback?.length ?? 0} submissions from users.</p>
      </div>

      {isLoading ? (
        <div className="space-y-3">
          {Array.from({ length: 4 }).map((_, i) => (
            <Skeleton key={i} className="h-24 w-full rounded-2xl" />
          ))}
        </div>
      ) : feedback && feedback.length > 0 ? (
        <div className="space-y-3">
          {feedback.map((item) => (
            <Card key={item.id}>
              <CardContent className="py-4">
                <div className="flex items-start justify-between gap-3">
                  <div>
                    <div className="flex items-center gap-2">
                      <span className="rounded-full bg-muted px-2 py-0.5 text-[11px] font-medium">
                        {CATEGORY_LABELS[item.category] ?? item.category}
                      </span>
                      {item.rating && (
                        <span className="flex items-center gap-0.5 text-amber-400">
                          {Array.from({ length: item.rating }).map((_, i) => (
                            <Star key={i} className="h-3 w-3 fill-current" />
                          ))}
                        </span>
                      )}
                    </div>
                    <p className="mt-2 text-sm text-foreground/90">{item.message}</p>
                    <p className="mt-2 text-xs text-muted-foreground">
                      {item.user_email} ·{" "}
                      {new Date(item.created_at).toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" })}
                    </p>
                  </div>
                  <select
                    value={item.status}
                    onChange={(e) => updateStatus({ id: item.id, status: e.target.value as AdminFeedback["status"] })}
                    className={cn("shrink-0 rounded-lg border-0 px-2 py-1 text-xs font-medium capitalize", STATUS_STYLES[item.status])}
                  >
                    {STATUS_OPTIONS.map((s) => (
                      <option key={s} value={s}>
                        {s}
                      </option>
                    ))}
                  </select>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      ) : (
        <div className="flex flex-col items-center gap-2 rounded-2xl border border-dashed border-border py-16 text-center">
          <MessageCircle className="h-8 w-8 text-muted-foreground" />
          <p className="text-sm text-muted-foreground">No feedback submitted yet.</p>
        </div>
      )}
    </div>
  );
}
