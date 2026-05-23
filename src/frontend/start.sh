#!/bin/bash

# Frontend Startup Script for Unix/Linux/macOS and Git Bash on Windows
# Trace ID: CODE-FE-START-001

set -e

echo "========================================"
echo "Issue Management System - Frontend Dev Server"
echo "========================================"
echo ""

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "[WARNING] node_modules not found"
    echo "[INFO] Installing dependencies..."
    if command -v npm >/dev/null 2>&1; then
        npm install
    elif command -v yarn >/dev/null 2>&1; then
        yarn install
    elif command -v pnpm >/dev/null 2>&1; then
        pnpm install
    else
        echo "[ERROR] No package manager found (npm, yarn, or pnpm)"
        echo "Please install Node.js from https://nodejs.org/"
        exit 1
    fi
    echo "[INFO] Dependencies installed"
    echo ""
fi

# Detect package manager
PACKAGE_MANAGER=""
if [ -f "yarn.lock" ]; then
    PACKAGE_MANAGER="yarn"
elif [ -f "pnpm-lock.yaml" ]; then
    PACKAGE_MANAGER="pnpm"
else
    PACKAGE_MANAGER="npm"
fi

echo "[INFO] Using package manager: $PACKAGE_MANAGER"
echo ""

# Check if port 5173 is already in use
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

check_and_kill_port 5173

# Start dev server
echo "[INFO] Starting Vite development server..."
echo "[INFO] Frontend URL: http://127.0.0.1:5173"
echo "[INFO] Backend API should be running on: http://127.0.0.1:8000"
echo "[INFO] API Documentation: http://127.0.0.1:8000/api/docs"
echo ""
echo "Press Ctrl+C to stop the server"
echo "========================================"
echo ""

# Start the appropriate dev server
case "$PACKAGE_MANAGER" in
    yarn)
        yarn dev
        ;;
    pnpm)
        pnpm dev
        ;;
    *)
        npm run dev
        ;;
esac