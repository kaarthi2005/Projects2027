# LinguaAI PowerShell Launcher

Write-Host "===================================================" -ForegroundColor Purple
Write-Host "         Starting LinguaAI Local Platform          " -ForegroundColor Cyan
Write-Host "===================================================" -ForegroundColor Purple
Write-Host ""

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition

Write-Host "Starting Backend API (FastAPI) on http://localhost:8000 ..." -ForegroundColor Yellow
Start-Process cmd -ArgumentList "/k cd /d `"$ScriptDir\backend`" && venv\Scripts\python.exe -m uvicorn app.main:app --port 8000 --reload"

Start-Sleep -Seconds 2

Write-Host "Starting Frontend Web App (Next.js) on http://localhost:3000 ..." -ForegroundColor Green
Start-Process cmd -ArgumentList "/k cd /d `"$ScriptDir\frontend`" && npm run dev"

Write-Host ""
Write-Host "===================================================" -ForegroundColor Purple
Write-Host " Backend API:  http://localhost:8000" -ForegroundColor Yellow
Write-Host " Frontend App: http://localhost:3000" -ForegroundColor Green
Write-Host "===================================================" -ForegroundColor Purple
