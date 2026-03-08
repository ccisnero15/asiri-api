from pydantic import BaseModel
from typing import Optional
from uuid import UUID


class BusinessInfo(BaseModel):
    id: UUID
    phone: str
    whatsapp_number: str
    email: str
    address: str
    schedule: str
    instagram_url: Optional[str] = None
    facebook_url: Optional[str] = None
    hero_badge: str
    hero_headline: str
    hero_headline_highlight: str
    hero_subtitle: str


class BusinessInfoUpdate(BaseModel):
    phone: Optional[str] = None
    whatsapp_number: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    schedule: Optional[str] = None
    instagram_url: Optional[str] = None
    facebook_url: Optional[str] = None
    hero_badge: Optional[str] = None
    hero_headline: Optional[str] = None
    hero_headline_highlight: Optional[str] = None
    hero_subtitle: Optional[str] = None
