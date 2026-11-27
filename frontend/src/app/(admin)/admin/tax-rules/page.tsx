"use client";

import { Info } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { useAdminTaxRules } from "@/hooks/use-admin";

function formatINR(value: number) {
  return new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 }).format(value);
}

export default function AdminTaxRulesPage() {
  const { data: rules, isLoading } = useAdminTaxRules();

  return (
    <div className="mx-auto max-w-4xl">
      <div className="mb-8">
        <h1 className="text-2xl font-semibold tracking-tight">Tax Rule Management</h1>
        <p className="mt-1 text-sm text-muted-foreground">The currently active slab, deduction, and surcharge configuration.</p>
      </div>

      <div className="mb-6 flex items-start gap-2 rounded-xl border border-primary-200 bg-primary-50 p-3 text-xs text-primary-700 dark:border-primary-900 dark:bg-primary-900/20 dark:text-primary-300">
        <Info className="mt-0.5 h-3.5 w-3.5 shrink-0" />
        Tax rules are versioned in code by financial year, not editable at runtime — this keeps every
        change to statutory figures behind code review. To add a new financial year&apos;s rules, add a new
        entry in <code className="rounded bg-black/10 px-1 dark:bg-white/10">app/services/tax_engine/config.py</code> and redeploy.
      </div>

      {isLoading ? (
        <div className="space-y-4">
          <Skeleton className="h-48 w-full rounded-2xl" />
          <Skeleton className="h-48 w-full rounded-2xl" />
        </div>
      ) : rules ? (
        <div className="space-y-6">
          <Card>
            <CardHeader>
              <CardTitle>Financial Year {rules.financial_year}</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="grid gap-6 md:grid-cols-2">
                <div>
                  <h4 className="mb-2 text-xs font-medium uppercase tracking-wide text-muted-foreground">Old Regime Slabs</h4>
                  <ul className="space-y-1 text-sm">
                    {rules.old_regime_slabs.map((slab, i) => (
                      <li key={i} className="flex justify-between border-b border-border py-1.5 last:border-0">
                        <span className="text-muted-foreground">
                          {formatINR(i === 0 ? 0 : rules.old_regime_slabs[i - 1].up_to ?? 0)} –{" "}
                          {slab.up_to ? formatINR(slab.up_to) : "Above"}
                        </span>
                        <span className="font-medium">{(slab.rate * 100).toFixed(0)}%</span>
                      </li>
                    ))}
                  </ul>
                </div>
                <div>
                  <h4 className="mb-2 text-xs font-medium uppercase tracking-wide text-muted-foreground">New Regime Slabs</h4>
                  <ul className="space-y-1 text-sm">
                    {rules.new_regime_slabs.map((slab, i) => (
                      <li key={i} className="flex justify-between border-b border-border py-1.5 last:border-0">
                        <span className="text-muted-foreground">
                          {formatINR(i === 0 ? 0 : rules.new_regime_slabs[i - 1].up_to ?? 0)} –{" "}
                          {slab.up_to ? formatINR(slab.up_to) : "Above"}
                        </span>
                        <span className="font-medium">{(slab.rate * 100).toFixed(0)}%</span>
                      </li>
                    ))}
                  </ul>
                </div>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>Deduction Caps</CardTitle>
            </CardHeader>
            <CardContent>
              <ul className="grid gap-2 sm:grid-cols-2">
                {Object.entries(rules.deduction_caps).map(([key, value]) => (
                  <li key={key} className="flex justify-between text-sm">
                    <span className="text-muted-foreground">{key.replace(/_/g, " ")}</span>
                    <span className="font-medium">{formatINR(value)}</span>
                  </li>
                ))}
              </ul>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>Capital Gains</CardTitle>
            </CardHeader>
            <CardContent>
              <ul className="space-y-2 text-sm">
                {Object.entries(rules.capital_gains).map(([key, value]) => (
                  <li key={key} className="flex justify-between">
                    <span className="text-muted-foreground">{key.replace(/_/g, " ")}</span>
                    <span className="font-medium">{key.includes("rate") ? `${(value * 100).toFixed(1)}%` : formatINR(value)}</span>
                  </li>
                ))}
              </ul>
            </CardContent>
          </Card>
        </div>
      ) : null}
    </div>
  );
}
