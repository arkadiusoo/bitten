import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.device_variant import DeviceVariant
from app.models.device_model import DeviceModel
from sqlalchemy.orm import selectinload

async def get_variant_by_id(variant_id: uuid.UUID, session: AsyncSession) -> DeviceVariant | None:
    # selectinload is used to eagerly load the related DeviceModel for the DeviceVariant, so that when you access the model attribute of the DeviceVariant, it doesn't trigger a separate database query.
    query = select(DeviceVariant).options(selectinload(DeviceVariant.model)).where(DeviceVariant.id == variant_id)
    query = query.where(DeviceVariant.is_active.is_(True))
    result = await session.execute(query)
    return result.scalar_one_or_none()

async def get_variants_list(session: AsyncSession, 
                            model: str | None = None,
                            storage_gb: int | None = None,
                            color: str | None = None,
                            ) -> list[DeviceVariant]:
    query = select(DeviceVariant).options(selectinload(DeviceVariant.model))
    query = query.where(DeviceVariant.is_active.is_(True))
    query = query.join(DeviceVariant.model)
    if model is not None:
        query = query.where(DeviceModel.name == model)
    if storage_gb is not None:
        query = query.where(DeviceVariant.storage_gb == storage_gb)
    if color is not None:
        query = query.where(DeviceVariant.color == color)
    query = query.order_by(
    DeviceModel.name,
    DeviceVariant.storage_gb,
    DeviceVariant.color,
    DeviceVariant.id,
    )
    result = await session.execute(query)
    return list(result.scalars().all())