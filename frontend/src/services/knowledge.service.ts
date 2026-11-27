import { api } from "@/lib/api-client";
import type { ArticleDetail, ArticleListItem, SearchResponse } from "@/types/knowledge";

export const knowledgeService = {
  async search(query: string) {
    const { data } = await api.get<SearchResponse>("/knowledge/search", { params: { q: query } });
    return data;
  },

  async listArticles() {
    const { data } = await api.get<ArticleListItem[]>("/knowledge/articles");
    return data;
  },

  async getArticle(id: string) {
    const { data } = await api.get<ArticleDetail>(`/knowledge/articles/${id}`);
    return data;
  },
};
