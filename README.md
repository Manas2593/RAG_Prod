# RAG Backend

Initial FastAPI backend scaffold for a document-grounded chatbot.

## Local setup

Copy `.env.example` to `.env`, start Qdrant with `docker compose up -d qdrant`, then run `uvicorn app.main:app --reload`.
