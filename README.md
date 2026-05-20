# Issue System Paradigm Comparison

This repository contains a minimal issue tracking system used to compare different development approaches.

## Quick Start

### Prerequisites
- **Backend**: Python 3.8+
- **Frontend**: Node.js 16+ and npm/yarn/pnpm

### Initialize Database (First time only)
```bash
cd src
python init_db.py init
```

### Start the Application

**Option 1: Start Everything (Recommended)**
```bash
# Windows
start-all.bat

# Unix/Linux/macOS
chmod +x start-all.sh
./start-all.sh
```

**Option 2: Start Individually**
```bash
# Terminal 1: Backend
cd src/backend
./start.sh          # Unix/Linux/macOS
start.bat           # Windows

# Terminal 2: Frontend
cd src/frontend
./start.sh          # Unix/Linux/macOS
start.bat           # Windows
```

**Option 3: Manual Startup**
See detailed guide in [`src/frontend/STARTUP_GUIDE.md`](src/frontend/STARTUP_GUIDE.md)

### Access Points
- **Frontend**: http://127.0.0.1:5173
- **Backend API**: http://127.0.0.1:8000
- **API Documentation**: http://127.0.0.1:8000/api/docs
- **Default User**: admin / password

## Structure

- `main` – baseline implementation
- branches – alternative implementations under identical requirements
- `src/backend` – FastAPI backend server
- `src/frontend` – React frontend application
- `src/init_db.py` – Database initialization utility
- `tests/` – 測試目錄
  - `frontend/unit/` – 單元測試
  - `frontend/integration/` – 整合測試
  - `frontend/e2e/` – E2E 測試
    - `workflow.e2e.test.ts` – Mock E2E 測試
    - `real.e2e.test.ts` – 真實 E2E 測試 ⭐ NEW
  - `backend/unit/` – 後端單元測試
  - `backend/integration/` – 後端整合測試
- `docs/` – 文檔目錄
  - `TESTING_GUIDE.md` – 測試使用指南 ⭐ NEW
  - `TEST_MIGRATION_GUIDE.md` – 測試遷移指南 ⭐ NEW
  - `TESTING_UPDATE_SUMMARY.md` – 測試更新總結 ⭐ NEW

## Scope

- Issue CRUD
- Session-based login
- Comment system

## Purpose

All implementations evolve from the same baseline with the same requirements and tests, enabling controlled comparison.

## Testing

### Overview

本專案支援三種測試執行模式，平衡速度和真實性：

| 模式 | Unit | Integration | E2E | 速度 | 真實性 | 使用時機 |
|-----|------|------------|-----|------|--------|---------|
| **Mock** | Mock | Mock | Mock | ⚡⚡⚡ | ⭐ | 開發時快速回饋 |
| **Real** | Mock | Real | Real | ⚡ | ⭐⭐⭐ | 發布前完整驗證 |
| **Hybrid** | Mock | Mock | Real | ⚡⚡ | ⭐⭐ | PR 時平衡驗證 |

### Quick Start

```bash
# 進入測試目錄
cd tests/frontend

# Mock 模式（開發時使用）
./test-runner.sh mock

# Real 模式（需先啟動服務）
cd ../../src && ./start-all.sh
cd ../tests/frontend
./test-runner.sh real

# Hybrid 模式（需先啟動服務）
./test-runner.sh hybrid
```

### Windows 用戶

```batch
REM 進入測試目錄
cd tests\frontend

REM Mock 模式
test-runner.bat mock

REM Real 模式
cd ..\..\src
start-all.bat
cd ..\tests\frontend
test-runner.bat real
```

### Test Levels

可以指定執行特定層級的測試：

```bash
# 只執行單元測試
./test-runner.sh mock unit

# 只執行整合測試
./test-runner.sh real integration

# 只執行 E2E 測試
./test-runner.sh hybrid e2e
```

### Using Contract Coding Skill

如果您使用 Contract Coding Skill：

