import Cookies from "js-cookie";
import { api } from "@/lib/api-client";
import type { ChatSessionDetail, ChatSessionSummary, StreamEvent } from "@/types/chat";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000/api/v1";

export const chatService = {
  async listSessions() {
    const { data } = await api.get<ChatSessionSummary[]>("/chat/sessions");
    return data;
  },

  async getSession(sessionId: string) {
    const { data } = await api.get<ChatSessionDetail>(`/chat/sessions/${sessionId}`);
    return data;
  },

  async deleteSession(sessionId: string) {
    const { data } = await api.delete<{ message: string }>(`/chat/sessions/${sessionId}`);
    return data;
  },

  /**
   * Streams a chat reply via Server-Sent Events. Uses fetch directly (not axios) since
   * axios doesn't expose a readable stream for the browser fetch API cleanly.
   */
  async streamMessage(
    message: string,
    sessionId: string | null,
    onEvent: (event: StreamEvent) => void,
    signal?: AbortSignal
  ): Promise<void> {
    const token = Cookies.get("access_token");

    const response = await fetch(`${API_BASE_URL}/chat/messages`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
      },
      body: JSON.stringify({ message, session_id: sessionId }),
      signal,
    });

    if (!response.ok || !response.body) {
      throw new Error(`Chat request failed with status ${response.status}`);
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let buffer = "";

    while (true) {
      const { done, value } = await reader.read();
      if (done) break;

      buffer += decoder.decode(value, { stream: true });
      const events = buffer.split("\n\n");
      buffer = events.pop() ?? "";

      for (const rawEvent of events) {
        const line = rawEvent.trim();
        if (!line.startsWith("data:")) continue;
        const jsonStr = line.slice("data:".length).trim();
        if (!jsonStr) continue;
        try {
          const parsed = JSON.parse(jsonStr) as StreamEvent;
          onEvent(parsed);
        } catch {
          // Ignore malformed partial chunks; the buffer will complete them next read.
        }
      }
    }
  },
};
