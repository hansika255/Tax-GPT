"use client";

import { motion } from "framer-motion";
import {
  Calculator,
  MessageSquareText,
  FileScan,
  PiggyBank,
  BookOpenCheck,
  ShieldCheck,
} from "lucide-react";

const FEATURES = [
  {
    icon: Calculator,
    title: "Smart tax calculator",
    description: "Automatic old vs. new regime comparison with slab-by-slab breakdowns, cess, rebate, and surcharge.",
  },
  {
    icon: MessageSquareText,
    title: "AI chat assistant",
    description: "Ask anything — \"Can I claim HRA?\" or \"Explain Section 80C\" — and get sourced, accurate answers instantly.",
  },
  {
    icon: FileScan,
    title: "Document intelligence",
    description: "Upload Form 16, AIS, TIS, or bank statements. TaxGPT extracts salary, TDS, and investment data automatically.",
  },
  {
    icon: PiggyBank,
    title: "Tax-saving planner",
    description: "Personalized deduction suggestions across 80C, 80D, NPS, and home loans — with a monthly investment plan.",
  },
  {
    icon: BookOpenCheck,
    title: "Knowledge base",
    description: "Search the Income Tax Act, circulars, and budget updates with AI-powered retrieval and cited sources.",
  },
  {
    icon: ShieldCheck,
    title: "Compliance tracker",
    description: "Never miss an ITR deadline, advance tax installment, or TDS filing with proactive reminders.",
  },
];

export function Features() {
  return (
    <section id="features" className="py-24">
      <div className="container">
        <div className="mx-auto max-w-2xl text-center">
          <h2 className="text-3xl font-semibold tracking-tight md:text-4xl">
            Everything you need, <span className="text-gradient">nothing you don&apos;t</span>
          </h2>
          <p className="mt-4 text-muted-foreground">
            TaxGPT combines a tax expert, a calculator, and a document analyst into one AI assistant.
          </p>
        </div>

        <div className="mt-16 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {FEATURES.map((feature, i) => (
            <motion.div
              key={feature.title}
              initial={{ opacity: 0, y: 16 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: "-60px" }}
              transition={{ duration: 0.5, delay: (i % 3) * 0.08 }}
              className="group rounded-2xl border border-border bg-card p-6 shadow-soft transition-all hover:shadow-glow hover:-translate-y-1"
            >
              <div className="mb-4 flex h-11 w-11 items-center justify-center rounded-xl bg-brand-gradient text-white">
                <feature.icon className="h-5 w-5" />
              </div>
              <h3 className="text-lg font-semibold">{feature.title}</h3>
              <p className="mt-2 text-sm text-muted-foreground">{feature.description}</p>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
