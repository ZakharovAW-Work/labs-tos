from fastapi.testclient import TestClient


def create_client(client: TestClient) -> int:
    response = client.post(
        "/clients",
        json={
            "first_name": "Ivan",
            "last_name": "Petrov",
            "email": "ivan.petrov@example.com",
            "group_name": "IVT-463",
        },
    )
    return int(response.json()["id"])


def create_request_payload(client_id: int) -> dict[str, object]:
    return {
        "title": "Academic certificate",
        "description": "Prepare an academic certificate for the client.",
        "client_id": client_id,
    }


def test_create_request_success(client: TestClient) -> None:
    client_id = create_client(client)

    response = client.post("/requests", json=create_request_payload(client_id))

    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["client_id"] == client_id
    assert data["status"] == "new"


def test_create_request_for_unknown_client_returns_not_found(client: TestClient) -> None:
    response = client.post("/requests", json=create_request_payload(999))

    assert response.status_code == 404
    assert response.json()["detail"] == "Client not found"


def test_list_requests_can_filter_by_status(client: TestClient) -> None:
    client_id = create_client(client)
    first_response = client.post("/requests", json=create_request_payload(client_id))
    second_response = client.post(
        "/requests",
        json={
            "title": "Dormitory place",
            "description": "Register client request for a dormitory place.",
            "client_id": client_id,
        },
    )
    client.patch(f"/requests/{second_response.json()['id']}", json={"status": "approved"})

    response = client.get("/requests", params={"status_filter": "approved"})

    assert first_response.status_code == 201
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == "Dormitory place"
    assert data[0]["status"] == "approved"


def test_update_request_success(client: TestClient) -> None:
    client_id = create_client(client)
    create_response = client.post("/requests", json=create_request_payload(client_id))
    request_id = create_response.json()["id"]

    response = client.patch(
        f"/requests/{request_id}",
        json={"status": "in_progress", "description": "Certificate is being prepared."},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "in_progress"
    assert response.json()["description"] == "Certificate is being prepared."


def test_delete_request_success(client: TestClient) -> None:
    client_id = create_client(client)
    create_response = client.post("/requests", json=create_request_payload(client_id))
    request_id = create_response.json()["id"]

    delete_response = client.delete(f"/requests/{request_id}")
    get_response = client.get(f"/requests/{request_id}")

    assert delete_response.status_code == 204
    assert get_response.status_code == 404


def test_request_validation_error(client: TestClient) -> None:
    response = client.post(
        "/requests",
        json={"title": "No", "description": "Bad", "client_id": 0},
    )

    assert response.status_code == 422
