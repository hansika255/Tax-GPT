"use client";

import { useState } from "react";
import { Menu } from "lucide-react";
import { ChatSidebar } from "@/components/chat/chat-sidebar";
import { ChatEmptyState } from "@/components/chat/chat-empty-state";
import { MessageList } from "@/components/chat/message-list";
import { ChatInput } from "@/components/chat/chat-input";
import { useChatConversation, useChatSessions } from "@/hooks/use-chat";

export default function ChatPage() {
  const { data: sessions = [] } = useChatSessions();
  const { sessionId, messages, isStreaming, sendMessage, loadSession, startNewChat } = useChatConversation();
  const [mobileSidebarOpen, setMobileSidebarOpen] = useState(false);

  function handleSelect(id: string) {
    loadSession(id);
    setMobileSidebarOpen(false);
  }

  return (
    <div className="-m-4 flex h-[calc(100vh-4rem)] overflow-hidden rounded-2xl border border-border bg-card md:-m-8">
      <div className="hidden md:block">
        <ChatSidebar sessions={sessions} activeSessionId={sessionId} onSelect={handleSelect} onNewChat={startNewChat} />
      </div>

      {mobileSidebarOpen && (
        <div className="fixed inset-0 z-40 md:hidden">
          <div className="absolute inset-0 bg-black/40" onClick={() => setMobileSidebarOpen(false)} />
          <div className="absolute inset-y-0 left-0 bg-card">
            <ChatSidebar sessions={sessions} activeSessionId={sessionId} onSelect={handleSelect} onNewChat={startNewChat} />
          </div>
        </div>
      )}

      <div className="flex flex-1 flex-col">
        <div className="flex items-center gap-2 border-b border-border p-3 md:hidden">
          <button onClick={() => setMobileSidebarOpen(true)}>
            <Menu className="h-5 w-5" />
          </button>
          <span className="text-sm font-medium">Conversations</span>
        </div>

        {messages.length === 0 ? (
          <ChatEmptyState onPick={sendMessage} />
        ) : (
          <MessageList messages={messages} />
        )}

        <ChatInput onSend={sendMessage} disabled={isStreaming} />
      </div>
    </div>
  );
}
