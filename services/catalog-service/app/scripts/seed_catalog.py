
import asyncio
import json
import uuid
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import SessionFactory
from app.models.device_model import DeviceModel
from app.models.device_variant import DeviceVariant


DATA_PATH = Path(__file__).resolve().parent / "seed_catalog.json"


async def find_device_model(session: AsyncSession, manufacturer: str, name: str) -> DeviceModel | None:
    statement = select(DeviceModel).where(
        DeviceModel.manufacturer == manufacturer,
        DeviceModel.name == name,
    )

    result = await session.execute(statement)
    return result.scalar_one_or_none()


async def find_device_variant(session: AsyncSession, model_id: uuid.UUID, storage_gb: int,color: str) -> DeviceVariant | None:
    statement = select(DeviceVariant).where(
        DeviceVariant.model_id == model_id,
        DeviceVariant.storage_gb == storage_gb,
        DeviceVariant.color == color,
    )

    result = await session.execute(statement)
    return result.scalar_one_or_none()


async def seed_catalog() -> None:
    with DATA_PATH.open(encoding="utf-8") as file:
        device_data = json.load(file)

    models_created = 0
    variants_created = 0

    async with SessionFactory.begin() as session:
        for model_data in device_data:
            model = await find_device_model(session=session, manufacturer=model_data["manufacturer"], name=model_data["name"],)

            if model is None:
                model = DeviceModel(manufacturer=model_data["manufacturer"], name=model_data["name"],)
                session.add(model)
                await session.flush()
                models_created += 1

            for variant_data in model_data["variants"]:
                existing_variant = await find_device_variant(session=session, model_id=model.id, storage_gb=variant_data["storage_gb"], color=variant_data["color"],)

                if existing_variant is not None:
                    continue

                new_variant = DeviceVariant(model=model, storage_gb=variant_data["storage_gb"], color=variant_data["color"], is_active=variant_data.get("is_active", True),)
                session.add(new_variant)
                variants_created += 1

    print(
        f"Catalog seeded successfully. "
        f"Models created: {models_created}, "
        f"variants created: {variants_created}"
    )


if __name__ == "__main__":
    asyncio.run(seed_catalog())
