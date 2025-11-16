<#
Helper script to build and run the Docker image for this project.
Run this in PowerShell as administrator or regular user if Docker Desktop is running.

Usage:
  .\build_and_run_docker.ps1

What it does:
 - checks whether `docker` is available
 - creates `output` directory if missing
 - builds the Docker image `sales-analysis:latest`
 - runs the container and mounts host `output` so artifacts persist
 - lists generated files in `output/`
#>

try {
    Write-Host "Checking Docker availability..." -ForegroundColor Cyan
    docker version --format '{{.Server.Version}}' > $null 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Error "Docker does not appear to be running or accessible. Start Docker Desktop and try again."
        exit 2
    }
} catch {
    Write-Error "Docker command not found or failed. Ensure Docker Desktop is installed and running."
    exit 2
}

$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $projectRoot

if (-not (Test-Path -Path "output")) { New-Item -ItemType Directory -Path "output" | Out-Null }

Write-Host "Building Docker image 'sales-analysis:latest'..." -ForegroundColor Yellow
$build = docker build -t sales-analysis:latest .
if ($LASTEXITCODE -ne 0) {
    Write-Error "Docker build failed. See output above."; exit 3
}

Write-Host "Running container and mounting host output directory..." -ForegroundColor Yellow
docker run --rm -v "${projectRoot}\output:/app/output" sales-analysis:latest
if ($LASTEXITCODE -ne 0) {
    Write-Error "Container run failed. See output above."; exit 4
}

Write-Host "Listing files created in output/:" -ForegroundColor Green
Get-ChildItem -Path "$projectRoot\output" | ForEach-Object { Write-Host $_.Name }

Write-Host "Done." -ForegroundColor Green
exit 0
