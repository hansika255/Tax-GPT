export interface SourceReference {
  title: string;
  snippet: string;
  url?: string | null;
}

export interface ChatMessage {
  role: "user" | "assistant" | "system";
  content: string;
  sources: SourceReference[];
  created_at: string;
}

export interface ChatSessionSummary {
  id: string;
  title: string;
  updated_at: string;
  last_message_preview: string | null;
}

export interface ChatSessionDetail {
  id: string;
  title: string;
  messages: ChatMessage[];
  created_at: string;
  updated_at: string;
}

export type StreamEvent =
  | { type: "session"; session_id: string }
  | { type: "sources"; sources: SourceReference[] }
  | { type: "delta"; content: string }
  | { type: "done" };
