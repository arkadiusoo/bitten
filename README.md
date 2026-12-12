# Bitten

Bitten is a C2C marketplace for used Apple devices, focused on technical verification, device transparency, and listing quality.

The project is developed incrementally as a full-stack, cloud, and DevOps portfolio project.

## Project Status

**Milestone M0 — Foundation Cleanup: Completed**
**Milestone M1 — Persistent Catalog: Completed**

Implemented features:

- FastAPI-based Catalog Service and Listing Service
- PostgreSQL persistence using SQLAlchemy 2.0
- Database schema migrations with Alembic
- Async database sessions and repository pattern
- Repeatable seed data for Apple device models and variants
- Device variant lookup with UUID validation
- Catalog filtering by model, storage capacity, and color
- Active variant filtering and deterministic result ordering
- Service health checks and HTTP communication between services
- Automated API tests and PostgreSQL integration tests
- Isolated database test environments using Podman Compose

Planned features include listing management, IMEI validation, Device Health Score Engine, GCP deployment, and CI/CD.

## Technology Stack

- **Backend:** Python 3.13, FastAPI, Pydantic, HTTPX
- **Database:** PostgreSQL 17, SQLAlchemy 2.0, Psycopg 3, Alembic
- **Testing:** pytest, FastAPI TestClient, unittest.mock
- **Local Infrastructure:** Podman / Docker Compose, PowerShell
- **Planned Cloud & DevOps:** GCP, Terraform / OpenTofu, GitHub Actions

## Prerequisites

- Python 3.13
- Git and PowerShell
- Podman with a configured Compose provider, or Docker with Compose

## Local Development

Clone the repository and prepare the environment:

```powershell
git clone https://github.com/arkadiusoo/bitten.git
cd bitten

py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install -r services/catalog-service/requirements.txt
python -m pip install -r services/listing-service/requirements.txt
python -m pip install pytest
```

Create a `.env` file from `.env.example` and configure `POSTGRES_PASSWORD`.

Start the application:

```powershell
podman compose up --build -d
```

Apply database migrations and load sample catalog data:

```powershell
podman compose run --rm catalog-service python -m alembic upgrade head
podman compose run --rm catalog-service python -m app.scripts.seed_catalog
```

The seed creates 3 Apple device models and 10 variants, including one inactive variant. Repeated execution does not duplicate existing records.

Stop the environment:

```powershell
podman compose down
```

The PostgreSQL named volume preserves data across container restarts.

## Service Endpoints

| Service | Endpoint | Expected Status |
| --- | --- | --- |
| Catalog | `GET /api/v1/health` | 200 |
| Catalog | `GET /api/v1/health/database` | 200 when connected |
| Catalog | `GET /api/v1/variants/{variant_id}` | 200 / 404 / 422 |
| Catalog | `GET /api/v1/variants` | 200 |
| Catalog | `GET /api/v1/variants?model=iPhone%2015&storage_gb=128` | 200 |
| Listing | `GET /api/v1/health` | 200 |
| Listing | `GET /api/v1/health/catalog` | 200 when available |

**Supported catalog filters:**

- `model` — exact model name
- `storage_gb` — positive integer
- `color` — exact color name

Filters can be combined. Only active variants are returned, with deterministic ordering. Empty results return HTTP 200 with `[]`, while invalid query parameters return HTTP 422.

Service URLs:

- Catalog Service: http://127.0.0.1:8001/docs
- Listing Service: http://127.0.0.1:8002/docs

Variant IDs are UUIDs generated when records are inserted. Use an existing UUID from PostgreSQL to test a successful lookup.

## Running Tests

Run tests from the repository root using the PowerShell script:

```powershell
# Unit and mocked API tests
.\scripts\test-local.ps1 -Suite Unit

# PostgreSQL integration tests
.\scripts\test-local.ps1 -Suite Integration

# All tests (default)
.\scripts\test-local.ps1 -Suite All
```

**Testing Strategy:**

- **Unit & API Tests:** Validate HTTP responses, UUID validation, query parameters, and service communication using mocked dependencies.
- **Integration Tests:** Verify real PostgreSQL queries, combined filters, empty results, inactive variants, and deterministic ordering.

Integration tests automatically create an isolated PostgreSQL environment, apply Alembic migrations, seed sample data, and remove test containers and volumes after execution.

Unit and mocked API tests do not require running containers. Integration tests require a running Podman machine.

## License

This project is licensed under a custom Non-Commercial / Evaluation License — see [LICENSE](./LICENSE) for details.

**Summary:** The source code is publicly available for educational and recruitment evaluation purposes. Commercial use, reproduction, or distribution without explicit permission is prohibited.