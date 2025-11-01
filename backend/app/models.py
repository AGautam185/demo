"""SQLAlchemy models used by the application."""

from __future__ import annotations

from sqlalchemy import Column, Integer, String, Text

from .database import Base


class Item(Base):
    """Simple inventory item stored in MySQL."""

    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

