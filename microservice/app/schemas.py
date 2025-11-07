import uuid
from typing import List, Optional

from pydantic import BaseModel, ConfigDict

from app.enums import OfferEnum


class OfferSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    uuid: uuid.UUID
    id: int
    url: Optional[str]
    is_active: bool
    name: OfferEnum
    sum_to: Optional[str]
    term_to: Optional[int]
    percent_rate: Optional[int]


class OfferWallOfferSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    offer: OfferSchema


class OfferWallPopupOfferSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    offer: OfferSchema


class OfferWallSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    token: uuid.UUID
    name: Optional[str]
    url: Optional[str]
    description: Optional[str]
    offer_assignments: List[OfferWallOfferSchema]
    popup_assignments: List[OfferWallPopupOfferSchema]


class OfferNamesSchema(BaseModel):
    offer_names: List[str]
