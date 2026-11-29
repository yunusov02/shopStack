import uuid
from decimal import Decimal

from sqlalchemy import CheckConstraint, ForeignKey, Numeric, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from shopstack.db.base import BaseModel


class Product(BaseModel):

    __tablename__ = "products"

    __table_args__ = (
        CheckConstraint("price >= 0", name="chk_price_positive"),
    )

    tenant_id: Mapped[uuid.UUID] = mapped_column("tenant_id")
    name: Mapped[str] = mapped_column("name")
    price: Mapped[Decimal] = mapped_column(Numeric(14, 2))




class BarCode(BaseModel):

    __tablename__ = "barcodes"

    __table_args__ = (
        UniqueConstraint("tenant_id", "code", name="uc_tenant_id_code"),
    )

    tenant_id: Mapped[uuid.UUID] = mapped_column("tenant_id")
    product_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("products.id"))
    code: Mapped[str] = mapped_column("code")


