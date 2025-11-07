import logging

from litestar import Litestar
from litestar.di import Provide

from app.api.offer_walls import OfferWallController
from app.resources.db import create_sa_engine, create_session
from app.settings import settings

logger = logging.getLogger(__name__)


def build_app() -> Litestar:
    """
    This function is called by Granian.
    It builds and returns the Litestar application.
    """
    logger.info("Building Litestar application...")
    app = Litestar(
        route_handlers=[OfferWallController],
        lifespan=[create_sa_engine],
        dependencies={"db_session": Provide(create_session)},
        debug=settings.service_debug,
    )
    logger.info("Litestar application built.")
    return app

application = build_app()
