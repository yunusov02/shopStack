
from datetime import datetime
from decimal import Decimal
import uuid

from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import Sequence

from shopstack.modules.sales.models import SaleStatus


class SaleLineAdd(BaseModel):
    barcode: str = Field(min_length=1, max_length=64)
    quantity: Decimal = Field(default=1, gt=0)

class SaleLineRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    product_id: uuid.UUID
    name_snapshot: str
    unit_price: Decimal
    quantity: Decimal
    line_total: Decimal

class SaleRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    status: SaleStatus
    total: Decimal
    created_at: datetime
    completed_at: datetime | None
    lines: list[SaleLineRead]


