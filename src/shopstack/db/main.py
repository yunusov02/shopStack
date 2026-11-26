
from typing import Annotated, AsyncIterator

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker

from shopstack.core.settings import settings


engine = create_async_engine(
    settings.get_database_url(),
    echo=True
)


async_session = async_sessionmaker(
    engine, 
    expire_on_commit=False
)


async def get_session() -> AsyncIterator[AsyncSession]:
    async with async_session() as session:
        yield session



def get_session_factory() -> async_sessionmaker[AsyncSession]:
    return async_session


SessionDep = Annotated[async_sessionmaker[AsyncSession], Depends(get_session)]

