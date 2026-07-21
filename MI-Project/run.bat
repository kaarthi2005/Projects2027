@echo off
title LinguaAI Local Launcher
echo ===================================================
echo             Starting LinguaAI Platform             
echo ===================================================
echo.

echo Starting Backend API (FastAPI) on http://localhost:8000 ...
start "LinguaAI Backend" cmd /k "cd /d "%~dp0backend" && venv\Scripts\python.exe -m uvicorn app.main:app --port 8000 --reload"

timeout /t 2 >nul

echo Starting Frontend Web App (Next.js) on http://localhost:3000 ...
start "LinguaAI Frontend" cmd /k "cd /d "%~dp0frontend" && npm run dev"

echo.
echo ===================================================
echo  Backend:  http://localhost:8000
echo  Frontend: http://localhost:3000
echo ===================================================
echo.
pause
