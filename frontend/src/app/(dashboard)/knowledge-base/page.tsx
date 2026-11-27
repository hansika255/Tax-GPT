"use client";

import { useState } from "react";
import { Loader2 } from "lucide-react";
import { KnowledgeSearchBar } from "@/components/knowledge/knowledge-search-bar";
import { SearchResultsList } from "@/components/knowledge/search-results-list";
import { ArticleBrowseGrid } from "@/components/knowledge/article-browse-grid";
import { ArticleDetailDialog } from "@/components/knowledge/article-detail-dialog";
import { useKnowledgeArticles, useKnowledgeSearch } from "@/hooks/use-knowledge";

export default function KnowledgeBasePage() {
  const [query, setQuery] = useState("");
  const [selectedArticleId, setSelectedArticleId] = useState<string | null>(null);

  const { data: searchData, isFetching: isSearching } = useKnowledgeSearch(query);
  const { data: articles, isLoading: isLoadingArticles } = useKnowledgeArticles();

  const isSearchActive = query.trim().length >= 2;

  return (
    <div className="mx-auto max-w-5xl">
      <div className="mb-8">
        <h1 className="text-2xl font-semibold tracking-tight">Knowledge Base</h1>
        <p className="mt-1 text-sm text-muted-foreground">
          Search Indian tax law explainers — Income Tax Act sections, FAQs, and compliance guidance.
        </p>
      </div>

      <div className="mb-6">
        <KnowledgeSearchBar onSearch={setQuery} />
        {searchData && isSearchActive && (
          <p className="mt-2 text-xs text-muted-foreground">
            {searchData.results.length} result{searchData.results.length !== 1 ? "s" : ""} ·{" "}
            {searchData.search_mode === "vector" ? "semantic search" : "keyword search"}
          </p>
        )}
      </div>

      {isSearchActive ? (
        isSearching ? (
          <div className="flex justify-center py-16">
            <Loader2 className="h-6 w-6 animate-spin text-muted-foreground" />
          </div>
        ) : (
          <SearchResultsList results={searchData?.results ?? []} onSelect={setSelectedArticleId} />
        )
      ) : isLoadingArticles ? (
        <div className="flex justify-center py-16">
          <Loader2 className="h-6 w-6 animate-spin text-muted-foreground" />
        </div>
      ) : (
        <ArticleBrowseGrid articles={articles ?? []} onSelect={setSelectedArticleId} />
      )}

      <ArticleDetailDialog articleId={selectedArticleId} onClose={() => setSelectedArticleId(null)} />
    </div>
  );
}
