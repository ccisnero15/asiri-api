from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from datetime import datetime
from enum import Enum


class ContactStatus(str, Enum):
    pending = "pending"
    read = "read"
    replied = "replied"


class ContactSubmission(BaseModel):
    id: UUID
    name: str
    email: str
    phone: Optional[str] = None
    message: str
    status: ContactStatus
    created_at: datetime


class ContactCreate(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    message: str


class ContactStatusUpdate(BaseModel):
    status: ContactStatus
