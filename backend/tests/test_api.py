from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_health_and_conversations(monkeypatch):
    monkeypatch.setattr("backend.app.db.client.admin.command", lambda *args: {"ok": 1})
    response = client.get("/health")
    assert response.status_code == 200
