
import uuid

from sqlalchemy import Sequence
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from shopstack.modules.catalog.models import Product
from shopstack.modules.sales.models import Sale, SaleLine

class SalesRepository:

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def add(self, sale_id: uuid.UUID, product: Product) -> Sale:


        sale = await self.session.get(Sale, sale_id)
        sale.lines.append(SaleLine(product=product))

        await self.session.flush()
        return sale


    async def get(self, sale_id: uuid.UUID) -> Sale | None:

        stmt = (
            select(Sale)
            .where(Sale.id == sale_id)
            .options(selectinload(Sale.lines))
        )
        
        return await self.session.scalar(stmt)

    