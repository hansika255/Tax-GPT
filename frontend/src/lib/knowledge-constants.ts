import type { KnowledgeCategory } from "@/types/knowledge";

export const CATEGORY_LABELS: Record<KnowledgeCategory, string> = {
  act_section: "Act Section",
  circular: "Circular",
  notification: "Notification",
  budget_update: "Budget Update",
  faq: "FAQ",
};

export const CATEGORY_STYLES: Record<KnowledgeCategory, string> = {
  act_section: "bg-primary-50 text-primary-700 dark:bg-primary-900/20 dark:text-primary-300",
  circular: "bg-purple-50 text-purple-700 dark:bg-purple-900/20 dark:text-purple-300",
  notification: "bg-amber-50 text-amber-700 dark:bg-amber-900/20 dark:text-amber-300",
  budget_update: "bg-emerald-50 text-emerald-700 dark:bg-emerald-900/20 dark:text-emerald-300",
  faq: "bg-muted text-muted-foreground",
};
