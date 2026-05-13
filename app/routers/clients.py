from __future__ import annotations

from typing import Optional

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import ClientCreate, ClientRead, ClientUpdate
from app.services import ClientService


router = APIRouter(prefix="/clients", tags=["clients"])


def get_client_service(db: Session = Depends(get_db)) -> ClientService:
    return ClientService(db)


@router.get("", response_model=list[ClientRead])
def list_client(
    group_name: Optional[str] = None,
    service: ClientService = Depends(get_client_service),
) -> list[ClientRead]:
    return service.list_clients(group_name=group_name)


@router.post("", response_model=ClientRead, status_code=status.HTTP_201_CREATED)
def create_client(
    client_create: ClientCreate,
    service: ClientService = Depends(get_client_service),
) -> ClientRead:
    return service.create_client(client_create)


@router.get("/{client_id}", response_model=ClientRead)
def get_client(
    client_id: int,
    service: ClientService = Depends(get_client_service),
) -> ClientRead:
    return service.get_client(client_id)


@router.patch("/{client_id}", response_model=ClientRead)
def update_client(
    client_id: int,
    client_update: ClientUpdate,
    service: ClientService = Depends(get_client_service),
) -> ClientRead:
    return service.update_client(client_id, client_update)


@router.delete("/{client_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_client(
    client_id: int,
    service: ClientService = Depends(get_client_service),
) -> Response:
    service.delete_client(client_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
