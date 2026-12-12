import uuid
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.variant_repository import get_variant_by_id, get_variants_list
from app.schemas import DeviceVariant
from app.db.session import get_db_session

router = APIRouter(
    prefix="/api/v1/variants",
    tags=["Variants"],
)


def get_catalog_name() -> str:
    return "catalog-service"

@router.get("/metadata", response_model=dict[str, str])
def get_catalog_metadata(
    catalog_name: str = Depends(get_catalog_name),) -> dict[str, str]:
    return {"catalog_name": catalog_name}

@router.get("/{variant_id}", response_model=DeviceVariant, 
            responses={404: {"description": "Variant not found"}})
async def get_variant(variant_id: uuid.UUID, session: AsyncSession = Depends(get_db_session)) -> DeviceVariant:
    
    variant = await get_variant_by_id(variant_id=variant_id, session=session)
    
    if variant is None:
        raise HTTPException(
            status_code=404,
            detail="Variant not found",
        )
    device_variant = DeviceVariant(
    id=str(variant.id),
    model=variant.model.name,
    storage_gb=variant.storage_gb,
    color=variant.color,
    active=variant.is_active,
)
    return device_variant

@router.get("", response_model=list[DeviceVariant])
async def list_variants(session: AsyncSession = Depends(get_db_session), # Dependency injection
                            model: str | None = None,
                            storage_gb: int | None = Query(default=None, gt=0),
                            color: str | None = None,
                            ) -> list[DeviceVariant]:
    
    variants_list = await get_variants_list(session=session,# Dependency injection
                                            model=model,
                                            storage_gb=storage_gb,
                                            color=color)
    
    variants_list_transformed = [DeviceVariant(id=str(variant.id),
                                                model=variant.model.name,
                                                storage_gb=variant.storage_gb,
                                                color=variant.color,
                                                active=variant.is_active,) for variant in variants_list]
    return variants_list_transformed
