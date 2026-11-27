import { Card, CardContent } from "@/components/ui/card";
import { CATEGORY_LABELS, CATEGORY_STYLES } from "@/lib/knowledge-constants";
import { cn } from "@/lib/utils";
import type { ArticleListItem } from "@/types/knowledge";

export function ArticleBrowseGrid({
  articles,
  onSelect,
}: {
  articles: ArticleListItem[];
  onSelect: (id: string) => void;
}) {
  return (
    <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
      {articles.map((article) => (
        <Card
          key={article.id}
          className="cursor-pointer transition-all hover:-translate-y-0.5 hover:shadow-glow"
          onClick={() => onSelect(article.id)}
        >
          <CardContent className="py-4">
            <span className={cn("rounded-full px-2 py-0.5 text-[10px] font-medium", CATEGORY_STYLES[article.category])}>
              {CATEGORY_LABELS[article.category]}
            </span>
            <h3 className="mt-2 text-sm font-semibold">{article.title}</h3>
            {article.section_reference && <p className="mt-1 text-xs text-muted-foreground">{article.section_reference}</p>}
          </CardContent>
        </Card>
      ))}
    </div>
  );
}
