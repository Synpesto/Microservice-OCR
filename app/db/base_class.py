import uuid
from datetime import datetime

from odmantic import Model, Field

Base = Model


class BaseModel(Base):
    doc_id: uuid.UUID = Field(default_factory=uuid.uuid4)
    create_at: datetime
    updated_at: datetime
