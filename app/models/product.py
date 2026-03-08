from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from datetime import datetime


class Product(BaseModel):
    id: UUID
    name: str
    description: str
    price: str
    image_url: str
    badge: Optional[str] = None
    is_active: bool
    sort_order: int
    created_at: datetime


class ProductCreate(BaseModel):
    name: str
    description: str
    price: str
    image_url: str
    badge: Optional[str] = None
    sort_order: int = 0


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[str] = None
    image_url: Optional[str] = None
    badge: Optional[str] = None
    is_active: Optional[bool] = None
    sort_order: Optional[int] = None
