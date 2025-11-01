"""CRUD helpers for the application."""

from __future__ import annotations

from sqlalchemy.orm import Session

from . import models, schemas


def list_items(db: Session) -> list[models.Item]:
    """Return all items sorted alphabetically."""

    return db.query(models.Item).order_by(models.Item.name.asc()).all()


def create_item(db: Session, item: schemas.ItemCreate) -> models.Item:
    """Create a new item in the database."""

    db_item = models.Item(name=item.name, description=item.description)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

