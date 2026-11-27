import Link from "next/link";
import { CheckCircle2, Circle } from "lucide-react";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { cn } from "@/lib/utils";
import type { ProgressTracker as ProgressTrackerType } from "@/types/dashboard";

const STEPS: { key: keyof Omit<ProgressTrackerType, "completion_percent">; label: string; href: string }[] = [
  { key: "profile_setup", label: "Complete your profile", href: "/profile" },
  { key: "documents_uploaded", label: "Upload your documents", href: "/documents" },
  { key: "tax_calculated", label: "Run your tax calculation", href: "/calculator" },
  { key: "deductions_reviewed", label: "Review AI recommendations", href: "/planner" },
  { key: "report_generated", label: "Generate your tax report", href: "/reports" },
];

export function ProgressTrackerCard({ progress }: { progress: ProgressTrackerType }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Your Progress</CardTitle>
        <span className="text-sm font-semibold text-primary-600">{progress.completion_percent}%</span>
      </CardHeader>
      <CardContent>
        <div className="mb-5 h-2 w-full overflow-hidden rounded-full bg-muted">
          <div
            className="h-full rounded-full bg-brand-gradient transition-all duration-500"
            style={{ width: `${progress.completion_percent}%` }}
          />
        </div>

        <ul className="space-y-3">
          {STEPS.map((step) => {
            const done = progress[step.key];
            return (
              <li key={step.key}>
                <Link href={step.href} className="flex items-center gap-3 text-sm">
                  {done ? (
                    <CheckCircle2 className="h-4 w-4 shrink-0 text-emerald-500" />
                  ) : (
                    <Circle className="h-4 w-4 shrink-0 text-muted-foreground" />
                  )}
                  <span className={cn(done ? "text-muted-foreground line-through" : "text-foreground")}>{step.label}</span>
                </Link>
              </li>
            );
          })}
        </ul>
      </CardContent>
    </Card>
  );
}
