import uuid
import pytest

from types import SimpleNamespace
from unittest.mock import AsyncMock

from fastapi.testclient import TestClient

from app.api import variants
from app.main import app


async def override_db_session():
    yield None


app.dependency_overrides[variants.get_db_session] = override_db_session

# Create a TestClient instance for testing the FastAPI app
client = TestClient(app)

# Create a mock variant object with the specified ID and active status. We don't need to create a real object instance, as we are mocking the database call in the test. The SimpleNamespace is used to create a simple object with attributes that can be accessed like a regular object.
def create_variant(variant_id: uuid.UUID, active: bool = True):
    return SimpleNamespace(
        id=variant_id,
        model=SimpleNamespace(name="iPhone 15"),
        storage_gb=128,
        color="Black",
        is_active=active,
    )


def test_get_existing_variant(monkeypatch):
    variant_id = uuid.uuid4()
    # temporarily replace the get_variant_by_id function in the variants module with a mock function that returns a mock variant object with the specified ID and active status. The monkeypatch.setattr method is used to replace the original function with the mock function for the duration of the test.
    monkeypatch.setattr(
        variants,
        "get_variant_by_id",
        AsyncMock(return_value=create_variant(variant_id)), # mock the async function to return a mock variant object with the specified ID and active status. The AsyncMock is used to create a mock async function that can be awaited in the test.
    )

    response = client.get(f"/api/v1/variants/{variant_id}")

    assert response.status_code == 200
    assert response.json() == {
        "id": str(variant_id),
        "model": "iPhone 15",
        "storage_gb": 128,
        "color": "Black",
        "active": True,
    }


def test_get_inactive_variant(monkeypatch):
    variant_id = uuid.uuid4()

    monkeypatch.setattr(
        variants,
        "get_variant_by_id",
        AsyncMock(return_value=create_variant(variant_id, active=False)),
    )

    response = client.get(f"/api/v1/variants/{variant_id}")

    assert response.status_code == 200
    assert response.json()["active"] is False


def test_get_unknown_variant(monkeypatch):
    variant_id = uuid.uuid4()

    monkeypatch.setattr(
        variants,
        "get_variant_by_id",
        AsyncMock(return_value=None),
    )

    response = client.get(f"/api/v1/variants/{variant_id}")

    assert response.status_code == 404
    assert response.json() == {"detail": "Variant not found"}


def test_get_invalid_variant_id():
    response = client.get("/api/v1/variants/variant-999")

    assert response.status_code == 422
    
@pytest.mark.parametrize(
    "storage_gb",
    [-128, 0, "abc"],
)
def test_invalid_storage_gb(storage_gb):
    response = client.get(
        "/api/v1/variants",
        params={"storage_gb": storage_gb},
    )

    assert response.status_code == 422