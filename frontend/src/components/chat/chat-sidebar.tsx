"use client";

import { useQueryClient } from "@tanstack/react-query";
import { Plus, MessageSquare, Trash2 } from "lucide-react";
import { toast } from "sonner";
import { Button } from "@/components/ui/button";
import { chatService } from "@/services/chat.service";
import { cn } from "@/lib/utils";
import type { ChatSessionSummary } from "@/types/chat";

export function ChatSidebar({
  sessions,
  activeSessionId,
  onSelect,
  onNewChat,
}: {
  sessions: ChatSessionSummary[];
  activeSessionId: string | null;
  onSelect: (id: string) => void;
  onNewChat: () => void;
}) {
  const queryClient = useQueryClient();

  async function handleDelete(e: React.MouseEvent, id: string) {
    e.stopPropagation();
    try {
      await chatService.deleteSession(id);
      queryClient.invalidateQueries({ queryKey: ["chat-sessions"] });
      if (id === activeSessionId) onNewChat();
    } catch {
      toast.error("Couldn't delete this conversation.");
    }
  }

  return (
    <div className="flex h-full w-72 flex-col border-r border-border">
      <div className="p-3">
        <Button onClick={onNewChat} className="w-full" size="sm">
          <Plus className="h-4 w-4" /> New conversation
        </Button>
      </div>

      <div className="flex-1 space-y-1 overflow-y-auto px-2 pb-3">
        {sessions.length === 0 && (
          <p className="px-2 py-6 text-center text-xs text-muted-foreground">Your conversations will appear here.</p>
        )}
        {sessions.map((session) => (
          <button
            key={session.id}
            onClick={() => onSelect(session.id)}
            className={cn(
              "group flex w-full items-center gap-2 rounded-xl px-3 py-2.5 text-left text-sm transition-colors",
              activeSessionId === session.id ? "bg-muted" : "hover:bg-muted/60"
            )}
          >
            <MessageSquare className="h-4 w-4 shrink-0 text-muted-foreground" />
            <span className="flex-1 truncate">{session.title}</span>
            <span
              role="button"
              onClick={(e) => handleDelete(e, session.id)}
              className="hidden shrink-0 rounded-md p-1 text-muted-foreground hover:bg-red-50 hover:text-red-500 group-hover:block dark:hover:bg-red-950/30"
            >
              <Trash2 className="h-3.5 w-3.5" />
            </span>
          </button>
        ))}
      </div>
    </div>
  );
}
