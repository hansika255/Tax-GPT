import { z } from "zod";

export const taxCalculatorSchema = z.object({
  annual_gross_salary: z.coerce.number().min(0, "Enter your gross annual salary"),
  basic_salary_annual: z.coerce.number().min(0).default(0),
  other_income: z.coerce.number().min(0).default(0),

  hra_received_annual: z.coerce.number().min(0).default(0),
  rent_paid_annual: z.coerce.number().min(0).default(0),
  is_metro_city: z.boolean().default(false),

  investments_80c: z.coerce.number().min(0).default(0),
  health_insurance_self: z.coerce.number().min(0).default(0),
  health_insurance_parents: z.coerce.number().min(0).default(0),
  self_is_senior_citizen: z.boolean().default(false),
  parents_are_senior_citizens: z.boolean().default(false),
  nps_contribution_80ccd1b: z.coerce.number().min(0).default(0),
  home_loan_interest: z.coerce.number().min(0).default(0),
  home_loan_is_self_occupied: z.boolean().default(true),
  education_loan_interest: z.coerce.number().min(0).default(0),

  stcg_equity: z.coerce.number().min(0).default(0),
  ltcg_equity: z.coerce.number().min(0).default(0),

  tds_paid: z.coerce.number().min(0).default(0),
});

export type TaxCalculatorFormValues = z.infer<typeof taxCalculatorSchema>;
