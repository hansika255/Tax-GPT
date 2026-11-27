import { CalendarClock } from "lucide-react";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { cn } from "@/lib/utils";
import type { DeadlineItem } from "@/types/dashboard";

const CATEGORY_LABELS: Record<DeadlineItem["category"], string> = {
  itr: "ITR",
  advance_tax: "Advance Tax",
  tds: "TDS",
  gst: "GST",
};

function urgencyClass(days: number) {
  if (days <= 15) return "text-red-500 bg-red-50 dark:bg-red-950/30";
  if (days <= 45) return "text-amber-500 bg-amber-50 dark:bg-amber-950/30";
  return "text-emerald-500 bg-emerald-50 dark:bg-emerald-950/30";
}

export function DeadlinesCard({ deadlines }: { deadlines: DeadlineItem[] }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <CalendarClock className="h-4 w-4 text-primary-500" />
          Upcoming Deadlines
        </CardTitle>
      </CardHeader>
      <CardContent>
        {deadlines.length === 0 ? (
          <p className="py-6 text-center text-sm text-muted-foreground">No deadlines in the near future.</p>
        ) : (
          <ul className="space-y-3">
            {deadlines.map((d) => (
              <li key={d.id} className="flex items-center justify-between gap-3">
                <div>
                  <div className="text-sm font-medium">{d.title}</div>
                  <div className="text-xs text-muted-foreground">
                    {new Date(d.due_date).toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" })} ·{" "}
                    {CATEGORY_LABELS[d.category]}
                  </div>
                </div>
                <span className={cn("shrink-0 rounded-full px-2.5 py-1 text-xs font-medium", urgencyClass(d.days_remaining))}>
                  {d.days_remaining}d left
                </span>
              </li>
            ))}
          </ul>
        )}
      </CardContent>
    </Card>
  );
}
