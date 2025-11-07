import logging
import typing
from contextlib import asynccontextmanager

from litestar import Litestar, Request
from sqlalchemy.ext import asyncio as sa

from app.settings import settings

logger = logging.getLogger(__name__)


@asynccontextmanager
async def create_sa_engine(app: Litestar) -> typing.AsyncIterator[None]:
    """Lifespan manager: Creates engine on startup and disposes on shutdown."""
    logger.info("Initializing SQLAlchemy engine")
    engine = sa.create_async_engine(
        url=settings.db_dsn,
        echo=settings.service_debug,
        echo_pool=settings.service_debug,
        pool_size=settings.db_pool_size,
        pool_pre_ping=settings.db_pool_pre_ping,
        max_overflow=settings.db_max_overflow,
    )
    app.state.engine = engine
    logger.info("SQLAlchemy engine has been initialized")
    try:
        yield
    finally:
        await engine.dispose()
        logger.info("SQLAlchemy engine has been cleaned up")


class CustomAsyncSession(sa.AsyncSession):
    async def close(self) -> None:
        if isinstance(self.bind, sa.AsyncConnection):
            return self.expunge_all()

        return await super().close()


async def create_session(request: Request) -> typing.AsyncIterator[sa.AsyncSession]:
    """Dependency provider: Gets engine from state, creates/yields/closes session."""
    engine: sa.AsyncEngine = request.app.state.engine  # Get engine from state
    async with CustomAsyncSession(engine, expire_on_commit=False, autoflush=False) as session:
        logger.debug("DB session created")
        yield session
        logger.debug("DB session closed")
