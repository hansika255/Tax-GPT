"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import type { TaxCalculatorResult } from "@/types/tax-calculator";

function formatINR(value: number) {
  return new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 }).format(value);
}

function SlabTable({ regime }: { regime: TaxCalculatorResult["old_regime"] }) {
  return (
    <table className="w-full text-sm">
      <thead>
        <tr className="border-b border-border text-left text-xs text-muted-foreground">
          <th className="pb-2 font-medium">Slab</th>
          <th className="pb-2 font-medium">Rate</th>
          <th className="pb-2 text-right font-medium">Taxable Amount</th>
          <th className="pb-2 text-right font-medium">Tax</th>
        </tr>
      </thead>
      <tbody className="divide-y divide-border">
        {regime.slab_breakdown.map((slab, i) => (
          <tr key={i}>
            <td className="py-2 text-xs">
              {formatINR(slab.from_amount)} – {slab.to_amount ? formatINR(slab.to_amount) : "above"}
            </td>
            <td className="py-2">{(slab.rate * 100).toFixed(0)}%</td>
            <td className="py-2 text-right">{formatINR(slab.taxable_amount)}</td>
            <td className="py-2 text-right font-medium">{formatINR(slab.tax)}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

function DeductionTable({ regime }: { regime: TaxCalculatorResult["old_regime"] }) {
  const labels: Record<string, string> = {
    standard_deduction: "Standard deduction",
    hra_exemption: "HRA exemption",
    section_80c: "Section 80C",
    section_80d: "Section 80D",
    nps_80ccd1b: "NPS (80CCD 1B)",
    home_loan_interest: "Home loan interest",
    education_loan_interest: "Education loan interest (80E)",
  };

  return (
    <ul className="space-y-2 text-sm">
      {Object.entries(regime.deduction_breakdown)
        .filter(([, value]) => value > 0)
        .map(([key, value]) => (
          <li key={key} className="flex justify-between">
            <span className="text-muted-foreground">{labels[key] ?? key}</span>
            <span className="font-medium">{formatINR(value)}</span>
          </li>
        ))}
      {Object.values(regime.deduction_breakdown).every((v) => v === 0) && (
        <li className="text-muted-foreground">No deductions applied.</li>
      )}
    </ul>
  );
}

export function SlabBreakdownCard({ result }: { result: TaxCalculatorResult }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Detailed Calculation</CardTitle>
      </CardHeader>
      <CardContent>
        <Tabs defaultValue="old">
          <TabsList>
            <TabsTrigger value="old">Old Regime</TabsTrigger>
            <TabsTrigger value="new">New Regime</TabsTrigger>
          </TabsList>

          <TabsContent value="old">
            <div className="grid gap-6 md:grid-cols-2">
              <div>
                <h4 className="mb-2 text-xs font-medium uppercase tracking-wide text-muted-foreground">Slab-wise tax</h4>
                <SlabTable regime={result.old_regime} />
              </div>
              <div>
                <h4 className="mb-2 text-xs font-medium uppercase tracking-wide text-muted-foreground">Deductions applied</h4>
                <DeductionTable regime={result.old_regime} />
              </div>
            </div>
          </TabsContent>

          <TabsContent value="new">
            <div className="grid gap-6 md:grid-cols-2">
              <div>
                <h4 className="mb-2 text-xs font-medium uppercase tracking-wide text-muted-foreground">Slab-wise tax</h4>
                <SlabTable regime={result.new_regime} />
              </div>
              <div>
                <h4 className="mb-2 text-xs font-medium uppercase tracking-wide text-muted-foreground">Deductions applied</h4>
                <DeductionTable regime={result.new_regime} />
                <p className="mt-3 text-xs text-muted-foreground">
                  Most Chapter VI-A deductions (80C, 80D, HRA) aren&apos;t available under the new regime.
                </p>
              </div>
            </div>
          </TabsContent>
        </Tabs>
      </CardContent>
    </Card>
  );
}
