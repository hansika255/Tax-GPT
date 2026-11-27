"use client";

import { useQuery } from "@tanstack/react-query";
import { knowledgeService } from "@/services/knowledge.service";

export function useKnowledgeSearch(query: string) {
  return useQuery({
    queryKey: ["knowledge-search", query],
    queryFn: () => knowledgeService.search(query),
    enabled: query.trim().length >= 2,
  });
}

export function useKnowledgeArticles() {
  return useQuery({
    queryKey: ["knowledge-articles"],
    queryFn: knowledgeService.listArticles,
  });
}

export function useKnowledgeArticle(id: string | null) {
  return useQuery({
    queryKey: ["knowledge-article", id],
    queryFn: () => knowledgeService.getArticle(id as string),
    enabled: !!id,
  });
}
