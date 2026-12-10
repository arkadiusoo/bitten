from __future__ import annotations # guarantees that type hints are treated as strings, allowing for forward references to classes that haven't been defined yet.
import uuid
from typing import TYPE_CHECKING # checking is a special constant that is True during type checking and False at runtime. It is used to avoid circular imports when using type hints.

from sqlalchemy import (
    Boolean,
    Uuid,
    CheckConstraint,
    ForeignKey,
    Integer,
    String,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.device_model import DeviceModel

class DeviceVariant(Base):
    __tablename__ = "device_variants"
    __table_args__ = (
        UniqueConstraint(
            "model_id",
            "storage_gb",
            "color",
            name="uq_device_variants_identity",
        ),
        CheckConstraint(
            "storage_gb > 0",
            name="ck_device_variants_storage_positive",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4,
    )

    model_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("device_models.id", ondelete="RESTRICT"),
        nullable=False,
    )

    storage_gb: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    color: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
    )
    model: Mapped[DeviceModel] = relationship( back_populates="variants")