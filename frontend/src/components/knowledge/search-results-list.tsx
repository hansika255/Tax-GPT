import { BookOpenCheck } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { CATEGORY_LABELS, CATEGORY_STYLES } from "@/lib/knowledge-constants";
import { cn } from "@/lib/utils";
import type { SearchResultItem } from "@/types/knowledge";

export function SearchResultsList({
  results,
  onSelect,
}: {
  results: SearchResultItem[];
  onSelect: (articleId: string) => void;
}) {
  if (results.length === 0) {
    return (
      <div className="flex flex-col items-center gap-2 rounded-2xl border border-dashed border-border py-16 text-center">
        <BookOpenCheck className="h-8 w-8 text-muted-foreground" />
        <p className="text-sm text-muted-foreground">No matching articles found. Try different keywords.</p>
      </div>
    );
  }

  return (
    <div className="space-y-3">
      {results.map((result) => (
        <Card
          key={result.article_id}
          className="cursor-pointer transition-all hover:-translate-y-0.5 hover:shadow-glow"
          onClick={() => onSelect(result.article_id)}
        >
          <CardContent className="py-4">
            <div className="flex items-center gap-2">
              <span className={cn("rounded-full px-2 py-0.5 text-[10px] font-medium", CATEGORY_STYLES[result.category])}>
                {CATEGORY_LABELS[result.category]}
              </span>
              {result.section_reference && <span className="text-xs text-muted-foreground">{result.section_reference}</span>}
            </div>
            <h3 className="mt-2 text-sm font-semibold">{result.title}</h3>
            <p className="mt-1 line-clamp-2 text-xs text-muted-foreground">{result.snippet}</p>
          </CardContent>
        </Card>
      ))}
    </div>
  );
}
