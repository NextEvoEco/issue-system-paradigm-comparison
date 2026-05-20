#!/bin/bash
# ===================================
# Issue System - Startup Script (Linux/Mac)
# ===================================
# This script starts both frontend and backend services
# Usage: ./start-all.sh

set -e

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

echo "Starting Issue Management System..."
echo ""

# Check if frontend directory exists
if [ ! -d "frontend" ]; then
    echo "ERROR: Frontend directory not found at $SCRIPT_DIR/frontend"
    exit 1
fi

# Check if backend directory exists
if [ ! -d "backend" ]; then
    echo "ERROR: Backend directory not found at $SCRIPT_DIR/backend"
    exit 1
fi

# Function to cleanup background processes on exit
cleanup() {
    echo ""
    echo "Shutting down services..."
    if [ ! -z "$BACKEND_PID" ]; then
        kill $BACKEND_PID 2>/dev/null || true
    fi
    if [ ! -z "$FRONTEND_PID" ]; then
        kill $FRONTEND_PID 2>/dev/null || true
    fi
    echo "Services stopped."
    exit 0
}

# Set trap to cleanup on SIGINT (Ctrl+C) and SIGTERM
trap cleanup SIGINT SIGTERM

# Start Backend Service
echo "[1/2] Starting Backend Service..."
cd "$SCRIPT_DIR/backend"
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start Frontend Service
echo "[2/2] Starting Frontend Service..."
cd "$SCRIPT_DIR/frontend"
npm run dev &
FRONTEND_PID=$!

echo ""
echo "==================================="
echo "Services Started Successfully!"
echo "==================================="
echo "Frontend: http://localhost:5173"
echo "Backend:  http://localhost:8000"
echo "API Docs: http://localhost:8000/api/docs"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Wait for any background process to exit
wait
