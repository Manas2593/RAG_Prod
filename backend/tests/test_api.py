from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app


def test_health() -> None:
    response = TestClient(app).get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_list_documents_returns_empty_list() -> None:
    response = TestClient(app).get("/api/v1/documents")
    assert response.status_code == 200
    assert response.json() == {"documents": []}
