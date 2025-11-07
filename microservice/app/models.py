import uuid as uuid_lib

import typing

from sqlalchemy import BigInteger, Boolean, Enum as SAEnum, ForeignKey, Integer, String, Text, orm
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import DeclarativeBase

from app.enums import OfferEnum


class Base(DeclarativeBase):
    pass


class Offer(Base):
    __tablename__ = "admin_panel_offer"

    uuid: orm.Mapped[uuid_lib.UUID] = orm.mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid_lib.uuid4
    )
    id: orm.Mapped[int] = orm.mapped_column(Integer)
    url: orm.Mapped[str | None] = orm.mapped_column(String, nullable=True)
    is_active: orm.Mapped[bool] = orm.mapped_column(Boolean, default=True)
    name: orm.Mapped[OfferEnum] = orm.mapped_column(SAEnum(OfferEnum), unique=True)
    sum_to: orm.Mapped[str | None] = orm.mapped_column(String, nullable=True)
    term_to: orm.Mapped[int | None] = orm.mapped_column(Integer, nullable=True)
    percent_rate: orm.Mapped[int | None] = orm.mapped_column(Integer, nullable=True)

    wall_assignments: orm.Mapped[list["OfferWallOffer"]] = orm.relationship(back_populates="offer")
    popup_assignments: orm.Mapped[list["OfferWallPopupOffer"]] = orm.relationship(back_populates="offer")


class OfferWall(Base):
    __tablename__ = "admin_panel_offerwall"

    token: orm.Mapped[uuid_lib.UUID] = orm.mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid_lib.uuid4
    )
    name: orm.Mapped[typing.Optional[str]] = orm.mapped_column(String(255), nullable=True)
    url: orm.Mapped[typing.Optional[str]] = orm.mapped_column(String, nullable=True)
    description: orm.Mapped[typing.Optional[str]] = orm.mapped_column(Text, nullable=True)

    offer_assignments: orm.Mapped[typing.List["OfferWallOffer"]] = orm.relationship(
        argument="OfferWallOffer",
        back_populates="offer_wall",
        order_by="OfferWallOffer.order",
        lazy="raise"
    )
    popup_assignments: orm.Mapped[typing.List["OfferWallPopupOffer"]] = orm.relationship(
        argument="OfferWallPopupOffer",
        back_populates="offer_wall",
        order_by="OfferWallPopupOffer.order",
        lazy="raise"
    )


class OfferWallOffer(Base):
    __tablename__ = "admin_panel_offerwalloffer"

    id: orm.Mapped[int] = orm.mapped_column(BigInteger, primary_key=True)
    offer_wall_id: orm.Mapped[uuid_lib.UUID] = orm.mapped_column(UUID(as_uuid=True), ForeignKey("admin_panel_offerwall.token"))
    offer_id: orm.Mapped[uuid_lib.UUID] = orm.mapped_column(UUID(as_uuid=True), ForeignKey("admin_panel_offer.uuid"))
    order: orm.Mapped[int] = orm.mapped_column(default=0)

    offer_wall: orm.Mapped[OfferWall] = orm.relationship(back_populates="offer_assignments")
    offer: orm.Mapped[Offer] = orm.relationship(back_populates="wall_assignments", lazy="joined")


class OfferWallPopupOffer(Base):
    __tablename__ = "admin_panel_offerwallpopupoffer"

    id: orm.Mapped[int] = orm.mapped_column(BigInteger, primary_key=True)
    offer_wall_id: orm.Mapped[uuid_lib.UUID] = orm.mapped_column(UUID(as_uuid=True), ForeignKey("admin_panel_offerwall.token"))
    offer_id: orm.Mapped[uuid_lib.UUID] = orm.mapped_column(UUID(as_uuid=True), ForeignKey("admin_panel_offer.uuid"))
    order: orm.Mapped[int] = orm.mapped_column(default=0)

    offer_wall: orm.Mapped[OfferWall] = orm.relationship(back_populates="popup_assignments")
    offer: orm.Mapped[Offer] = orm.relationship(back_populates="popup_assignments", lazy="joined")
