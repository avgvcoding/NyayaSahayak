export type LanguagePreference = "auto" | "en" | "hi" | "bilingual";
export type DraftMode = "general" | "fir_application" | "complaint_letter" | "legal_notice";
export type ChatRole = "user" | "assistant";

export interface SourceChunk {
  id: string;
  title: string;
  source_url?: string | null;
  source_slug: string;
  snippet: string;
  score: number;
  tags: string[];
}

export interface ChatMessage {
  role: ChatRole;
  content: string;
}

export interface ChatRequest {
  messages: Array<{ role: "user" | "assistant"; content: string }>;
  preferred_language: LanguagePreference;
  draft_mode: DraftMode;
}

export interface ChatResponse {
  answer: string;
  disclaimer: string;
  language: LanguagePreference | "en" | "hi";
  sources: SourceChunk[];
  retrieved_at: string;
}

export interface RetrievalResponse {
  query: string;
  results: SourceChunk[];
}

export interface HealthResponse {
  status: string;
  app_name: string;
  chat_model: string;
  embed_model: string;
  collection_size: number;
  manifest_exists: boolean;
  ollama_reachable: boolean;
}
