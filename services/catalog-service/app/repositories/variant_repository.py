import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.device_variant import DeviceVariant

async def get_variant_by_id(variant_id: uuid.UUID, session: AsyncSession) -> DeviceVariant | None:
    query = select(DeviceVariant).where(DeviceVariant.id == variant_id)
    result = await session.execute(query)
    return result.scalar_one_or_none()