"use client";

import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { ChevronDown } from "lucide-react";
import { cn } from "@/lib/utils";

const FAQS = [
  {
    question: "Is TaxGPT a substitute for a chartered accountant?",
    answer:
      "TaxGPT handles calculations, document extraction, and regime comparisons with high accuracy, but for complex situations (business income, foreign assets, litigation) we recommend pairing it with a CA. Our Business plan includes CA-reviewed filing support.",
  },
  {
    question: "Which tax regime does TaxGPT recommend?",
    answer:
      "TaxGPT automatically calculates your liability under both the old and new regimes using your actual income and deduction data, then shows you exactly which one saves more and by how much — no guesswork.",
  },
  {
    question: "Is my financial data secure?",
    answer:
      "Yes. All documents are encrypted in transit and at rest, uploads are validated before processing, and access is protected with JWT-based authentication and role-based authorization. We never sell your data.",
  },
  {
    question: "Which documents can I upload?",
    answer:
      "Form 16, salary slips, AIS, TIS, bank statements, investment proofs, and capital gains reports. TaxGPT automatically extracts salary, TDS, interest, and investment details from each.",
  },
  {
    question: "Can I cancel my subscription anytime?",
    answer:
      "Yes, you can cancel or downgrade your plan anytime from Settings. You'll retain access to paid features until the end of your current billing cycle.",
  },
];

export function FAQ() {
  const [openIndex, setOpenIndex] = useState<number | null>(0);

  return (
    <section id="faq" className="py-24">
      <div className="container">
        <div className="mx-auto max-w-2xl text-center">
          <h2 className="text-3xl font-semibold tracking-tight md:text-4xl">
            Frequently asked <span className="text-gradient">questions</span>
          </h2>
        </div>

        <div className="mx-auto mt-12 max-w-2xl divide-y divide-border rounded-2xl border border-border bg-card shadow-soft">
          {FAQS.map((faq, i) => (
            <div key={faq.question} className="px-6">
              <button
                onClick={() => setOpenIndex(openIndex === i ? null : i)}
                className="flex w-full items-center justify-between gap-4 py-5 text-left"
              >
                <span className="text-sm font-medium md:text-base">{faq.question}</span>
                <ChevronDown className={cn("h-4 w-4 shrink-0 transition-transform text-muted-foreground", openIndex === i && "rotate-180")} />
              </button>
              <AnimatePresence initial={false}>
                {openIndex === i && (
                  <motion.div
                    initial={{ height: 0, opacity: 0 }}
                    animate={{ height: "auto", opacity: 1 }}
                    exit={{ height: 0, opacity: 0 }}
                    transition={{ duration: 0.25 }}
                    className="overflow-hidden"
                  >
                    <p className="pb-5 text-sm text-muted-foreground">{faq.answer}</p>
                  </motion.div>
                )}
              </AnimatePresence>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
