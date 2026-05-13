from __future__ import annotations

from typing import Optional

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models import RequestStatus, Client, ClienttRequest
from app.repositories import RequestRepository, ClientRepository
from app.schemas import RequestCreate, RequestUpdate, ClientCreate, ClientUpdate


class ClientService:
    def __init__(self, db: Session) -> None:
        self.repository = ClientRepository(db)

    def list_clients(self, group_name: Optional[str] = None) -> list[Client]:
        return self.repository.list(group_name=group_name)

    def get_client(self, client_id: int) -> Client:
        client = self.repository.get(client_id)
        if client is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
        return client

    def create_client(self, client_create: ClientCreate) -> Client:
        if self.repository.get_by_email(client_create.email):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Client with this email already exists",
            )
        return self.repository.create(client_create)

    def update_client(self, client_id: int, client_update: ClientUpdate) -> Client:
        client = self.get_client(client_id)
        if client_update.email and client_update.email != client.email:
            existing_client = self.repository.get_by_email(client_update.email)
            if existing_client:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Client with this email already exists",
                )
        return self.repository.update(client, client_update)

    def delete_client(self, client_id: int) -> None:
        self.repository.delete(self.get_client(client_id))


class RequestService:
    def __init__(self, db: Session) -> None:
        self.repository = RequestRepository(db)
        self.client_repository = ClientRepository(db)

    def list_requests(
        self,
        status_filter: Optional[RequestStatus] = None,
        client_id: Optional[int] = None,
    ) -> list[ClienttRequest]:
        return self.repository.list(status=status_filter, client_id=client_id)

    def get_request(self, request_id: int) -> ClienttRequest:
        request = self.repository.get(request_id)
        if request is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Request not found")
        return request

    def create_request(self, request_create: RequestCreate) -> ClienttRequest:
        if self.client_repository.get(request_create.client_id) is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
        return self.repository.create(request_create)

    def update_request(self, request_id: int, request_update: RequestUpdate) -> ClienttRequest:
        request = self.get_request(request_id)
        return self.repository.update(request, request_update)

    def delete_request(self, request_id: int) -> None:
        self.repository.delete(self.get_request(request_id))
