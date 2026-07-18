from sqlalchemy.orm import Session

from . import models, schemas

VALID_TRANSITIONS = {
    schemas.BatchStatus.queued: [schemas.BatchStatus.processing],
    schemas.BatchStatus.processing: [
        schemas.BatchStatus.completed,
        schemas.BatchStatus.failed,
    ],
    schemas.BatchStatus.completed: [],
    schemas.BatchStatus.failed: [],
}


def create_batch(db: Session, batch: schemas.BatchCreate):
    batch_db = models.Batch(
        sample_id=batch.sample_id,
        batch_type=batch.batch_type,
        submitted_by=batch.submitted_by,
        status=schemas.BatchStatus.queued.value,
    )

    db.add(batch_db)
    db.commit()
    db.refresh(batch_db)

    return batch_db


def get_batch(db: Session, batch_id: int):
    return db.query(models.Batch).filter(models.Batch.id == batch_id).first()


def update_batch_status(
    db: Session,
    batch_id: int,
    status: schemas.BatchStatus,
):
    batch = get_batch(db, batch_id)

    if batch is None:
        return None

    current_status = schemas.BatchStatus(batch.status)

    if status not in VALID_TRANSITIONS[current_status]:

        allowed = [
            s.value for s in VALID_TRANSITIONS[current_status]
        ]

        if allowed:
            allowed_text = ", ".join(allowed)
        else:
            allowed_text = "none"

        raise ValueError(
            f"Cannot change status from "
            f"'{current_status.value}' to "
            f"'{status.value}'. "
            f"Allowed transitions: {allowed_text}."
        )

    batch.status = status.value

    db.commit()
    db.refresh(batch)

    return batch


def list_batches(
    db: Session,
    status=None,
    batch_type=None,
    skip=0,
    limit=10,
):
    query = db.query(models.Batch)

    if status:
        query = query.filter(models.Batch.status == status)

    if batch_type:
        query = query.filter(models.Batch.batch_type == batch_type)

    return query.offset(skip).limit(limit).all()