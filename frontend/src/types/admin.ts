export interface AdminUser {
  id: string;
  full_name: string;
  email: string;
  role: "user" | "admin";
  auth_provider: string;
  is_verified: boolean;
  created_at: string;
  last_login_at: string | null;
}

export interface AdminDocument {
  id: string;
  user_id: string;
  file_name: string;
  document_type: string;
  status: string;
  uploaded_at: string;
}

export interface AILogSession {
  id: string;
  user_id: string;
  title: string;
  message_count: number;
  updated_at: string;
}

export interface AnalyticsData {
  total_users: number;
  new_users_last_7_days: number;
  total_documents: number;
  total_chat_sessions: number;
  total_chat_messages: number;
  total_reports_generated: number;
  total_feedback_submitted: number;
}

export interface AdminFeedback {
  id: string;
  user_email: string;
  category: string;
  message: string;
  rating: number | null;
  status: "new" | "reviewed" | "resolved";
  created_at: string;
}

export interface AdminLogEntry {
  id: string;
  admin_email: string;
  action: string;
  target_type: string;
  target_id: string;
  details: Record<string, unknown>;
  created_at: string;
}

export interface SlabBand {
  up_to: number | null;
  rate: number;
}

export interface TaxRuleSummary {
  financial_year: string;
  old_regime_slabs: SlabBand[];
  new_regime_slabs: SlabBand[];
  deduction_caps: Record<string, number>;
  capital_gains: Record<string, number>;
}
