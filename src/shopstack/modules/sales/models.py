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
    tenant_id: Mapped[uuid.UUID] = mapped_column("tenant_id")
    location_id: Mapped[uuid.UUID] = mapped_column("location_id")
    status: Mapped[str] = mapped_column(default=SaleStatus.DRAFT.value)

    total: Mapped[Numeric] = mapped_column(
        Numeric(14, 2), 
        CheckConstraint("total >= 0", name="chk_total_positive")
    )
    
    completed_at: Mapped[datetime.datetime] = mapped_column("completed_at")



class SaleLine(BaseModel):

    __tablename__ = "sale_line"

    sale_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("sales.id"))
    product_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("products.id"))
    name_snapshot: Mapped[str] = mapped_column("name_snapshot")
    
    unit_price: Mapped[Numeric] = mapped_column(
        Numeric(14, 2), 
        CheckConstraint("unit_price >= 0", name="chk_unit_price_positive")
    )
    quantity: Mapped[Numeric] = mapped_column(
        Numeric(14, 2), 
        CheckConstraint("quantity >= 0", name="chk_quantity_positive")
    )
    line_total: Mapped[Numeric] = mapped_column(
        Numeric(14, 2), 
        CheckConstraint("line_total >= 0", name="chk_line_total_positive")
    )
