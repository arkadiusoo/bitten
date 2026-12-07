import uuid
from app.models.base import Base
from sqlalchemy import String, Uuid, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column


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