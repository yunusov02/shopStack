from types import TracebackType
from typing import Annotated, AsyncIterator, Type

from fastapi import Depends
from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession


from shopstack.db.main import get_session_factory

from shopstack.modules.catalog.repository import ProductRepository
from shopstack.modules.sales.repository import SalesRepository

class UnitOfWork:

    def __init__(self, session_factory: async_sessionmaker[AsyncSession]) -> None:
        self.session_factory = session_factory

    async def __aenter__(self) -> "UnitOfWork":

        self.session = self.session_factory()

        self.products = ProductRepository(self.session)
        self.sales = SalesRepository(self.session)

        return self


    async def __aexit__(
        self, 
        exc_type: Type[BaseException] | None, 
        exc_val: BaseException | None, 
        exc_tb: TracebackType | None
    ) -> None:

        if self.session is not None:
            await self.session.rollback()
        await self.session.close()

        self.session = None

    async def commit(self) -> None:

        if self.session is None:
            raise RuntimeError("UnitOfWork is not initialized")

        await self.session.commit()

    async def rollback(self) -> None:

        if self.session is None:
            raise RuntimeError("UnitOfWork is not initialized")

        await self.session.rollback()






async def get_uow(
    session_factory: Annotated[async_sessionmaker[AsyncSession], Depends(get_session_factory)],
) -> AsyncIterator[UnitOfWork]:
    async with UnitOfWork(session_factory) as uow:
        yield uow