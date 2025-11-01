# Angular + FastAPI + MySQL Demo

A minimal full-stack example featuring an Angular frontend, a FastAPI backend, and a MySQL database. Everything can be run locally via Docker Compose.

## Prerequisites

- Docker and Docker Compose (v2+)
- Node.js 18+ (optional – only required for running the Angular dev server outside Docker)

## Project structure

- `frontend/` – Angular 17 standalone app calling the backend REST API
- `backend/` – FastAPI application with SQLAlchemy models
- `mysql/init.sql` – Bootstrap script for schema + seed data
- `docker-compose.yml` – Orchestrates the three services

## Running with Docker Compose

```bash
docker compose up --build
```

Once the images finish building:

- Angular UI: http://localhost:4200
- FastAPI docs: http://localhost:8000/docs
- MySQL: localhost:3306 (`demo_user` / `demo_pass`, database `demo_db`)

The frontend container rewrites `assets/env.js` at runtime so `window.BACKEND_URL` points at the backend service. Override `BACKEND_URL` in `docker-compose.yml` if you expose the backend elsewhere.

## Local development (optional)

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Set the environment variables `MYSQL_HOST`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DATABASE`, and `MYSQL_PORT` appropriately (defaults match the Docker Compose service).

### Frontend

```bash
cd frontend
npm install
npm start
```

Update `src/assets/env.js` with the backend URL you want to target during local development.

## Database migrations

This demo uses `Base.metadata.create_all` on startup for simplicity. For production applications, consider Alembic migrations instead.

