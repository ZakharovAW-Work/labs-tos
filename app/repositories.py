from __future__ import annotations

from typing import Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import RequestStatus, Client, ClienttRequest
from app.schemas import RequestCreate, RequestUpdate, ClientCreate, ClientUpdate


class ClientRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list(self, group_name: Optional[str] = None) -> list[Client]:
        statement = select(Client).order_by(Client.id)
        if group_name:
            statement = statement.where(Client.group_name == group_name)
        return list(self.db.scalars(statement).all())

    def get(self, client_id: int) -> Optional[Client]:
        return self.db.get(Client, client_id)

    def get_by_email(self, email: str) -> Optional[Client]:
        statement = select(Client).where(Client.email == email)
        return self.db.scalar(statement)

    def create(self, client_create: ClientCreate) -> Client:
        client = Client(**client_create.model_dump())
        self.db.add(client)
        self.db.commit()
        self.db.refresh(client)
        return client

    def update(self, client: Client, client_update: ClientUpdate) -> Client:
        for field, value in client_update.model_dump(exclude_unset=True).items():
            setattr(client, field, value)
        self.db.commit()
        self.db.refresh(client)
        return client

    def delete(self, client: Client) -> None:
        self.db.delete(client)
        self.db.commit()


class RequestRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list(
        self,
        status: Optional[RequestStatus] = None,
        client_id: Optional[int] = None,
    ) -> list[ClienttRequest]:
        statement = select(ClienttRequest).order_by(ClienttRequest.id)
        if status:
            statement = statement.where(ClienttRequest.status == status)
        if client_id:
            statement = statement.where(ClienttRequest.client_id == client_id)
        return list(self.db.scalars(statement).all())

    def get(self, request_id: int) -> Optional[ClienttRequest]:
        return self.db.get(ClienttRequest, request_id)

    def create(self, request_create: RequestCreate) -> ClienttRequest:
        request = ClienttRequest(**request_create.model_dump())
        self.db.add(request)
        self.db.commit()
        self.db.refresh(request)
        return request

    def update(self, request: ClienttRequest, request_update: RequestUpdate) -> ClienttRequest:
        for field, value in request_update.model_dump(exclude_unset=True).items():
            setattr(request, field, value)
        self.db.commit()
        self.db.refresh(request)
        return request

    def delete(self, request: ClienttRequest) -> None:
        self.db.delete(request)
        self.db.commit()
