@echo off
REM ===================================
REM Issue System - Startup Script (Windows)
REM ===================================
REM This script starts both frontend and backend services
REM in separate terminal windows

echo Starting Issue Management System...
echo.

REM Get the directory where this script is located
set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%"

REM Check if frontend directory exists
if not exist "frontend" (
    echo ERROR: Frontend directory not found at %SCRIPT_DIR%frontend
    pause
    exit /b 1
)

REM Check if backend directory exists
if not exist "backend" (
    echo ERROR: Backend directory not found at %SCRIPT_DIR%backend
    pause
    exit /b 1
)

echo [1/2] Starting Backend Service...
start "Issue System Backend" cmd /k "cd /d "%SCRIPT_DIR%backend" && echo Backend Service Running... && echo API: http://localhost:8000 && echo Docs: http://localhost:8000/api/docs && echo. && python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

REM Wait a moment for backend to initialize
timeout /t 2 /nobreak >nul

echo [2/2] Starting Frontend Service...
start "Issue System Frontend" cmd /k "cd /d "%SCRIPT_DIR%frontend" && echo Frontend Service Running... && echo URL: http://localhost:5173 && echo. && npm run dev"

echo.
echo ===================================
echo Services Started Successfully!
echo ===================================
echo Frontend: http://localhost:5173
echo Backend:  http://localhost:8000
echo API Docs: http://localhost:8000/api/docs
echo.
echo Press any key to close this window (services will continue running)...
pause >nul
