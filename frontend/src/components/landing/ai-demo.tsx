"use client";

import { useEffect, useState } from "react";
import { motion } from "framer-motion";
import { Bot, User, Sparkles } from "lucide-react";

const DEMO_MESSAGES = [
  { role: "user" as const, text: "Which tax regime is better for me? I earn ₹12L with ₹1.5L in 80C investments." },
  {
    role: "ai" as const,
    text: "With ₹1.5L under 80C plus standard deduction, the Old Regime saves you about ₹15,600 more this year. Want a full slab-by-slab comparison?",
  },
];

export function AIDemo() {
  const [visibleCount, setVisibleCount] = useState(0);

  useEffect(() => {
    if (visibleCount >= DEMO_MESSAGES.length) return;
    const timer = setTimeout(() => setVisibleCount((c) => c + 1), 900 + visibleCount * 700);
    return () => clearTimeout(timer);
  }, [visibleCount]);

  return (
    <section id="ai-demo" className="py-24">
      <div className="container">
        <div className="mx-auto max-w-2xl text-center">
          <h2 className="text-3xl font-semibold tracking-tight md:text-4xl">
            See <span className="text-gradient">TaxGPT</span> think through your taxes
          </h2>
          <p className="mt-4 text-muted-foreground">
            Real conversations, real numbers — grounded in the Income Tax Act, not guesses.
          </p>
        </div>

        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-60px" }}
          transition={{ duration: 0.6 }}
          className="glass mx-auto mt-12 max-w-2xl rounded-2xl p-6 shadow-soft"
        >
          <div className="mb-4 flex items-center gap-2 border-b border-border pb-4">
            <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-brand-gradient">
              <Sparkles className="h-4 w-4 text-white" />
            </div>
            <span className="text-sm font-medium">TaxGPT Assistant</span>
            <span className="ml-auto flex h-2 w-2 rounded-full bg-emerald-500" />
          </div>

          <div className="space-y-4">
            {DEMO_MESSAGES.slice(0, visibleCount).map((msg, i) => (
              <motion.div
                key={i}
                initial={{ opacity: 0, y: 8 }}
                animate={{ opacity: 1, y: 0 }}
                className={`flex gap-3 ${msg.role === "user" ? "justify-end" : "justify-start"}`}
              >
                {msg.role === "ai" && (
                  <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-brand-gradient">
                    <Bot className="h-4 w-4 text-white" />
                  </div>
                )}
                <div
                  className={`max-w-sm rounded-2xl px-4 py-2.5 text-sm ${
                    msg.role === "user" ? "bg-brand-gradient text-white" : "bg-muted text-foreground"
                  }`}
                >
                  {msg.text}
                </div>
                {msg.role === "user" && (
                  <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-muted">
                    <User className="h-4 w-4" />
                  </div>
                )}
              </motion.div>
            ))}

            {visibleCount < DEMO_MESSAGES.length && visibleCount > 0 && (
              <div className="flex items-center gap-1 pl-11">
                <span className="h-1.5 w-1.5 animate-bounce rounded-full bg-muted-foreground [animation-delay:-0.3s]" />
                <span className="h-1.5 w-1.5 animate-bounce rounded-full bg-muted-foreground [animation-delay:-0.15s]" />
                <span className="h-1.5 w-1.5 animate-bounce rounded-full bg-muted-foreground" />
              </div>
            )}
          </div>
        </motion.div>
      </div>
    </section>
  );
}
