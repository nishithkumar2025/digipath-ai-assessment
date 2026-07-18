# Batch Tracking API

A REST API built with FastAPI for tracking diagnostic sample batches through a laboratory processing pipeline.

## Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest

---

## Setup

### Clone the repository

```bash
git clone <repository-url>
cd life-scanners-assessment/backend
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate

Windows

```bash
venv\Scripts\activate
```

Git Bash

```bash
source venv/Scripts/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run the API

```bash
uvicorn app.main:app --reload
```

API

http://127.0.0.1:8000

Swagger

http://127.0.0.1:8000/docs

---

## API Endpoints

### Create Batch

POST /batches

Creates a new diagnostic batch.

---

### Get Batch

GET /batches/{id}

Returns batch details.

---

### Update Status

PATCH /batches/{id}/status

Allowed transitions

queued → processing

processing → completed

processing → failed

Any other transition returns HTTP 400.

---

### List Batches

GET /batches

Supports

- status
- type
- pagination using skip and limit

Example

GET /batches?status=queued&type=Blood

---

## Running Tests

```bash
python -m pytest
```

---

## Design Decisions

- FastAPI chosen for high performance and automatic OpenAPI documentation.
- SQLite selected for simplicity in this assessment.
- SQLAlchemy ORM used for database abstraction.
- Pydantic used for request validation.
- Business logic separated from routes using a CRUD layer.

---

## Production Improvements

If given more time, I would:

- Use PostgreSQL instead of SQLite.
- Add JWT authentication and authorization.
- Implement structured logging.
- Add Docker support.
- Add Alembic database migrations.
- Improve pagination with metadata.
- Add CI/CD using GitHub Actions.
- Add request rate limiting.
- Improve test coverage.