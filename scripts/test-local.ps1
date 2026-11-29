# Run all service tests from the repository root.

$ErrorActionPreference = "Stop"

$repositoryRoot = Split-Path -Parent $PSScriptRoot 
$servicesPath = Join-Path $repositoryRoot "services"

$env:CATALOG_SERVICE_URL = "http://mock-catalog-service"

foreach ($service in Get-ChildItem -Path $servicesPath -Directory) {
    $testPath = Join-Path $servicesPath $service.Name "tests"

    if (-not(Test-Path -Path $testPath)) {
        continue
    }

    Write-Host "Running tests for $($service.Name)..."

    Push-Location $service.FullName # pushes the current location onto a location stack and then changes the current location to the location specified by the path

    try {
        python -m pytest tests/ -v
        
        if ($LASTEXITCODE -ne 0) {
            throw "Tests failed for $($service.Name)"
        }
    }
    finally {
        Pop-Location # changes the current location to the location most recently pushed onto the stack by using the Push-Location
    }

}

Write-Host "All service tests passed."