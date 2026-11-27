"use client";

import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { motion } from "framer-motion";
import { Info } from "lucide-react";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Switch } from "@/components/ui/switch";
import { Label } from "@/components/ui/label";
import { CurrencyField } from "@/components/calculator/currency-field";
import { taxCalculatorSchema, type TaxCalculatorFormValues } from "@/lib/validators/tax-calculator";

const DEFAULT_VALUES: TaxCalculatorFormValues = {
  annual_gross_salary: 1200000,
  basic_salary_annual: 600000,
  other_income: 0,
  hra_received_annual: 240000,
  rent_paid_annual: 300000,
  is_metro_city: true,
  investments_80c: 150000,
  health_insurance_self: 15000,
  health_insurance_parents: 0,
  self_is_senior_citizen: false,
  parents_are_senior_citizens: false,
  nps_contribution_80ccd1b: 0,
  home_loan_interest: 0,
  home_loan_is_self_occupied: true,
  education_loan_interest: 0,
  stcg_equity: 0,
  ltcg_equity: 0,
  tds_paid: 0,
};

export function TaxCalculatorForm({
  onSubmit,
  isLoading,
}: {
  onSubmit: (values: TaxCalculatorFormValues) => void;
  isLoading: boolean;
}) {
  const {
    register,
    handleSubmit,
    watch,
    setValue,
    formState: { errors },
  } = useForm<TaxCalculatorFormValues>({
    resolver: zodResolver(taxCalculatorSchema),
    defaultValues: DEFAULT_VALUES,
  });

  const isMetro = watch("is_metro_city");
  const selfSenior = watch("self_is_senior_citizen");
  const parentsSenior = watch("parents_are_senior_citizens");
  const homeLoanSelfOccupied = watch("home_loan_is_self_occupied");

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.4 }}>
        <Card>
          <CardHeader>
            <CardTitle>Income</CardTitle>
          </CardHeader>
          <CardContent className="grid gap-4 sm:grid-cols-2">
            <CurrencyField
              id="annual_gross_salary"
              label="Annual gross salary"
              hint="Total CTC minus employer PF contribution"
              error={errors.annual_gross_salary?.message}
              {...register("annual_gross_salary")}
            />
            <CurrencyField
              id="basic_salary_annual"
              label="Basic salary (annual)"
              hint="Used to calculate HRA exemption"
              {...register("basic_salary_annual")}
            />
            <CurrencyField
              id="other_income"
              label="Other income"
              hint="Interest, rent received, etc. (slab-rate income)"
              {...register("other_income")}
            />
            <CurrencyField id="tds_paid" label="TDS already deducted" hint="From Form 16 / 26AS" {...register("tds_paid")} />
          </CardContent>
        </Card>
      </motion.div>

      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.4, delay: 0.05 }}>
        <Card>
          <CardHeader>
            <CardTitle>HRA (old regime only)</CardTitle>
          </CardHeader>
          <CardContent className="grid gap-4 sm:grid-cols-2">
            <CurrencyField id="hra_received_annual" label="HRA received (annual)" {...register("hra_received_annual")} />
            <CurrencyField id="rent_paid_annual" label="Rent paid (annual)" {...register("rent_paid_annual")} />
            <div className="flex items-center justify-between rounded-xl border border-border px-4 py-3 sm:col-span-2">
              <div>
                <Label className="mb-0">I live in a metro city</Label>
                <p className="text-xs text-muted-foreground">Delhi, Mumbai, Kolkata, or Chennai (50% exemption vs. 40%)</p>
              </div>
              <Switch checked={isMetro} onCheckedChange={(v) => setValue("is_metro_city", v)} />
            </div>
          </CardContent>
        </Card>
      </motion.div>

      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.4, delay: 0.1 }}>
        <Card>
          <CardHeader>
            <CardTitle>Deductions (old regime only)</CardTitle>
          </CardHeader>
          <CardContent className="grid gap-4 sm:grid-cols-2">
            <CurrencyField
              id="investments_80c"
              label="Section 80C investments"
              hint="PPF, ELSS, EPF, life insurance — capped at ₹1,50,000"
              {...register("investments_80c")}
            />
            <CurrencyField
              id="nps_contribution_80ccd1b"
              label="NPS contribution (80CCD 1B)"
              hint="Capped at ₹50,000"
              {...register("nps_contribution_80ccd1b")}
            />
            <CurrencyField id="health_insurance_self" label="Health insurance — self" {...register("health_insurance_self")} />
            <CurrencyField
              id="health_insurance_parents"
              label="Health insurance — parents"
              {...register("health_insurance_parents")}
            />
            <div className="flex items-center justify-between rounded-xl border border-border px-4 py-3">
              <Label className="mb-0">I am a senior citizen (60+)</Label>
              <Switch checked={selfSenior} onCheckedChange={(v) => setValue("self_is_senior_citizen", v)} />
            </div>
            <div className="flex items-center justify-between rounded-xl border border-border px-4 py-3">
              <Label className="mb-0">Parents are senior citizens</Label>
              <Switch checked={parentsSenior} onCheckedChange={(v) => setValue("parents_are_senior_citizens", v)} />
            </div>
            <CurrencyField
              id="home_loan_interest"
              label="Home loan interest paid"
              hint={homeLoanSelfOccupied ? "Capped at ₹2,00,000 for self-occupied" : "No cap for let-out property"}
              {...register("home_loan_interest")}
            />
            <div className="flex items-center justify-between rounded-xl border border-border px-4 py-3">
              <Label className="mb-0">Self-occupied property</Label>
              <Switch
                checked={homeLoanSelfOccupied}
                onCheckedChange={(v) => setValue("home_loan_is_self_occupied", v)}
              />
            </div>
            <CurrencyField
              id="education_loan_interest"
              label="Education loan interest (80E)"
              hint="No upper cap"
              {...register("education_loan_interest")}
            />
          </CardContent>
        </Card>
      </motion.div>

      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.4, delay: 0.15 }}>
        <Card>
          <CardHeader>
            <CardTitle>Capital Gains (equity)</CardTitle>
          </CardHeader>
          <CardContent className="grid gap-4 sm:grid-cols-2">
            <CurrencyField
              id="stcg_equity"
              label="Short-term capital gains"
              hint="Taxed flat at 20%, same under both regimes"
              {...register("stcg_equity")}
            />
            <CurrencyField
              id="ltcg_equity"
              label="Long-term capital gains"
              hint="₹1,25,000 exempt, then taxed at 12.5%"
              {...register("ltcg_equity")}
            />
            <div className="flex items-start gap-2 rounded-xl bg-muted p-3 text-xs text-muted-foreground sm:col-span-2">
              <Info className="mt-0.5 h-3.5 w-3.5 shrink-0" />
              Only listed equity shares and equity mutual funds are supported here. Debt funds, property, and gold
              follow different rules.
            </div>
          </CardContent>
        </Card>
      </motion.div>

      <Button type="submit" size="lg" className="w-full" isLoading={isLoading}>
        Calculate my tax
      </Button>
    </form>
  );
}
