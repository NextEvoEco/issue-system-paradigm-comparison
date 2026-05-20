@echo off
REM Backend Startup Script for Windows
REM Trace ID: CODE-BE-START-001

echo ========================================
echo Issue Management System - Backend Server
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo [ERROR] Virtual environment not found
    echo Please run: python -m venv venv
    echo And install dependencies: pip install -r requirements.txt
    pause
    exit /b 1
)

REM Activate virtual environment
echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if database exists
if not exist "..\..\data\issue_system.db" (
    echo [WARNING] Database not found
    echo Run initialization script: python ..\init_db.py init
    echo.
)

REM Check if port 8000 is already in use
echo [INFO] Checking for existing servers on port 8000...
netstat -ano | findstr ":8000" | findstr "LISTENING" >nul
if %errorlevel% == 0 (
    echo [WARNING] Port 8000 is already in use
    echo [INFO] Attempting to stop existing server...

    REM Kill processes using port 8000
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8000" ^| findstr "LISTENING"') do (
        taskkill /F /PID %%a >nul 2>&1
    )
    timeout /t 2 /nobreak >nul
    echo [INFO] Existing server stopped
    echo.
)

REM Start uvicorn server
echo [INFO] Starting FastAPI server...
echo [INFO] API Documentation: http://127.0.0.1:8000/api/docs
echo [INFO] Server URL: http://127.0.0.1:8000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000