from sqlalchemy import Column, Integer, String
from .database import Base


class Batch(Base):
    __tablename__ = "batches"

    id = Column(Integer, primary_key=True, index=True)
    sample_id = Column(String, nullable=False)
    batch_type = Column(String, nullable=False)
    submitted_by = Column(String, nullable=False)

    status = Column(String, default="queued")
    result = Column(String, nullable=True)