import type {
  ChatRequest,
  ChatResponse,
  DocumentListResponse,
  DocumentUploadResponse,
  HealthResponse,
} from "../types/api";

const API_BASE = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, init);
  if (!response.ok) {
    const detail = await response.text();
    throw new Error(`HTTP ${response.status}: ${detail || response.statusText}`);
  }
  return (await response.json()) as T;
}

export const apiClient = {
  getHealth: () => request<HealthResponse>("/health"),

  listDocuments: () => request<DocumentListResponse>("/api/v1/documents"),

  uploadDocument: (file: File) => {
    const formData = new FormData();
    formData.append("file", file);
    return request<DocumentUploadResponse>("/api/v1/documents", {
      method: "POST",
      body: formData,
    });
  },

  sendChat: (payload: ChatRequest) =>
    request<ChatResponse>("/api/v1/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }),
};
