export interface HealthResponse {
  status: string;
  environment: string;
}

export interface SourceCitation {
  chunk_id: string;
  document_id: string;
  content: string;
  score: number;
  metadata: Record<string, unknown>;
}

export interface ChatRequest {
  query: string;
  top_k?: number;
  session_id?: string;
}

export interface ChatResponse {
  query: string;
  answer: string;
  sources: SourceCitation[];
  model: string;
  session_id?: string | null;
}

export interface DocumentSummary {
  id: string;
  filename: string;
  chunk_count: number;
  metadata: Record<string, unknown>;
}

export interface DocumentListResponse {
  documents: DocumentSummary[];
}

export interface DocumentUploadResponse {
  document_id: string;
  filename: string;
  chunks_indexed: number;
}
