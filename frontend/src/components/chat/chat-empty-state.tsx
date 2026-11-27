import { Sparkles } from "lucide-react";

const SUGGESTIONS = [
  "Which tax regime is better for someone earning ₹15L?",
  "Explain Section 80C in simple terms",
  "Can I claim HRA if I live with my parents?",
  "What's the difference between STCG and LTCG on stocks?",
];

export function ChatEmptyState({ onPick }: { onPick: (text: string) => void }) {
  return (
    <div className="flex h-full flex-col items-center justify-center gap-6 px-4 text-center">
      <div className="flex h-14 w-14 items-center justify-center rounded-2xl bg-brand-gradient text-white shadow-glow">
        <Sparkles className="h-7 w-7" />
      </div>
      <div>
        <h2 className="text-lg font-semibold">Ask TaxGPT anything</h2>
        <p className="mt-1 max-w-sm text-sm text-muted-foreground">
          Deductions, regimes, HRA, capital gains — get plain-English answers grounded in the
          Income Tax Act.
        </p>
      </div>
      <div className="grid w-full max-w-lg gap-2 sm:grid-cols-2">
        {SUGGESTIONS.map((s) => (
          <button
            key={s}
            onClick={() => onPick(s)}
            className="rounded-xl border border-border bg-card p-3 text-left text-xs text-foreground/80 transition-colors hover:border-primary-500 hover:bg-muted"
          >
            {s}
          </button>
        ))}
      </div>
    </div>
  );
}
