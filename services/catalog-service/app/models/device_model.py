from __future__ import annotations # guarantees that type hints are treated as strings, allowing for forward references to classes that haven't been defined yet.
import uuid
from typing import TYPE_CHECKING # checking is a special constant that is True during type checking and False at runtime. It is used to avoid circular imports when using type hints.


from sqlalchemy import String, Uuid, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.device_variant import DeviceVariant




class DeviceModel(Base):
    __tablename__ = "device_models"
    __table_args__ = (
        UniqueConstraint(
            "manufacturer",
            "name",
            name="uq_device_models_identity",
    ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    manufacturer: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    # it means that DeviceModel has a one-to-many relationship with DeviceVariant, and the back_populates argument specifies that the relationship is bidirectional, allowing you to access the related DeviceVariant instances from a DeviceModel instance and vice versa.
    variants: Mapped[list[DeviceVariant]] = relationship(back_populates="model")