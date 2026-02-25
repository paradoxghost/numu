from fastapi.testclient import TestClient

from app.main import app


def test_health_smoke() -> None:
    client = TestClient(app)
    resp = client.get("/api/health")
    assert resp.status_code == 200
    assert resp.json().get("success") is True
