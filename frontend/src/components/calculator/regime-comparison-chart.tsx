"use client";

import { Bar, BarChart, CartesianGrid, Legend, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import type { TaxCalculatorResult } from "@/types/tax-calculator";

function formatINRShort(value: number) {
  if (value >= 100000) return `₹${(value / 100000).toFixed(1)}L`;
  return `₹${value}`;
}

export function RegimeComparisonChart({ result }: { result: TaxCalculatorResult }) {
  const data = [
    {
      name: "Old Regime",
      "Taxable Income": result.old_regime.taxable_income,
      "Tax Payable": result.old_regime.total_tax_payable,
    },
    {
      name: "New Regime",
      "Taxable Income": result.new_regime.taxable_income,
      "Tax Payable": result.new_regime.total_tax_payable,
    },
  ];

  return (
    <Card>
      <CardHeader>
        <CardTitle>Regime Comparison</CardTitle>
      </CardHeader>
      <CardContent className="h-72 pt-2">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={data} margin={{ top: 8, right: 8, left: 8, bottom: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="hsl(var(--border))" />
            <XAxis dataKey="name" tick={{ fontSize: 12 }} />
            <YAxis tickFormatter={formatINRShort} tick={{ fontSize: 12 }} />
            <Tooltip formatter={(value: number) => formatINRShort(value)} contentStyle={{ borderRadius: 12, border: "1px solid hsl(var(--border))" }} />
            <Legend wrapperStyle={{ fontSize: 12 }} />
            <Bar dataKey="Taxable Income" fill="#8f7bff" radius={[6, 6, 0, 0]} />
            <Bar dataKey="Tax Payable" fill="#3b6fed" radius={[6, 6, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </CardContent>
    </Card>
  );
}
