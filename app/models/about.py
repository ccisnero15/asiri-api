from pydantic import BaseModel
from uuid import UUID


class AboutStat(BaseModel):
    id: UUID
    value: str
    label: str
    sort_order: int


class AboutStatUpdate(BaseModel):
    value: str
    label: str


class AboutValue(BaseModel):
    id: UUID
    icon: str
    title: str
    description: str
    sort_order: int


class AboutValueUpdate(BaseModel):
    icon: str
    title: str
    description: str
