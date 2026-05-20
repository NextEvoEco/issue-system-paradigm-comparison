#!/bin/bash

# Backend Startup Script for Unix/Linux/macOS and Git Bash on Windows
# Trace ID: CODE-BE-START-001

set -e

echo "========================================"
echo "Issue Management System - Backend Server"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "[ERROR] Virtual environment not found"
    echo "Please run: python -m venv venv"
    echo "And install dependencies: pip install -r requirements.txt"
    exit 1
fi

# Detect OS and activate virtual environment accordingly
echo "[INFO] Activating virtual environment..."

# Check if running on Windows (MINGW/MSYS/Git Bash)
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" || -n "$MSYSTEM" ]]; then
    # Windows with Git Bash/MINGW
    if [ -f "venv/Scripts/activate" ]; then
        source venv/Scripts/activate
    else
        echo "[ERROR] Virtual environment activation script not found"
        echo "Expected: venv/Scripts/activate"
        exit 1
    fi
else
    # Unix/Linux/macOS
    if [ -f "venv/bin/activate" ]; then
        source venv/bin/activate
    else
        echo "[ERROR] Virtual environment activation script not found"
        echo "Expected: venv/bin/activate"
        exit 1
    fi
fi

# Check if database exists
if [ ! -f "../../data/issue_system.db" ]; then
    echo "[WARNING] Database not found"
    echo "Run initialization script: python ../init_db.py init"
    echo ""
fi

# Start uvicorn server
echo "[INFO] Starting FastAPI server..."
echo "[INFO] API Documentation: http://127.0.0.1:8000/api/docs"
echo "[INFO] Server URL: http://127.0.0.1:8000"
echo ""
echo "Press Ctrl+C to stop the server"
echo "========================================"
echo ""

# Check if port 8000 is already in use
if command -v netstat >/dev/null 2>&1; then
    if netstat -ano | grep ":8000" | grep "LISTENING" > /dev/null 2>&1; then
        echo "[WARNING] Port 8000 is already in use"
        echo "[INFO] Attempting to stop existing server..."

        # Try to find and kill the process using port 8000
        if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" || -n "$MSYSTEM" ]]; then
            # Windows
            netstat -ano | grep ":8000" | grep "LISTENING" | awk '{print $5}' | sort -u | while read pid; do
                taskkill //F //PID "$pid" 2>/dev/null || true
            done
        else
            # Unix/Linux/macOS
            lsof -ti:8000 | xargs kill -9 2>/dev/null || true
        fi

        sleep 2
        echo "[INFO] Existing server stopped"
    fi
fi

# Start the server
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
