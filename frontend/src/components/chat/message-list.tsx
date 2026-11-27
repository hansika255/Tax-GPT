"use client";

import { useEffect, useRef } from "react";
import { MessageBubble } from "@/components/chat/message-bubble";
import type { ChatMessage } from "@/types/chat";

export function MessageList({ messages }: { messages: ChatMessage[] }) {
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  return (
    <div className="flex-1 space-y-5 overflow-y-auto px-4 py-6 md:px-8">
      {messages.map((message, i) => (
        <MessageBubble key={i} message={message} />
      ))}
      <div ref={bottomRef} />
    </div>
  );
}
