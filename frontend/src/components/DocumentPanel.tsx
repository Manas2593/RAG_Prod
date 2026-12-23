import { ChangeEvent, useEffect, useState } from "react";
import { apiClient } from "../api/client";
import type { DocumentSummary } from "../types/api";

export function DocumentPanel() {
  const [documents, setDocuments] = useState<DocumentSummary[]>([]);
  const [status, setStatus] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    apiClient
      .listDocuments()
      .then((res) => setDocuments(res.documents))
      .catch((err) => setError(err instanceof Error ? err.message : "Failed to load documents"));
  }, []);

  async function handleFileChange(event: ChangeEvent<HTMLInputElement>) {
    const file = event.target.files?.[0];
    if (!file) return;

    setStatus("Uploading...");
    setError(null);
    try {
      const res = await apiClient.uploadDocument(file);
      setStatus(`Indexed ${res.filename} (${res.chunks_indexed} chunks)`);
      const list = await apiClient.listDocuments();
      setDocuments(list.documents);
    } catch (err) {
      setStatus(null);
      setError(err instanceof Error ? err.message : "Upload failed");
    }
  }

  return (
    <section className="panel">
      <h2>Documents</h2>
      <input type="file" onChange={handleFileChange} accept=".txt,.md,.pdf" />
      {status && <p className="muted">{status}</p>}
      {error && <p className="error">{error}</p>}
      {documents.length === 0 ? (
        <p className="muted">No documents indexed yet.</p>
      ) : (
        <ul>
          {documents.map((doc) => (
            <li key={doc.id}>
              {doc.filename} ({doc.chunk_count} chunks)
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}
