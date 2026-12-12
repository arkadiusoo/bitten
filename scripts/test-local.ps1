
param(
    [ValidateSet("Unit", "Integration", "All")]
    [string]$Suite = "All"
)

$ErrorActionPreference = "Stop"
$repositoryRoot = Split-Path -Parent $PSScriptRoot

function Assert-Success {
    if ($LASTEXITCODE -ne 0) {
        throw "Command failed with exit code $LASTEXITCODE"
    }
}

function Run-UnitTests {
    Write-Host "`nRunning unit and mocked API tests..." -ForegroundColor Cyan

    $env:CATALOG_SERVICE_URL = "http://mock-catalog-service"

    foreach ($service in @("catalog-service", "listing-service")) {
        Push-Location (Join-Path $repositoryRoot "services/$service")

        try {
            Write-Host "Testing $service..." -ForegroundColor Yellow

            if ($service -eq "catalog-service") {
                python -m pytest tests/ -v --ignore=tests/test_variants_repository_integration.py
            }
            else {
                python -m pytest tests/ -v
            }

            Assert-Success
        }
        finally {
            Pop-Location
        }
    }
}

function Run-IntegrationTests {
    Write-Host "`nRunning PostgreSQL integration tests..." -ForegroundColor Cyan

    $projectName = "bitten-test-$([guid]::NewGuid().ToString('N').Substring(0, 8))"

    Push-Location $repositoryRoot

    try {
        Write-Host "Starting isolated PostgreSQL..." -ForegroundColor Yellow

        podman compose -p $projectName up -d postgres
        Assert-Success

        Write-Host "Building Catalog Service..." -ForegroundColor Yellow

        podman compose -p $projectName build catalog-service
        Assert-Success

        Write-Host "Running integration tests..." -ForegroundColor Yellow

        podman compose -p $projectName run --rm `
            -v "./services/catalog-service/tests:/app/tests:ro" `
            catalog-service `
            sh -c "python -m pip install --quiet pytest && python -m pytest tests/test_variants_repository_integration.py -v"

        Assert-Success
    }
    finally {
        Write-Host "`nCleaning up test environment..." -ForegroundColor Yellow

        podman compose -p $projectName down -v --remove-orphans

        Pop-Location
    }
}

switch ($Suite) {
    "Unit" {
        Run-UnitTests
    }
    "Integration" {
        Run-IntegrationTests
    }
    "All" {
        Run-UnitTests
        Run-IntegrationTests
    }
}

Write-Host "`nAll selected tests passed!" -ForegroundColor Green
