export type KnowledgeCategory = "act_section" | "circular" | "notification" | "budget_update" | "faq";

export interface SearchResultItem {
  article_id: string;
  title: string;
  snippet: string;
  section_reference: string | null;
  category: KnowledgeCategory;
  source_url: string | null;
}

export interface SearchResponse {
  query: string;
  results: SearchResultItem[];
  search_mode: "vector" | "keyword";
}

export interface ArticleListItem {
  id: string;
  title: string;
  category: KnowledgeCategory;
  section_reference: string | null;
  tags: string[];
}

export interface ArticleDetail {
  id: string;
  title: string;
  category: KnowledgeCategory;
  section_reference: string | null;
  content: string;
  tags: string[];
  source_url: string | null;
  updated_at: string;
}
