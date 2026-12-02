from fastapi import APIRouter, HTTPException
from app.database import check_database_connection

router = APIRouter(
    prefix="/api/v1/health",
    tags=["Health Check"],
)

@router.get("", response_model=dict[str, str])
async def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "catalog-service"}

@router.get("/database", response_model=dict[str, str])
async def database_health_check() -> dict[str, str]:
    try:
        is_connected = await check_database_connection()
        if not is_connected:
            raise HTTPException(status_code=503, detail="Database unavailable")

    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Database connection failed: {str(e)}")

    return {"status": "ok", "database": "connected"}