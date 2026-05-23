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

# Check if database exists and suggest migration
if [ -f "../../data/issue_system.db" ]; then
    echo "[INFO] Database found, checking for migration needs..."
    # Check if users table has new columns by checking for email column
    python -c "import sqlite3; conn = sqlite3.connect('../../data/issue_system.db'); cursor = conn.cursor(); cursor.execute('PRAGMA table_info(users)'); columns = [col[1] for col in cursor.fetchall()]; conn.close(); exit(0 if 'email' in columns else 1)" 2>/dev/null
    MIGRATION_NEEDED=$?

    if [ $MIGRATION_NEEDED -ne 0 ]; then
        echo "[WARNING] Database migration is recommended!"
        echo "The current database structure needs to be updated."
        echo ""
        echo "Run migration script:"
        echo "  python migrate_database.py"
        echo ""
        echo "Or run now? (y/n)"
        read -r -t 10 RUN_MIGRATION || RUN_MIGRATION="n"

        if [[ "$RUN_MIGRATION" == "y" || "$RUN_MIGRATION" == "Y" ]]; then
            echo "[INFO] Running database migration..."
            python migrate_database.py
            if [ $? -eq 0 ]; then
                echo "[SUCCESS] Database migration completed"
            else
                echo "[ERROR] Database migration failed"
                echo "Please run migration manually: python migrate_database.py"
                exit 1
            fi
        else
            echo "[INFO] Skipping migration. Starting server anyway..."
            echo "Note: Some features may not work correctly without migration"
        fi
    else
        echo "[INFO] Database structure is up to date"
    fi
else
    echo "[WARNING] Database not found"
    echo "Run initialization script: python -c 'from app.db.base import init_db; init_db()'"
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
check_and_kill_port() {
    local port=$1
    local port_in_use=false

    # Detect OS and use appropriate command to check port
    if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" || -n "$MSYSTEM" ]]; then
        # Windows (Git Bash/MINGW)
        if netstat -ano | grep ":$port" | grep "LISTENING" > /dev/null 2>&1; then
            port_in_use=true
            echo "[WARNING] Port $port is already in use"
            echo "[INFO] Attempting to stop existing server..."

            # Kill processes using the port
            netstat -ano | grep ":$port" | grep "LISTENING" | awk '{print $5}' | sort -u | while read pid; do
                if [ -n "$pid" ]; then
                    taskkill //F //PID "$pid" 2>/dev/null || true
                fi
            done
        fi
    else
        # Unix/Linux/macOS
        if command -v lsof >/dev/null 2>&1; then
            if lsof -ti:$port > /dev/null 2>&1; then
                port_in_use=true
                echo "[WARNING] Port $port is already in use"
                echo "[INFO] Attempting to stop existing server..."

                # Kill processes using the port
                lsof -ti:$port | xargs kill -9 2>/dev/null || true
            fi
        elif command -v netstat >/dev/null 2>&1; then
            # Fallback to netstat for systems without lsof (Linux only)
            if [[ "$OSTYPE" == "linux-gnu"* ]]; then
                if netstat -tuln | grep ":$port " > /dev/null 2>&1; then
                    port_in_use=true
                    echo "[WARNING] Port $port is already in use"
                    echo "[INFO] Please manually stop the process using port $port"
                fi
            fi
        fi
    fi

    if [ "$port_in_use" = true ]; then
        sleep 2
        echo "[INFO] Port $port check completed"
        echo ""
    fi
}

check_and_kill_port 8000

# Start the server
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
