from types import TracebackType
from typing import Type

from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession

class UnitOfWork:

    def __init__(self, session_factory: async_sessionmaker[AsyncSession]) -> None:
        self.session_factory = session_factory

    async def __aenter__(self) -> "UnitOfWork":

        self.session = self.session_factory()

        # self.products = ProductRepository(self.session)
        # self.sales = SalesRepository(self.session)

        return self


    async def __aexit__(self, exc_type: Type[BaseException], exc_val: BaseException, exc_tb: TracebackType) -> None:

        await self.session.rollback()
        await self.session.close()


    async def commit(self) -> None:
        await self.session.commit()