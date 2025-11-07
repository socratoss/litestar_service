import uuid
from typing import Any, Optional

from sqlalchemy import orm, select, text
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import (OfferWall, OfferWallOffer,
                                     OfferWallPopupOffer)


class OfferWallRepository:
    """Handles data access logic for OfferWalls"""
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def _get(self, field: str, value: Any) -> Optional[OfferWall]:
        """
        Internal fetch method using 'selectinload' to prevent N+1 queries.
        """

        stmt = (
            select(OfferWall)
            .where(text(f"{field} = :value"))
            .params(value=value)
            .options(
                orm.selectinload(OfferWall.offer_assignments).selectinload(OfferWallOffer.offer),
                orm.selectinload(OfferWall.popup_assignments).selectinload(OfferWallPopupOffer.offer),
            )
        )

        result = await self.session.execute(stmt)
        return result.scalars().one_or_none()

    async def get_by_token(self, token: uuid.UUID) -> Optional[OfferWall]:
        """Retrieve an OfferWall by its token"""
        return await self._get("token", token)

    async def get_by_url(self, url: str) -> Optional[OfferWall]:
        """Retrieve an OfferWall by its URL"""
        return await self._get("url", url)


async def provide_offerwall_repository(db_session: AsyncSession) -> OfferWallRepository:
    return OfferWallRepository(session=db_session)