```bash
# 設定執行模式
vim .claude/skills/contract-coding/config.yaml
# 設定: test.execution_mode: "hybrid"

# 執行測試
/stage run-tests --task-id 20250119-01 --execution-mode=hybrid
```

### 為什麼需要真實 E2E 測試？

**Mock 測試的局限**：
- ❌ 無法發現無限請求迴圈
- ❌ 無法發現 Schema 不匹配
- ❌ 無法驗證真實的 HTTP 請求格式
- ❌ Mock 和實現可能不一致

**Real E2E 測試的優勢**：
- ✅ 監控 API 調用頻率（發現性能問題）
- ✅ 驗證請求格式（發現集成問題）
- ✅ 測試真實用戶流程（發現 UX 問題）
- ✅ 端到端驗證（發現服務間問題）

詳細說明請參閱：
- 📘 [測試使用指南](docs/TESTING_GUIDE.md)
- 📘 [測試遷移指南](docs/TEST_MIGRATION_GUIDE.md)
- 📘 [測試更新總結](docs/TESTING_UPDATE_SUMMARY.md)

## Startup Scripts

| Script             | Location           | Purpose                         |
| ------------------ | ------------------ | ------------------------------- |
| `start-all.sh/bat` | `src/`             | Start both frontend and backend |
| `start.sh/bat`     | `src/backend/`     | Start backend server only       |
| `start.sh/bat`     | `src/frontend/`    | Start frontend server only      |
| `test-runner.sh`   | `tests/frontend/`  | Run tests (Linux/Mac) ⭐ NEW    |
| `test-runner.bat`  | `tests/frontend/`  | Run tests (Windows) ⭐ NEW      |

All startup scripts include:
- ✅ Automatic dependency checking
- ✅ Port conflict resolution
- ✅ Cross-platform support (Windows, Linux, macOS)
- ✅ Error handling and status messages
- ✅ Service health checks

## Development

- **Backend**: FastAPI with SQLAlchemy ORM
- **Frontend**: React with Vite
- **Database**: SQLite
- **API Documentation**: Swagger UI automatically generated

### Testing Frameworks

- **Frontend**:
  - Vitest – 單元測試和整合測試
  - Playwright – 真實 E2E 測試 ⭐ NEW
- **Backend**:
  - Pytest – 單元測試和整合測試
- **Test Modes**:
  - Mock – 快速開發測試
  - Real – 真實服務測試
  - Hybrid – 混合模式測試

For detailed setup and troubleshooting, see [`src/frontend/STARTUP_GUIDE.md`](src/frontend/STARTUP_GUIDE.md).

For testing documentation, see [`docs/TESTING_GUIDE.md`](docs/TESTING_GUIDE.md).

---

## Recent Updates

### 🎯 測試系統升級 (2026-05-19)

**新增功能**:
- ✅ 三種測試執行模式：Mock、Real、Hybrid
- ✅ 真實 E2E 測試支援（使用 Playwright）
- ✅ API 調用頻率監控
- ✅ 請求格式驗證
- ✅ 自動服務管理

**解決的問題**:
- ❌ → ✅ 無限請求迴圈檢測
- ❌ → ✅ 組件數據獲取驗證
- ❌ → ✅ Schema 不匹配檢測

**新增檔案**:
- `tests/frontend/e2e/real.e2e.test.ts` – 真實 E2E 測試
- `tests/frontend/playwright.config.ts` – Playwright 配置
- `tests/frontend/test-runner.sh` – 測試執行腳本
- `docs/TESTING_GUIDE.md` – 測試使用指南
- `docs/TEST_MIGRATION_GUIDE.md` – 測試遷移指南

詳細資訊請參��：[測試更新總結](docs/TESTING_UPDATE_SUMMARY.md)

---

## Contributing

This project is used for paradigm comparison and research. Contributions should maintain consistency across implementations.

## License

MIT License - See LICENSE file for details