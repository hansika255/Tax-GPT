export interface TaxStatus {
  financial_year: string;
  gross_income: number;
  total_deductions: number;
  tax_payable_old_regime: number;
  tax_payable_new_regime: number;
  recommended_regime: "old" | "new" | null;
  savings_by_recommended: number;
  refund_estimate: number;
  profile_completion_percent: number;
}

export interface RecommendationItem {
  id: string;
  title: string;
  description: string;
  potential_savings: number;
  priority: "high" | "medium" | "low";
  section: string | null;
}

export interface DocumentItem {
  id: string;
  file_name: string;
  document_type: string;
  status: "uploaded" | "processing" | "processed" | "failed";
  uploaded_at: string;
}

export interface DeadlineItem {
  id: string;
  title: string;
  due_date: string;
  category: "itr" | "advance_tax" | "tds" | "gst";
  days_remaining: number;
}

export interface NotificationItem {
  id: string;
  type: "deadline" | "recommendation" | "document" | "system";
  title: string;
  message: string;
  is_read: boolean;
  action_url: string | null;
  created_at: string;
}

export interface ProgressTracker {
  profile_setup: boolean;
  documents_uploaded: boolean;
  tax_calculated: boolean;
  deductions_reviewed: boolean;
  report_generated: boolean;
  completion_percent: number;
}

export interface QuickAction {
  label: string;
  href: string;
  icon: string;
}

export interface DashboardSummary {
  tax_status: TaxStatus | null;
  recommendations: RecommendationItem[];
  documents: DocumentItem[];
  deadlines: DeadlineItem[];
  notifications: NotificationItem[];
  unread_notification_count: number;
  progress: ProgressTracker;
  quick_actions: QuickAction[];
}
