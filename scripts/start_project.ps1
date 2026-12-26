$ErrorActionPreference = "Stop"

# Project directory
$ProjectRoot = Split-Path -Parent $PSScriptRoot
Set-Location $ProjectRoot

# Executable paths
$Docker = "$env:LOCALAPPDATA\Programs\DockerDesktop\resources\bin\docker.exe"
$Python = Join-Path $ProjectRoot "venv\Scripts\python.exe"

Write-Host "Starting Retail Multi-Agent Method 2" -ForegroundColor Cyan

# Check Python
if (-not (Test-Path $Python)) {
    throw "Python virtual environment not found."
}

# Check Docker
if (-not (Test-Path $Docker)) {
    throw "Docker executable not found."
}

& $Docker info --format '{{.ServerVersion}}'

if ($LASTEXITCODE -ne 0) {
    throw "Start Docker Desktop first."
}

# Check Ollama
try {
    $null = Invoke-RestMethod `
        -Uri "http://localhost:11434/api/tags" `
        -TimeoutSec 10

    Write-Host "Ollama is running." -ForegroundColor Green
}
catch {
    throw "Start Ollama first."
}

# Start existing n8n container
& $Docker start n8n

if ($LASTEXITCODE -ne 0) {
    throw "Failed to start n8n."
}

# Check existing backend
$BackendRunning = $false

try {
    $Health = Invoke-RestMethod `
        -Uri "http://localhost:8000/health" `
        -TimeoutSec 3

    $BackendRunning = ($Health.status -eq "healthy")
}
catch {}

# Start backend if necessary
if (-not $BackendRunning) {

    Start-Process `
        -FilePath $Python `
        -ArgumentList @(
            "-m",
            "uvicorn",
            "api.main:app",
            "--host",
            "0.0.0.0",
            "--port",
            "8000"
        ) `
        -WorkingDirectory $ProjectRoot

}

# Wait for services
function Wait-Service($Url, $Name) {

    for ($i = 0; $i -lt 30; $i++) {
        try {
            $null = Invoke-WebRequest `
                -Uri $Url `
                -UseBasicParsing `
                -TimeoutSec 3

            Write-Host "$Name is ready." -ForegroundColor Green
            return
        }
        catch {
            Start-Sleep -Seconds 2
        }
    }

    throw "$Name did not become ready."
}

Wait-Service "http://localhost:8000/health" "Backend"
Wait-Service "http://localhost:5678/healthz" "n8n"

Write-Host ""
Write-Host "Project started successfully." -ForegroundColor Green
Write-Host "Backend: http://localhost:8000/docs"
Write-Host "n8n:     http://localhost:5678"

Start-Process "http://localhost:5678"