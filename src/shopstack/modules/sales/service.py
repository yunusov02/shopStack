# SaleService.add_line: barcode → product (404 if missing), snapshot name and price, recompute the total in Decimal.
# SaleService.complete: only draft, at least one line; set completed_at.



import uuid

from sqlalchemy import select
from sqlalchemy.orm import selectinload

from shopstack.modules.catalog.models import BarCode, Product
from shopstack.modules.catalog.repository import ProductRepository
from shopstack.modules.sales.repository import SaleRepository


class SaleService:

    def __init__(self, session):

        self.session = session

        self.products = ProductRepository(self.session)
        self.sales = SaleRepository(self.session)


    async def add_line(self, sale_id: uuid.UUID, barcode_id: uuid.UUID) -> None:

        """

        barcode_id

        select
            products.id
        from product
        join barcodes on barcodes.id = products.barcode_id
        where barcodes.id = $1
        
        """

        stmt = (
            select(Product)
            .join(BarCode, BarCode.product_id == Product.id)
            .where(barcode_id == BarCode.id)
        )

        product = await self.session.scalar(stmt)

        if product is None:
            raise ValueError(f"Product with barcode {barcode_id} not found.")

        await self.sales.add(sale_id: uuid.UUID, product: Product)
