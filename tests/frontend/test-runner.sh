#!/bin/bash

# Test Execution Script for Frontend
# Supports mock, real, and hybrid execution modes

set -e

# Default values
EXECUTION_MODE="${1:-mock}"
TEST_LEVEL="${2:-full}"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "==================================="
echo "Frontend Test Runner"
echo "==================================="
echo "Execution Mode: $EXECUTION_MODE"
echo "Test Level: $TEST_LEVEL"
echo ""

# Function to run tests
run_tests() {
  local mode=$1
  local level=$2

  case "$mode" in
    "mock")
      echo -e "${GREEN}Running Mock Tests${NC}"
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

      if [ "$level" = "full" ] || [ "$level" = "unit" ]; then
        echo "▶ Running Unit Tests..."
        npm run test:unit -- --run
      fi

      if [ "$level" = "full" ] || [ "$level" = "integration" ]; then
        echo "▶ Running Integration Tests..."
        npm run test:integration -- --run
      fi

      if [ "$level" = "full" ] || [ "$level" = "e2e" ]; then
        echo "▶ Running E2E Tests (Mock)..."
        npm run test:e2e:mock -- --run
      fi
      ;;

    "real")
      echo -e "${YELLOW}Running Real E2E Tests${NC}"
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo "⚠️  This requires services to be running!"
      echo ""

      # Check if services are running
      echo "▶ Checking services..."

      if ! curl -s http://localhost:8000/api/health > /dev/null; then
        echo -e "${RED}✗ Backend not running at http://localhost:8000${NC}"
        echo "Start it with: cd src && ./start-all.sh"
        exit 1
      fi
      echo -e "${GREEN}✓ Backend is running${NC}"

      if ! curl -s http://localhost:5173 > /dev/null; then
        echo -e "${RED}✗ Frontend not running at http://localhost:5173${NC}"
        echo "Start it with: cd src && ./start-all.sh"
        exit 1
      fi
      echo -e "${GREEN}✓ Frontend is running${NC}"
      echo ""

      # Run unit tests (always mocked)
      if [ "$level" = "full" ] || [ "$level" = "unit" ]; then
        echo "▶ Running Unit Tests..."
        npm run test:unit -- --run
      fi

      # Run integration tests against real backend
      if [ "$level" = "full" ] || [ "$level" = "integration" ]; then
        echo "▶ Running Integration Tests (Real)..."
        EXECUTION_MODE=real npm run test:integration -- --run
      fi

      # Run E2E tests against real services
      if [ "$level" = "full" ] || [ "$level" = "e2e" ]; then
        echo "▶ Running E2E Tests (Real)..."
        FRONTEND_BASE_URL=http://localhost:5173 \
        BACKEND_BASE_URL=http://localhost:8000 \
        npm run test:e2e:real
      fi
      ;;

    "hybrid")
      echo -e "${GREEN}Running Hybrid Tests${NC}"
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo "Mock: Unit + Integration | Real: E2E"
      echo ""

      # Check services for E2E
      echo "▶ Checking services for E2E tests..."

      if ! curl -s http://localhost:8000/api/health > /dev/null; then
        echo -e "${RED}✗ Backend not running at http://localhost:8000${NC}"
        echo "Start it with: cd src && ./start-all.sh"
        exit 1
      fi
      echo -e "${GREEN}✓ Backend is running${NC}"

      if ! curl -s http://localhost:5173 > /dev/null; then
        echo -e "${RED}✗ Frontend not running at http://localhost:5173${NC}"
        echo "Start it with: cd src && ./start-all.sh"
        exit 1
      fi
      echo -e "${GREEN}✓ Frontend is running${NC}"
      echo ""

      # Unit tests (mock)
      if [ "$level" = "full" ] || [ "$level" = "unit" ]; then
        echo "▶ Running Unit Tests (Mock)..."
        npm run test:unit -- --run
      fi

      # Integration tests (mock)
      if [ "$level" = "full" ] || [ "$level" = "integration" ]; then
        echo "▶ Running Integration Tests (Mock)..."
        npm run test:integration -- --run
      fi

      # E2E tests (real)
      if [ "$level" = "full" ] || [ "$level" = "e2e" ]; then
        echo "▶ Running E2E Tests (Real)..."
        FRONTEND_BASE_URL=http://localhost:5173 \
        BACKEND_BASE_URL=http://localhost:8000 \
        npm run test:e2e:real
      fi
      ;;

    *)
      echo -e "${RED}Error: Invalid execution mode '$mode'${NC}"
      echo "Valid modes: mock, real, hybrid"
      exit 1
      ;;
  esac
}

# Run the tests
run_tests "$EXECUTION_MODE" "$TEST_LEVEL"

echo ""
echo -e "${GREEN}==================================="
echo "Test Execution Complete!"
echo "===================================${NC}"
