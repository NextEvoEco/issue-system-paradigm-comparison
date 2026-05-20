@echo off
REM Test Execution Script for Frontend (Windows)
REM Supports mock, real, and hybrid execution modes

setlocal enabledelayedexpansion

REM Get parameters
set "EXECUTION_MODE=%~1"
if "%EXECUTION_MODE%"=="" set "EXECUTION_MODE=mock"

set "TEST_LEVEL=%~2"
if "%TEST_LEVEL%"=="" set "TEST_LEVEL=full"

echo ===================================
echo Frontend Test Runner
echo ===================================
echo Execution Mode: %EXECUTION_MODE%
echo Test Level: %TEST_LEVEL%
echo.

REM Function to check if services are running
:check_services
echo ▶ Checking services...

REM Check backend
curl -s http://localhost:8000/api/health >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Backend not running at http://localhost:8000
    echo Start it with: cd src && start-all.bat
    exit /b 1
)
echo [OK] Backend is running

REM Check frontend
curl -s http://localhost:5173 >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Frontend not running at http://localhost:5173
    echo Start it with: cd src && start-all.bat
    exit /b 1
)
echo [OK] Frontend is running
echo.
exit /b 0

REM Main execution logic
if "%EXECUTION_MODE%"=="mock" (
    echo Running Mock Tests
    echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    if "%TEST_LEVEL%"=="full" or "%TEST_LEVEL%"=="unit" (
        echo ▶ Running Unit Tests...
        call npm run test:unit -- --run
    )

    if "%TEST_LEVEL%"=="full" or "%TEST_LEVEL%"=="integration" (
        echo ▶ Running Integration Tests...
        call npm run test:integration -- --run
    )

    if "%TEST_LEVEL%"=="full" or "%TEST_LEVEL%"=="e2e" (
        echo ▶ Running E2E Tests ^(Mock^)...
        call npm run test:e2e:mock -- --run
    )

) else if "%EXECUTION_MODE%"=="real" (
    echo Running Real E2E Tests
    echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    echo ⚠️  This requires services to be running!
    echo.

    call :check_services
    if errorlevel 1 exit /b 1

    if "%TEST_LEVEL%"=="full" or "%TEST_LEVEL%"=="unit" (
        echo ▶ Running Unit Tests...
        call npm run test:unit -- --run
    )

    if "%TEST_LEVEL%"=="full" or "%TEST_LEVEL%"=="integration" (
        echo ▶ Running Integration Tests ^(Real^)...
        set EXECUTION_MODE=real
        call npm run test:integration -- --run
    )

    if "%TEST_LEVEL%"=="full" or "%TEST_LEVEL%"=="e2e" (
        echo ▶ Running E2E Tests ^(Real^)...
        set "FRONTEND_BASE_URL=http://localhost:5173"
        set "BACKEND_BASE_URL=http://localhost:8000"
        call npm run test:e2e:real
    )

) else if "%EXECUTION_MODE%"=="hybrid" (
    echo Running Hybrid Tests
    echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    echo Mock: Unit + Integration ^| Real: E2E
    echo.

    call :check_services
    if errorlevel 1 exit /b 1

    if "%TEST_LEVEL%"=="full" or "%TEST_LEVEL%"=="unit" (
        echo ▶ Running Unit Tests ^(Mock^)...
        call npm run test:unit -- --run
    )

    if "%TEST_LEVEL%"=="full" or "%TEST_LEVEL%"=="integration" (
        echo ▶ Running Integration Tests ^(Mock^)...
        call npm run test:integration -- --run
    )

    if "%TEST_LEVEL%"=="full" or "%TEST_LEVEL%"=="e2e" (
        echo ▶ Running E2E Tests ^(Real^)...
        set "FRONTEND_BASE_URL=http://localhost:5173"
        set "BACKEND_BASE_URL=http://localhost:8000"
        call npm run test:e2e:real
    )

) else (
    echo [ERROR] Invalid execution mode: %EXECUTION_MODE%
    echo Valid modes: mock, real, hybrid
    exit /b 1
)

echo.
echo ===================================
echo Test Execution Complete!
echo ===================================

endlocal
