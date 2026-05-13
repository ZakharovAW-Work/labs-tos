from fastapi.testclient import TestClient


def test_health_returns_ok(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_index_returns_frontend(client: TestClient) -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "Учёт клиентов и заявок" in response.text
