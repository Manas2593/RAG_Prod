# RAG Prod

Modular monorepo separating the RAG engine, FastAPI orchestration backend, React frontend, and Docker infrastructure.

## Structure

```text
rag_prod/
├── rag_core/       # Standalone, framework-agnostic RAG engine
│   └── src/rag_core/
│       ├── config.py        # RAG settings (Qdrant, embeddings, LLM, chunking, retrieval)
│       ├── schemas.py       # Pure domain models (Document, Chunk, RetrievedChunk, RAGResponse)
│       ├── ingestion/       # Loaders, chunkers, and IngestionPipeline
│       ├── embeddings/      # EmbeddingProvider protocol & factory
│       ├── vector_store/    # VectorStore protocol & Qdrant adapter
│       ├── retrieval/       # Retriever protocol, VectorRetriever & Reranker
│       ├── generation/      # LLMProvider protocol, prompt templates, AnswerGenerator & factory
│       └── pipeline.py      # RAGPipeline (retrieve -> rerank -> generate)
├── backend/        # FastAPI orchestration service (depends on rag_core)
│   └── src/app/
│       ├── main.py          # App factory, CORS, router mounting
│       ├── config.py        # API settings
│       ├── dependencies.py  # Wires rag_core components into services
│       ├── api/             # /health, /api/v1/chat, /api/v1/documents
│       ├── schemas/         # HTTP request/response DTOs
│       ├── services/        # Application services delegating to rag_core
│       ├── orchestration/   # Placeholder for LangGraph / multi-step workflows
│       └── db/              # Placeholder for metadata & chat session persistence
├── frontend/       # React + TypeScript + Vite web app
├── docker/         # Separated Dockerfiles, Nginx config, and Compose files
│   ├── backend.Dockerfile
│   ├── frontend.Dockerfile
│   ├── nginx.conf
│   ├── docker-compose.yml       # Full stack (qdrant + backend + frontend)
│   └── docker-compose.dev.yml   # Infra only (qdrant)
└── data/           # Local runtime data (gitignored)
```

## Quickstart

### 1. Environment

```bash
cp .env.example .env
```

### 2. Local development (infra in Docker, apps locally)

```bash
# Start Qdrant
docker compose -f docker/docker-compose.dev.yml up -d

# Install rag_core and backend in editable mode
pip install -e ./rag_core -e "./backend[dev]"

# Run backend
uvicorn app.main:app --reload --app-dir backend/src

# Run frontend (in another terminal)
cd frontend && npm install && npm run dev
```

### 3. Full stack via Docker Compose

```bash
docker compose -f docker/docker-compose.yml up --build
```

- Frontend: `http://localhost:3000`
- Backend API: `http://localhost:8000` (`/health`, `/docs`)
- Qdrant: `http://localhost:6333`

## Tests

```bash
PYTHONPATH=rag_core/src:backend/src pytest rag_core/tests backend/tests
```
