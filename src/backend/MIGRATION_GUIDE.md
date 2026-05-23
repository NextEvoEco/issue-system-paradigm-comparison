# 資料庫異動指南

## 概述

當資料庫結構發生變更時，您需要執行資料庫遷移腳本來更新現有的資料庫，同時保留現有數據。

## 使用方式

### 1. 自動遷移（推薦）

```bash
cd src/backend
python migrate_database.py
```

此命令會：
- 自動備份現有資料庫
- 檢查並新增缺失的欄位
- 更新現有數據的預設值
- 驗證遷移結果

### 2. 跳過備份（不推薦）

```bash
python migrate_database.py --no-backup
```

⚠️ **警告**：跳過備份可能導致數據丟失，僅在開發環境中使用。

## 遷移內容

### User 表格異動

本次版本主要更新使用者管理相關功能，新增以下欄位：

1. **email** (VARCHAR(255))
   - 用戶電子郵件地址
   - 唯一值，可選填
   - 建立索引以提升查詢效能

2. **status** (VARCHAR(20))
   - 帳號狀態：'active' 或 'inactive'
   - 預設值為 'active'
   - 現有用戶會自動設為 'active'

3. **updated_at** (TIMESTAMP)
   - 記錄最後更新時間
   - 自動更新時間戳

4. **deleted_at** (TIMESTAMP)
   - 軟刪除支援
   - 為 NULL 表示帳號正常
   - 有值表示帳號已被軟刪除

## 備份檔案

遷移腳本會自動創建備份檔案，命名格式：
```
issue_system_backup_YYYYMMDD_HHMMSS.db
```

備份檔案位於 `data/` 目錄中。

## 驗證遷移結果

遷移完成後，腳本會自動驗證：
- ✅ 所有必須欄位是否存在
- ✅ 現有用戶數量
- ✅ 資料完整性

## 故障排除

### 1. 遷移失敗

如果遷移過程中出現錯誤：
1. 檢查錯誤訊息
2. 確認您有 `data/` 目錄的寫入權限
3. 從備份檔案恢復（如果可用）

### 2. 恢復備份

```bash
cd data
cp issue_system_backup_YYYYMMDD_HHMMSS.db issue_system.db
```

### 3. 重新初始化

如果遷移失敗且無法恢復，可以重新初始化資料庫：

```bash
cd src/backend
python -c "from app.db.base import drop_db, init_db; drop_db(); init_db()"
```

⚠️ **注意**：重新初始化會清除所有數據！

## 開發流程

建議的開發流程：

1. **修改資料庫模型** (`app/models/*.py`)
2. **測試遷移腳本** (`migrate_database.py`)
3. **驗證功能正常**
4. **更新相關文檔**

## 相關檔案

- `app/models/user.py` - 使用者資料庫模型
- `app/db/base.py` - 資料庫初始化
- `migrate_database.py` - 遷移腳本
- `data/issue_system.db` - 資料庫檔案

## 技術細節

### SQLite 限制

由於 SQLite 的 `ALTER TABLE` 限制，我們只能：
- ✅ 新增欄位
- ✅ 新增索引
- ❌ 刪除欄位（需要重建表格）
- ❌ 修改欄位類型（需要重建表格）

### 軟刪除

本系統採用軟刪除機制：
- 不實際刪除使用者記錄
- 設定 `deleted_at` 時間戳
- 查詢時過濾已刪除記錄

這樣可以：
- 保留數據歷史
- 支援數據恢復
- 維護資料完整性

## 支援

如有問題，請查看：
- 專案文檔：`docs/`
- 錯誤日誌：檢查終端機輸出
- Issue 追蹤：專案的 issue tracking 系統