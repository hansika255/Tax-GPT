"use client";

import { motion } from "framer-motion";
import { Star } from "lucide-react";

const TESTIMONIALS = [
  {
    name: "Ananya Rao",
    role: "Software Engineer, Bengaluru",
    quote:
      "I switched regimes based on TaxGPT's comparison and saved over ₹18,000. The chat assistant explained exactly why in a way my CA never bothered to.",
  },
  {
    name: "Vikram Mehta",
    role: "Freelance Designer, Mumbai",
    quote:
      "Uploading my bank statements and Form 16 and getting an instant deduction checklist saved me an entire weekend of spreadsheet work.",
  },
  {
    name: "Sneha Iyer",
    role: "Product Manager, Pune",
    quote:
      "The compliance tracker caught an advance tax deadline I would've completely missed. It genuinely feels like having a tax expert on call.",
  },
];

export function Testimonials() {
  return (
    <section className="py-24">
      <div className="container">
        <div className="mx-auto max-w-2xl text-center">
          <h2 className="text-3xl font-semibold tracking-tight md:text-4xl">
            Trusted by <span className="text-gradient">thousands of taxpayers</span>
          </h2>
        </div>

        <div className="mt-16 grid gap-6 md:grid-cols-3">
          {TESTIMONIALS.map((t, i) => (
            <motion.div
              key={t.name}
              initial={{ opacity: 0, y: 16 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: "-60px" }}
              transition={{ duration: 0.5, delay: i * 0.1 }}
              className="rounded-2xl border border-border bg-card p-6 shadow-soft"
            >
              <div className="flex gap-0.5 text-amber-400">
                {Array.from({ length: 5 }).map((_, idx) => (
                  <Star key={idx} className="h-4 w-4 fill-current" />
                ))}
              </div>
              <p className="mt-4 text-sm text-foreground/90">&ldquo;{t.quote}&rdquo;</p>
              <div className="mt-5 flex items-center gap-3">
                <div className="flex h-9 w-9 items-center justify-center rounded-full bg-brand-gradient text-xs font-semibold text-white">
                  {t.name.split(" ").map((n) => n[0]).join("")}
                </div>
                <div>
                  <div className="text-sm font-medium">{t.name}</div>
                  <div className="text-xs text-muted-foreground">{t.role}</div>
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
