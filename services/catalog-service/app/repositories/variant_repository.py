import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.device_variant import DeviceVariant
from sqlalchemy.orm import selectinload

async def get_variant_by_id(variant_id: uuid.UUID, session: AsyncSession) -> DeviceVariant | None:
    # selectinload is used to eagerly load the related DeviceModel for the DeviceVariant, so that when you access the model attribute of the DeviceVariant, it doesn't trigger a separate database query.
    query = select(DeviceVariant).options(selectinload(DeviceVariant.model)).where(DeviceVariant.id == variant_id)
    result = await session.execute(query)
    return result.scalar_one_or_none()