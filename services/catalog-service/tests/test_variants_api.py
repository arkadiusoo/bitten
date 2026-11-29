from fastapi.testclient import TestClient
from app.main import app

def test_get_existing_variant() -> None:
    variant_id = "variant-001"
    with TestClient(app) as client:
        response = client.get(f"/api/v1/variants/{variant_id}")
    assert response.status_code == 200
    assert response.json() == {
        "id": "variant-001",
        "model": "iPhone 15",
        "storage_gb": 128,
        "color": "Black",
        "active": True,
        }

def test_get_inactive_variant() -> None:
    variant_id = "variant-003"
    with TestClient(app) as client:
        response = client.get(f"/api/v1/variants/{variant_id}")
    assert response.status_code == 200
    assert response.json() == {
        "id": "variant-003",
        "model": "iPhone 15",
        "storage_gb": 512,
        "color": "Red",
        "active": False,
        }

def test_get_unknown_variant() -> None:
    variant_id = "variant-999"
    with TestClient(app) as client:
        response = client.get(f"/api/v1/variants/{variant_id}")
    assert response.status_code == 404
    assert response.json() == {
        "detail": "Variant not found",
    }
