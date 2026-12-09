$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "Created .env from .env.example. Update DATABASE_URL and SECRET_KEY before continuing." -ForegroundColor Yellow
    exit 1
}

Write-Host "Checking Django configuration..."
python manage.py check
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Checking migration files..."
python manage.py makemigrations --check --dry-run
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Applying database migrations..."
python manage.py migrate --noinput
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Running automated tests..."
python manage.py test --verbosity 2
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Healthcare backend verification completed successfully." -ForegroundColor Green
