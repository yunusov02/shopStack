import uuid

from sqlalchemy import Sequence, select
from sqlalchemy.ext.asyncio import AsyncSession

from shopstack.modules.catalog.models import BarCode, Product



class ProductRepository:

    def __init__(self, session: AsyncSession) -> None:
        self.session = session


    async def get_by_barcode(self, tenant_id: uuid.UUID, code: str) -> Product | None:

        stmt = select(Product).join(BarCode).where(BarCode.tenant_id == tenant_id, BarCode.code == code)

        return await self.session.scalars(stmt)
