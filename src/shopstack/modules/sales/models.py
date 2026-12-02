from decimal import Decimal
from enum import StrEnum
import uuid
import datetime

from sqlalchemy import CheckConstraint, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column

from shopstack.db.base import BaseModel




class SaleStatus(StrEnum):
    DRAFT = 'draft'
    COMPLETED = 'completed'


class Sale(BaseModel):

    __tablename__ = 'sales'

    __table_args__ = (
        CheckConstraint("total >= 0", name="chk_total_positive"),
    )

    tenant_id: Mapped[uuid.UUID] = mapped_column("tenant_id")
    location_id: Mapped[uuid.UUID] = mapped_column("location_id")
    status: Mapped[str] = mapped_column(default=SaleStatus.DRAFT.value)

    total: Mapped[Decimal] = mapped_column(Numeric(14, 2), default=Decimal("0.00"))
    
    completed_at: Mapped[datetime.datetime | None] = mapped_column("completed_at", default=None)



class SaleLine(BaseModel):

    __tablename__ = "sale_lines"

    __table_args__ = (
        CheckConstraint("unit_price >= 0", name="chk_unit_price_positive"),
        CheckConstraint("quantity >= 0", name="chk_quantity_positive"),
        CheckConstraint("line_total >= 0", name="chk_line_total_positive"),
    )

    sale_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("sales.id"))
    product_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("products.id"))
    name_snapshot: Mapped[str] = mapped_column("name_snapshot")
    
    unit_price: Mapped[Decimal] = mapped_column(Numeric(14, 2))
    quantity: Mapped[Decimal] = mapped_column(Numeric(12, 3))
    line_total: Mapped[Decimal] = mapped_column(Numeric(14, 2))


