"use client";

import { useState } from "react";
import { Star } from "lucide-react";
import { toast } from "sonner";
import { Dialog, DialogContent, DialogHeader, DialogTitle } from "@/components/ui/dialog";
import { Button } from "@/components/ui/button";
import { Label } from "@/components/ui/label";
import { api } from "@/lib/api-client";
import { cn } from "@/lib/utils";

const CATEGORIES = [
  { value: "bug", label: "Bug" },
  { value: "feature_request", label: "Feature Request" },
  { value: "ai_accuracy", label: "AI Accuracy" },
  { value: "general", label: "General" },
];

export function FeedbackDialog({ open, onOpenChange }: { open: boolean; onOpenChange: (open: boolean) => void }) {
  const [category, setCategory] = useState("general");
  const [message, setMessage] = useState("");
  const [rating, setRating] = useState<number | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  async function handleSubmit() {
    if (message.trim().length < 5) {
      toast.error("Please write a bit more detail.");
      return;
    }
    setIsSubmitting(true);
    try {
      await api.post("/feedback", { category, message, rating });
      toast.success("Thanks for the feedback!");
      setMessage("");
      setRating(null);
      onOpenChange(false);
    } catch {
      toast.error("Couldn't submit feedback. Please try again.");
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent>
        <DialogHeader>
          <DialogTitle>Send feedback</DialogTitle>
          <p className="mt-1 text-xs text-muted-foreground">Help us improve TaxGPT — bugs, ideas, anything.</p>
        </DialogHeader>

        <div className="space-y-4">
          <div>
            <Label>Category</Label>
            <div className="flex flex-wrap gap-2">
              {CATEGORIES.map((c) => (
                <button
                  key={c.value}
                  type="button"
                  onClick={() => setCategory(c.value)}
                  className={cn(
                    "rounded-full border px-3 py-1 text-xs transition-colors",
                    category === c.value ? "border-primary-500 bg-primary-50 text-primary-700 dark:bg-primary-900/20 dark:text-primary-300" : "border-border text-muted-foreground"
                  )}
                >
                  {c.label}
                </button>
              ))}
            </div>
          </div>

          <div>
            <Label>How would you rate your experience? (optional)</Label>
            <div className="flex gap-1">
              {[1, 2, 3, 4, 5].map((n) => (
                <button key={n} type="button" onClick={() => setRating(n === rating ? null : n)}>
                  <Star className={cn("h-6 w-6", rating && n <= rating ? "fill-amber-400 text-amber-400" : "text-muted-foreground")} />
                </button>
              ))}
            </div>
          </div>

          <div>
            <Label htmlFor="feedback-message">Your feedback</Label>
            <textarea
              id="feedback-message"
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              rows={4}
              placeholder="Tell us what's working, what's not, or what you'd like to see..."
              className="w-full resize-none rounded-xl border border-border bg-white/70 dark:bg-white/5 px-4 py-2.5 text-sm placeholder:text-muted-foreground focus:outline-none focus:ring-2 focus:ring-primary-500/40"
            />
          </div>

          <Button className="w-full" onClick={handleSubmit} isLoading={isSubmitting}>
            Submit feedback
          </Button>
        </div>
      </DialogContent>
    </Dialog>
  );
}
