from __future__ import annotations

from typing import Optional

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import RequestStatus
from app.schemas import RequestCreate, RequestRead, RequestUpdate
from app.services import RequestService


router = APIRouter(prefix="/requests", tags=["requests"])


def get_request_service(db: Session = Depends(get_db)) -> RequestService:
    return RequestService(db)


@router.get("", response_model=list[RequestRead])
def list_requests(
    status_filter: Optional[RequestStatus] = None,
    client_id: Optional[int] = None,
    service: RequestService = Depends(get_request_service),
) -> list[RequestRead]:
    return service.list_requests(status_filter=status_filter, client_id=client_id)


@router.post("", response_model=RequestRead, status_code=status.HTTP_201_CREATED)
def create_request(
    request_create: RequestCreate,
    service: RequestService = Depends(get_request_service),
) -> RequestRead:
    return service.create_request(request_create)


@router.get("/{request_id}", response_model=RequestRead)
def get_request(
    request_id: int,
    service: RequestService = Depends(get_request_service),
) -> RequestRead:
    return service.get_request(request_id)


@router.patch("/{request_id}", response_model=RequestRead)
def update_request(
    request_id: int,
    request_update: RequestUpdate,
    service: RequestService = Depends(get_request_service),
) -> RequestRead:
    return service.update_request(request_id, request_update)


@router.delete("/{request_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_request(
    request_id: int,
    service: RequestService = Depends(get_request_service),
) -> Response:
    service.delete_request(request_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
