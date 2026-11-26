from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker


from shopstack.core.routers import  router
from shopstack.core.settings import  settings

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:

    print("Starting lifespan")

    engine = create_async_engine(settings.get_database_url())

    app.state.engine = engine
    app.state.session_factory = async_sessionmaker(engine)

    yield

    # close db connection
    app.state.engine.dispose()

    print("Stopping lifespan")


def create_app() -> FastAPI:


    app = FastAPI(lifespan=lifespan)

    app.include_router(router)
    # app.add_middleware(middleware)

    return app


app = create_app()



@app.get("/")
async def root():
    return {"message": "Hello World"}

