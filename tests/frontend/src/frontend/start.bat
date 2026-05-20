@echo off
REM Frontend Startup Script for Windows
REM Trace ID: CODE-FE-START-001

echo ========================================
echo Issue Management System - Frontend Dev Server
echo ========================================
echo.

REM Check if node_modules exists
if not exist "node_modules" (
    echo [WARNING] node_modules not found
    echo [INFO] Installing dependencies...
    if exist "yarn.lock" (
        yarn install
    ) else if exist "pnpm-lock.yaml" (
        pnpm install
    ) else (
        npm install
    )
    echo [INFO] Dependencies installed
    echo.
)

REM Detect package manager
set PACKAGE_MANAGER=npm
if exist "yarn.lock" set PACKAGE_MANAGER=yarn
if exist "pnpm-lock.yaml" set PACKAGE_MANAGER=pnpm

echo [INFO] Using package manager: %PACKAGE_MANAGER%
echo.

REM Check if port 5173 is already in use
echo [INFO] Checking for existing servers on port 5173...
netstat -ano | findstr ":5173" | findstr "LISTENING" >nul
if %errorlevel% == 0 (
    echo [WARNING] Port 5173 is already in use
    echo [INFO] Attempting to stop existing server...

    REM Kill processes using port 5173
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":5173" ^| findstr "LISTENING"') do (
        taskkill /F /PID %%a >nul 2>&1
    )
    timeout /t 2 /nobreak >nul
    echo [INFO] Existing server stopped
    echo.
)

REM Start dev server
echo [INFO] Starting Vite development server...
echo [INFO] Frontend URL: http://127.0.0.1:5173
echo [INFO] Backend API should be running on: http://127.0.0.1:8000
echo [INFO] API Documentation: http://127.0.0.1:8000/api/docs
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

REM Start the appropriate dev server
if "%PACKAGE_MANAGER%"=="yarn" (
    yarn dev
) else if "%PACKAGE_MANAGER%"=="pnpm" (
    pnpm dev
) else (
    npm run dev
)