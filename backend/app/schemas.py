"""Pydantic schemas for request and response bodies."""

from __future__ import annotations

from pydantic import BaseModel


class ItemBase(BaseModel):
    name: str
    description: str | None = None


class ItemCreate(ItemBase):
    """Schema used when creating a new item."""


class ItemRead(ItemBase):
    """Schema returned to API clients."""

    id: int

    class Config:
        orm_mode = True

