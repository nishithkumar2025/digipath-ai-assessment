from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class BatchStatus(str, Enum):
    queued = "queued"
    processing = "processing"
    completed = "completed"
    failed = "failed"


class BatchCreate(BaseModel):
    sample_id: str = Field(..., min_length=1, max_length=100)
    batch_type: str = Field(..., min_length=1, max_length=100)
    submitted_by: str = Field(..., min_length=1, max_length=100)


class BatchStatusUpdate(BaseModel):
    status: BatchStatus


class BatchResponse(BaseModel):
    id: int
    sample_id: str
    batch_type: str
    submitted_by: str
    status: BatchStatus
    result: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)