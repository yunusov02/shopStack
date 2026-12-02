import random
import uuid

from faker import Faker
import asyncio
from sqlalchemy.ext.asyncio import AsyncSession

from shopstack.db.main import async_session
from shopstack.modules.catalog.models import BarCode, Product


faker = Faker()


SEED_PRODUCT_COUNT = 20

async def seed_products(session: AsyncSession) -> None:

    tenant_id: uuid.UUID = uuid.uuid4()
    location_id: uuid.UUID = uuid.uuid4()

    async with session as s:

        for _ in range(SEED_PRODUCT_COUNT):

            product = Product(
                tenant_id=tenant_id,
                name=faker.unique.word().title(),
                price=faker.pydecimal(left_digits=2, right_digits=2, positive=True),
            )

            s.add(product)
            await s.flush()

            for _ in range(random.randint(1, 5)):

                BarCode_data = [
                    BarCode(
                        tenant_id=tenant_id,
                        product_id=product.id,
                        code=faker.ean13(),
                    )
                    for _ in range(random.randint(1, 3))
                ]

                s.add_all(BarCode_data)

        await s.commit()



async def main():

    async with async_session() as session:
        await seed_products(session)

    await session.close()


if __name__ == "__main__":
    asyncio.run(main())

