from fastapi.testclient import TestClient


def create_client_payload(email: str = "ivan.petrov@example.com") -> dict[str, str]:
    return {
        "first_name": "Ivan",
        "last_name": "Petrov",
        "email": email,
        "group_name": "IVT-463",
    }


def test_create_client_success(client: TestClient) -> None:
    response = client.post("/clients", json=create_client_payload())

    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["email"] == "ivan.petrov@example.com"
    assert data["group_name"] == "IVT-463"


def test_create_client_with_duplicate_email_returns_conflict(client: TestClient) -> None:
    client.post("/clients", json=create_client_payload())

    response = client.post("/clients", json=create_client_payload())

    assert response.status_code == 409
    assert response.json()["detail"] == "Client with this email already exists"


def test_list_clients_can_filter_by_group(client: TestClient) -> None:
    client.post("/clients", json=create_client_payload("ivan.petrov@example.com"))
    client.post(
        "/clients",
        json={
            "first_name": "Anna",
            "last_name": "Sidorova",
            "email": "anna.sidorova@example.com",
            "group_name": "PI-101",
        },
    )

    response = client.get("/clients", params={"group_name": "PI-101"})

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["email"] == "anna.sidorova@example.com"


def test_update_client_success(client: TestClient) -> None:
    create_response = client.post("/clients", json=create_client_payload())
    client_id = create_response.json()["id"]

    response = client.patch(f"/clients/{client_id}", json={"group_name": "IVT-464"})

    assert response.status_code == 200
    assert response.json()["group_name"] == "IVT-464"


def test_delete_client_success(client: TestClient) -> None:
    create_response = client.post("/clients", json=create_client_payload())
    client_id = create_response.json()["id"]

    delete_response = client.delete(f"/clients/{client_id}")
    get_response = client.get(f"/clients/{client_id}")

    assert delete_response.status_code == 204
    assert get_response.status_code == 404


def test_create_client_validation_error(client: TestClient) -> None:
    response = client.post(
        "/clients",
        json={
            "first_name": "",
            "last_name": "Petrov",
            "email": "wrong-email",
            "group_name": "A",
        },
    )

    assert response.status_code == 422
