# RAG Prod

A minimal starter layout for learning and building a modular RAG app step by step.

## Structure

```text
rag_prod/
├── rag_core/          # Core RAG modules (we build these one by one)
│   ├── ingestion/     # Loading & chunking documents
│   ├── vector_store/  # Embeddings & vector DB (Qdrant)
│   ├── retrieval/     # Finding relevant chunks for a query
│   └── generation/    # Prompting & LLM answers
├── backend/           # FastAPI server that connects everything
│   ├── main.py
│   ├── config.py
│   └── requirements.txt
├── frontend/          # React UI (to be initialized later)
├── docker/            # Docker config (starts with just Qdrant)
│   └── docker-compose.yml
└── data/              # Local sample documents (gitignored)
```

## Build Order

1. `rag_core/ingestion/` — load and chunk a sample document
2. `rag_core/vector_store/` — embed chunks and store them in Qdrant
3. `rag_core/retrieval/` — embed a query and fetch top matching chunks
4. `rag_core/generation/` — pass retrieved chunks to an LLM to answer
5. `backend/` — expose upload & chat endpoints in FastAPI
6. `frontend/` — initialize a React app and connect it to FastAPI
7. `docker/` — add Dockerfiles when ready to containerize

## Quickstart

```bash
cp .env.example .env

# Start Qdrant
docker compose -f docker/docker-compose.yml up -d

# Run backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
