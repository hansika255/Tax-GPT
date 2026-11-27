import Link from "next/link";
import { Calculator, MessageSquareText, Upload, FileText, type LucideIcon } from "lucide-react";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import type { QuickAction } from "@/types/dashboard";

const ICON_MAP: Record<string, LucideIcon> = {
  calculator: Calculator,
  "message-square": MessageSquareText,
  upload: Upload,
  "file-text": FileText,
};

export function QuickActionsCard({ actions }: { actions: QuickAction[] }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Quick Actions</CardTitle>
      </CardHeader>
      <CardContent className="grid grid-cols-2 gap-3">
        {actions.map((action) => {
          const Icon = ICON_MAP[action.icon] ?? FileText;
          return (
            <Link
              key={action.href}
              href={action.href}
              className="flex flex-col items-center gap-2 rounded-xl border border-border p-4 text-center transition-all hover:-translate-y-0.5 hover:border-primary-500 hover:shadow-glow"
            >
              <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-brand-gradient text-white">
                <Icon className="h-5 w-5" />
              </div>
              <span className="text-xs font-medium">{action.label}</span>
            </Link>
          );
        })}
      </CardContent>
    </Card>
  );
}
