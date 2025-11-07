import uuid

from litestar import Controller, get
from litestar.di import Provide
from litestar.exceptions import NotFoundException

from app.enums import OfferEnum
from app.repositories import (OfferWallRepository,
                                           provide_offerwall_repository)
from app.schemas import OfferNamesSchema, OfferWallSchema


class OfferWallController(Controller):
    path = "/offerwalls"
    dependencies = {"repository": Provide(provide_offerwall_repository)}

    @get(
        path="/{token:uuid}",
        summary="Retrieve OfferWall by Token",
        description="Details of the offer wall, including assigned offers sorted by order."
    )
    async def retrieve_offerwall_by_token(
        self, repository: OfferWallRepository, token: uuid.UUID
    ) -> OfferWallSchema:
        offer_wall = await repository.get_by_token(token)
        if not offer_wall:
            raise NotFoundException(f"OfferWall with token {token} not found.")

        return OfferWallSchema.model_validate(offer_wall)

    @get(
        path="/by_url/{url:path}",
        summary="Retrieve OfferWall by URL",
        description="Same as above, filtered by URL."
    )
    async def retrieve_offerwall_by_url(
        self, repository: OfferWallRepository, url: str
    ) -> OfferWallSchema:
        offer_wall = await repository.get_by_url(url)
        if not offer_wall:
            raise NotFoundException(f"OfferWall with url {url} not found.")

        return OfferWallSchema.model_validate(offer_wall)

    @get(
        path="/get_offer_names",
        summary="Get Offer Names",
        description="List of available offer names from offerchoices."
    )
    async def get_offer_names(self) -> OfferNamesSchema:
        offer_names = [choice.value for choice in OfferEnum]
        return OfferNamesSchema(offer_names=offer_names)
