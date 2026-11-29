import datetime
import uuid

from sqlalchemy import DateTime
from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped
from sqlalchemy import func


class Base(DeclarativeBase):

    type_annotation_map = {
        datetime.datetime: DateTime(timezone=True),
    }

class BaseModel(Base):

    __abstract__ = True

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    created_at: Mapped[datetime.datetime] = mapped_column(
        server_default=func.now(), nullable=False
    )
    # updated_at: Mapped[datetime.datetime] = mapped_column(
    #     server_default=func.now(), onupdate=func.now(), nullable=False
    # )

    # deleted_at: Mapped[datetime.datetime] = mapped_column(
    #     nullable=True
    # )

