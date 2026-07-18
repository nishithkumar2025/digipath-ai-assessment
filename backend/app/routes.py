from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from . import crud, schemas
from .database import get_db

router = APIRouter()


@router.post("/batches", response_model=schemas.BatchResponse, status_code=201)
def create_batch(batch: schemas.BatchCreate, db: Session = Depends(get_db)):
    return crud.create_batch(db, batch)


@router.get("/batches/{batch_id}", response_model=schemas.BatchResponse)
def get_batch(batch_id: int, db: Session = Depends(get_db)):
    batch = crud.get_batch(db, batch_id)

    if not batch:
        raise HTTPException(status_code=404, detail="Batch not found")

    return batch


@router.patch("/batches/{batch_id}/status", response_model=schemas.BatchResponse)
def update_status(
    batch_id: int,
    payload: schemas.BatchStatusUpdate,
    db: Session = Depends(get_db),
):
    try:
        batch = crud.update_batch_status(db, batch_id, payload.status)

        if batch is None:
            raise HTTPException(status_code=404, detail="Batch not found")

        return batch

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/batches", response_model=list[schemas.BatchResponse])
def list_batches(
    status: Optional[str] = None,
    type: Optional[str] = None,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
):
    return crud.list_batches(
        db,
        status=status,
        batch_type=type,
        skip=skip,
        limit=limit,
    )