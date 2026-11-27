"use client";

import { useCallback, useRef, useState } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { toast } from "sonner";
import { chatService } from "@/services/chat.service";
import type { ChatMessage } from "@/types/chat";

export function useChatSessions() {
  return useQuery({
    queryKey: ["chat-sessions"],
    queryFn: chatService.listSessions,
  });
}

export function useChatConversation() {
  const queryClient = useQueryClient();
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [isStreaming, setIsStreaming] = useState(false);
  const abortRef = useRef<AbortController | null>(null);

  const loadSession = useCallback(async (id: string) => {
    const session = await chatService.getSession(id);
    setSessionId(session.id);
    setMessages(session.messages);
  }, []);

  const startNewChat = useCallback(() => {
    abortRef.current?.abort();
    setSessionId(null);
    setMessages([]);
    setIsStreaming(false);
  }, []);

  const sendMessage = useCallback(
    async (text: string) => {
      const trimmed = text.trim();
      if (!trimmed || isStreaming) return;

      const userMessage: ChatMessage = { role: "user", content: trimmed, sources: [], created_at: new Date().toISOString() };
      const assistantMessage: ChatMessage = { role: "assistant", content: "", sources: [], created_at: new Date().toISOString() };
      setMessages((prev) => [...prev, userMessage, assistantMessage]);
      setIsStreaming(true);

      const controller = new AbortController();
      abortRef.current = controller;

      try {
        await chatService.streamMessage(
          trimmed,
          sessionId,
          (event) => {
            if (event.type === "session") {
              setSessionId(event.session_id);
            } else if (event.type === "sources") {
              setMessages((prev) => {
                const next = [...prev];
                const last = next[next.length - 1];
                if (last?.role === "assistant") {
                  next[next.length - 1] = { ...last, sources: event.sources };
                }
                return next;
              });
            } else if (event.type === "delta") {
              setMessages((prev) => {
                const next = [...prev];
                const last = next[next.length - 1];
                if (last?.role === "assistant") {
                  next[next.length - 1] = { ...last, content: last.content + event.content };
                }
                return next;
              });
            } else if (event.type === "done") {
              queryClient.invalidateQueries({ queryKey: ["chat-sessions"] });
            }
          },
          controller.signal
        );
      } catch (error) {
        if ((error as Error).name !== "AbortError") {
          toast.error("The AI assistant didn't respond. Please try again.");
        }
      } finally {
        setIsStreaming(false);
      }
    },
    [sessionId, isStreaming, queryClient]
  );

  return { sessionId, messages, isStreaming, sendMessage, loadSession, startNewChat };
}
