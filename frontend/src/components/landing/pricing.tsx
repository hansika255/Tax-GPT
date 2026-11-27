"use client";

import { useState } from "react";
import Link from "next/link";
import { motion } from "framer-motion";
import { Check } from "lucide-react";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";

const PLANS = [
  {
    name: "Free",
    monthly: 0,
    annual: 0,
    description: "For simple returns and first-time filers.",
    features: ["Tax calculator (old & new regime)", "5 AI chat questions / month", "1 document upload", "Email support"],
    cta: "Start for free",
    highlighted: false,
  },
  {
    name: "Pro",
    monthly: 499,
    annual: 4999,
    description: "For salaried professionals who want to save more.",
    features: [
      "Unlimited AI chat assistant",
      "Unlimited document uploads",
      "Personalized tax-saving planner",
      "Full compliance tracker",
      "PDF & Excel report export",
      "Priority support",
    ],
    cta: "Start Pro trial",
    highlighted: true,
  },
  {
    name: "Business",
    monthly: 1499,
    annual: 14999,
    description: "For freelancers, consultants, and small firms.",
    features: [
      "Everything in Pro",
      "Multi-income & capital gains support",
      "GST reminders (coming soon)",
      "Dedicated account manager",
      "Team seats (up to 5)",
    ],
    cta: "Contact sales",
    highlighted: false,
  },
];

export function Pricing() {
  const [annual, setAnnual] = useState(false);

  return (
    <section id="pricing" className="py-24">
      <div className="container">
        <div className="mx-auto max-w-2xl text-center">
          <h2 className="text-3xl font-semibold tracking-tight md:text-4xl">
            Simple, <span className="text-gradient">transparent pricing</span>
          </h2>
          <p className="mt-4 text-muted-foreground">Start free. Upgrade when you need more from your AI tax assistant.</p>

          <div className="mt-6 inline-flex items-center gap-3 rounded-full border border-border p-1">
            <button
              onClick={() => setAnnual(false)}
              className={cn("rounded-full px-4 py-1.5 text-sm transition-colors", !annual ? "bg-brand-gradient text-white" : "text-muted-foreground")}
            >
              Monthly
            </button>
            <button
              onClick={() => setAnnual(true)}
              className={cn("rounded-full px-4 py-1.5 text-sm transition-colors", annual ? "bg-brand-gradient text-white" : "text-muted-foreground")}
            >
              Annual <span className="opacity-80">(save ~17%)</span>
            </button>
          </div>
        </div>

        <div className="mt-14 grid gap-6 md:grid-cols-3">
          {PLANS.map((plan, i) => (
            <motion.div
              key={plan.name}
              initial={{ opacity: 0, y: 16 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: "-60px" }}
              transition={{ duration: 0.5, delay: i * 0.1 }}
              className={cn(
                "relative rounded-2xl border p-8",
                plan.highlighted ? "border-primary-500 bg-card shadow-glow scale-[1.02]" : "border-border bg-card shadow-soft"
              )}
            >
              {plan.highlighted && (
                <span className="absolute -top-3 left-1/2 -translate-x-1/2 rounded-full bg-brand-gradient px-3 py-1 text-xs font-medium text-white">
                  Most popular
                </span>
              )}
              <h3 className="text-lg font-semibold">{plan.name}</h3>
              <p className="mt-1 text-sm text-muted-foreground">{plan.description}</p>
              <div className="mt-5 flex items-baseline gap-1">
                <span className="text-3xl font-semibold">₹{annual ? plan.annual : plan.monthly}</span>
                <span className="text-sm text-muted-foreground">/{annual ? "year" : "month"}</span>
              </div>

              <Button className="mt-6 w-full" variant={plan.highlighted ? "default" : "outline"} asChild>
                <Link href="/signup">{plan.cta}</Link>
              </Button>

              <ul className="mt-6 space-y-3">
                {plan.features.map((feature) => (
                  <li key={feature} className="flex items-start gap-2 text-sm">
                    <Check className="mt-0.5 h-4 w-4 shrink-0 text-primary-500" />
                    <span className="text-foreground/80">{feature}</span>
                  </li>
                ))}
              </ul>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
