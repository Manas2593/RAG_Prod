import { useEffect, useState } from "react";
import { apiClient } from "./api/client";
import { ChatPanel } from "./components/ChatPanel";
import { DocumentPanel } from "./components/DocumentPanel";
import type { HealthResponse } from "./types/api";

export function App() {
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [healthError, setHealthError] = useState<string | null>(null);

  useEffect(() => {
    apiClient
      .getHealth()
      .then(setHealth)
      .catch((err) => setHealthError(err instanceof Error ? err.message : "Backend unreachable"));
  }, []);

  return (
    <main className="container">
      <header className="header">
        <h1>RAG Prod</h1>
        <span className={health ? "badge ok" : "badge err"}>
          {health ? `API: ${health.status} (${health.environment})` : healthError ?? "Checking API..."}
        </span>
      </header>
      <div className="grid">
        <DocumentPanel />
        <ChatPanel />
      </div>
    </main>
  );
}

export default App;
