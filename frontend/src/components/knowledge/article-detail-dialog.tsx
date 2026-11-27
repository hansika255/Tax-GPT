"use client";

import { Loader2 } from "lucide-react";
import { Dialog, DialogContent, DialogHeader, DialogTitle } from "@/components/ui/dialog";
import { CATEGORY_LABELS, CATEGORY_STYLES } from "@/lib/knowledge-constants";
import { useKnowledgeArticle } from "@/hooks/use-knowledge";
import { cn } from "@/lib/utils";

export function ArticleDetailDialog({ articleId, onClose }: { articleId: string | null; onClose: () => void }) {
  const { data: article, isLoading } = useKnowledgeArticle(articleId);

  return (
    <Dialog open={!!articleId} onOpenChange={(open) => !open && onClose()}>
      <DialogContent>
        {isLoading && (
          <div className="flex justify-center py-12">
            <Loader2 className="h-6 w-6 animate-spin text-muted-foreground" />
          </div>
        )}

        {article && (
          <>
            <DialogHeader>
              <span className={cn("mb-2 inline-block w-fit rounded-full px-2 py-0.5 text-[10px] font-medium", CATEGORY_STYLES[article.category])}>
                {CATEGORY_LABELS[article.category]}
              </span>
              <DialogTitle>{article.title}</DialogTitle>
              {article.section_reference && <p className="mt-1 text-xs text-muted-foreground">{article.section_reference}</p>}
            </DialogHeader>

            <p className="text-sm leading-relaxed text-foreground/90">{article.content}</p>

            {article.tags.length > 0 && (
              <div className="mt-4 flex flex-wrap gap-1.5">
                {article.tags.map((tag) => (
                  <span key={tag} className="rounded-full bg-muted px-2 py-0.5 text-[10px] text-muted-foreground">
                    #{tag}
                  </span>
                ))}
              </div>
            )}
          </>
        )}
      </DialogContent>
    </Dialog>
  );
}
