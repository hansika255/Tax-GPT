import Link from "next/link";
import { Sparkles, ArrowRight } from "lucide-react";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { cn } from "@/lib/utils";
import type { RecommendationItem } from "@/types/dashboard";

const PRIORITY_STYLES: Record<RecommendationItem["priority"], string> = {
  high: "bg-red-50 text-red-600 dark:bg-red-950/30 dark:text-red-400",
  medium: "bg-amber-50 text-amber-600 dark:bg-amber-950/30 dark:text-amber-400",
  low: "bg-emerald-50 text-emerald-600 dark:bg-emerald-950/30 dark:text-emerald-400",
};

function formatINR(value: number) {
  return new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 }).format(value);
}

export function RecommendationsCard({ recommendations }: { recommendations: RecommendationItem[] }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <Sparkles className="h-4 w-4 text-primary-500" />
          AI Recommendations
        </CardTitle>
        <Link href="/planner" className="text-xs font-medium text-primary-600 hover:underline">
          View planner
        </Link>
      </CardHeader>
      <CardContent>
        {recommendations.length === 0 ? (
          <p className="py-6 text-center text-sm text-muted-foreground">
            No new recommendations right now — you&apos;re optimizing well.
          </p>
        ) : (
          <ul className="space-y-3">
            {recommendations.map((rec) => (
              <li key={rec.id} className="flex items-start justify-between gap-3 rounded-xl border border-border p-3">
                <div>
                  <div className="flex items-center gap-2">
                    <span className="text-sm font-medium">{rec.title}</span>
                    {rec.section && (
                      <span className="rounded-full bg-muted px-2 py-0.5 text-[10px] font-medium text-muted-foreground">
                        Sec. {rec.section}
                      </span>
                    )}
                  </div>
                  <p className="mt-1 text-xs text-muted-foreground">{rec.description}</p>
                </div>
                <div className="flex shrink-0 flex-col items-end gap-1">
                  <span className="text-sm font-semibold text-primary-600">{formatINR(rec.potential_savings)}</span>
                  <span className={cn("rounded-full px-2 py-0.5 text-[10px] font-medium capitalize", PRIORITY_STYLES[rec.priority])}>
                    {rec.priority}
                  </span>
                </div>
              </li>
            ))}
          </ul>
        )}
        <Link href="/planner" className="mt-4 flex items-center gap-1 text-xs font-medium text-primary-600 hover:underline">
          Explore all tax-saving opportunities <ArrowRight className="h-3 w-3" />
        </Link>
      </CardContent>
    </Card>
  );
}
