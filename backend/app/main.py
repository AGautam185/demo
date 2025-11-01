"""FastAPI application exposing a simple CRUD API backed by MySQL."""

from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from . import crud, models, schemas  # noqa: F401 (imported for side effects)
from .database import Base, engine, get_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create database tables on startup."""

    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Angular + FastAPI + MySQL Demo", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["health"])
def get_health() -> dict[str, str]:
    """Simple health check endpoint."""

    return {"status": "ok"}


@app.get("/items", response_model=list[schemas.ItemRead], tags=["items"])
def read_items(db: Session = Depends(get_db)):
    """Return all items."""

    return crud.list_items(db)


@app.post(
    "/items",
    response_model=schemas.ItemRead,
    status_code=status.HTTP_201_CREATED,
    tags=["items"],
)
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    """Insert a new item into the database."""

    if not item.name.strip():
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Item name must not be empty.",
        )

    return crud.create_item(db, item)

