from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.models import RequestStatus


class ClientBase(BaseModel):
    first_name: str = Field(min_length=1, max_length=80)
    last_name: str = Field(min_length=1, max_length=80)
    email: EmailStr
    group_name: str = Field(min_length=2, max_length=40)


class ClientCreate(ClientBase):
    pass


class ClientUpdate(BaseModel):
    first_name: Optional[str] = Field(default=None, min_length=1, max_length=80)
    last_name: Optional[str] = Field(default=None, min_length=1, max_length=80)
    email: Optional[EmailStr] = None
    group_name: Optional[str] = Field(default=None, min_length=2, max_length=40)


class ClientRead(ClientBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime


class RequestBase(BaseModel):
    title: str = Field(min_length=3, max_length=120)
    description: str = Field(min_length=5)


class RequestCreate(RequestBase):
    client_id: int = Field(gt=0)


class RequestUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=120)
    description: Optional[str] = Field(default=None, min_length=5)
    status: Optional[RequestStatus] = None


class RequestRead(RequestBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: RequestStatus
    client_id: int
    created_at: datetime
    updated_at: datetime
