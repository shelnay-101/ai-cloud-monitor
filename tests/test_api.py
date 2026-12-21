from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200


def test_health():
    response = client.get("/health")

    assert response.status_code == 200


def test_dashboard():
    response = client.get("/dashboard")

    assert response.status_code == 200

    assert "AI Cloud Infrastructure Monitor" in response.text