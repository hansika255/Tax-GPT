import * as React from "react";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { cn } from "@/lib/utils";

interface CurrencyFieldProps extends React.InputHTMLAttributes<HTMLInputElement> {
  label: string;
  hint?: string;
  error?: string;
}

const CurrencyField = React.forwardRef<HTMLInputElement, CurrencyFieldProps>(
  ({ label, hint, error, className, id, ...props }, ref) => {
    return (
      <div>
        <Label htmlFor={id}>{label}</Label>
        <div className="relative">
          <span className="pointer-events-none absolute left-4 top-1/2 -translate-y-1/2 text-sm text-muted-foreground">₹</span>
          <Input id={id} ref={ref} type="number" min={0} className={cn("pl-8", className)} {...props} />
        </div>
        {hint && !error && <p className="mt-1 text-xs text-muted-foreground">{hint}</p>}
        {error && <p className="mt-1 text-xs text-red-500">{error}</p>}
      </div>
    );
  }
);
CurrencyField.displayName = "CurrencyField";

export { CurrencyField };
