# Bitten

Bitten is a C2C marketplace for used Apple devices, focused on technical verification, device transparency, and listing quality.

The project is developed incrementally as a full-stack, cloud, and DevOps portfolio project.

## Project Status

**Current milestone:** M0 — Foundation Cleanup

Currently implemented:

- FastAPI-based Catalog Service and Listing Service
- Device variant retrieval from an in-memory repository
- Basic service health checks
- HTTP communication between microservices
- Unit tests and mocked API tests

Planned features include PostgreSQL persistence, listing management, IMEI checksum validation, a device Health Score Engine, and deployment to Google Cloud Platform.

## Technology Stack

- Python 3.13
- FastAPI
- HTTPX
- pytest
- Podman / Docker Compose

Planned infrastructure and tooling:

- PostgreSQL
- Google Cloud Platform
- Terraform / OpenTofu
- GitHub Actions

## Prerequisites

For local development on Windows 11:

- Python 3.13
- Git
- PowerShell
- Podman with a running Podman machine and a configured Compose provider, or Docker with Compose

## Local Development

Clone the repository:

```powershell
git clone https://github.com/arkadiusoo/bitten.git
cd bitten
```

Create and activate a Python virtual environment:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install Python dependencies:

```powershell
python -m pip install -r services/catalog-service/requirements.txt
python -m pip install -r services/listing-service/requirements.txt
python -m pip install pytest
```

Start the local services:

```powershell
podman machine start
podman compose up --build -d
podman compose ps
```

The `podman machine start` command is unnecessary if the machine is already running.

Docker users can replace `podman compose` with `docker compose`.

Stop the services:

```powershell
podman compose down
```

## Service Endpoints

| Service | Endpoint | Expected Status |
| --- | --- | --- |
| Catalog | `http://127.0.0.1:8001/api/v1/health` | 200 |
| Catalog | `http://127.0.0.1:8001/api/v1/variants/variant-001` | 200 |
| Catalog | `http://127.0.0.1:8001/api/v1/variants/variant-999` | 404 |
| Listing | `http://127.0.0.1:8002/api/v1/health` | 200 |
| Listing | `http://127.0.0.1:8002/api/v1/health/catalog` | 200 when Catalog is available |

Interactive API documentation:

- Catalog Service: http://127.0.0.1:8001/docs
- Listing Service: http://127.0.0.1:8002/docs

Verify the running services:

```powershell
Invoke-RestMethod http://127.0.0.1:8001/api/v1/health
Invoke-RestMethod http://127.0.0.1:8002/api/v1/health
Invoke-RestMethod http://127.0.0.1:8002/api/v1/health/catalog
Invoke-RestMethod http://127.0.0.1:8001/api/v1/variants/variant-001
```

## Running Tests

Automated tests use pytest and FastAPI TestClient. Mocked API tests do not require running containers.

After adding the `scripts/test-local.ps1` script, execute the complete test suite from the repository root:

```powershell
.\scripts\test-local.ps1
```

Alternatively, run each service's tests individually.

Catalog Service:

```powershell
cd services/catalog-service
python -m pytest tests/ -v
cd ../..
```

Listing Service:

```powershell
$env:CATALOG_SERVICE_URL = "http://mock-catalog-service"

cd services/listing-service
python -m pytest tests/ -v
cd ../..
```

Each test suite runs from its own service directory because both microservices use a Python package named `app`.

### Testing Strategy

- **Unit Tests:** Validate individual business rules.
- **API Smoke Tests:** Verify essential FastAPI routes and expected response codes.
- **Mocked Dependency Tests:** Verify how the Listing Service handles Catalog Service responses and failures.
- **Local Integration Verification:** Confirm that the actual containers start and can communicate with each other.

Mocked tests do not verify real container networking. Run the local services to check the complete development environment.

## License

This project is licensed under a custom Non-Commercial / Evaluation License — see [LICENSE](./LICENSE) for details.

**Summary:** The source code is publicly available strictly for viewing, educational, and recruitment evaluation purposes. Commercial use, reproduction, or distribution without explicit written permission from the author is prohibited.