# GOAL.md

## 1. Objective

建立一個**最小可用 Issue 管理系統**，包含基本 Issue 管理與登入功能，能支援日常開發與使用。

---

## 2. Scope Definition

### 2.1 In Scope

#### A. Issue Management

* 建立 Issue
* 編輯 Issue
* 刪除 Issue
* 查看 Issue

---

#### B. Issue Fields

* title
* description
* status
* priority
* assignee
* reporter

---

#### C. Issue Status

* Open
* In Progress
* Done

---

#### D. Login System

系統需提供基本登入功能：

* 使用帳號 / 密碼登入
* 使用 Session-based authentication
* 登入後維持 session
* 提供登出功能

##### User Model

* id
* username
* password

##### Login Flow

* POST /login
* 驗證成功後建立 session
* 導向系統首頁

---

#### E. Issue List

* 顯示所有 Issue
* 可依 status 篩選
* 可依 title 搜尋

---

#### F. Issue Detail

* 顯示 Issue 詳細內容
* 顯示所有 comments

---

#### G. Comment System

* 可新增 comment
* 顯示 comment（包含作者與時間）

---

### 2.2 Optional Scope

* Issue Relation（blocks / related）
* Tag / Label（純文字）
* Priority（Low / Medium / High）

---

## 3. Out of Scope

以下功能不在本系統範圍內：

### Authentication

* RBAC / 權限控制
* 多角色系統
* Token-based authentication（如 JWT）
* OAuth / 第三方登入
* Token refresh 機制

---

### System Design

* 複雜架構設計（如 Clean Architecture）
* Dependency Injection

---

### Workflow

* Workflow Engine
* Approval flow
* 自動化規則（auto assign / transition）

---

### Audit / Logging

* Audit Log（變更歷史）
* 操作追蹤機制

---

## 4. System Characteristics

* 系統以簡單直接為原則實作
* 不強制欄位格式或輸入限制
* 資料可被直接修改與覆寫
* 不保留歷史版本

---

## 5. Data Model

### User

* id
* username
* password

---

### Issue

* id
* title
* description
* status
* priority
* assignee_id
* reporter_id
* created_at
* updated_at

---

### Comment

* id
* issue_id
* user_id
* content
* created_at

---

### IssueRelation（optional）

* from_issue_id
* to_issue_id
* type

---

## 6. UI Requirements

### 6.1 Login Page

* username / password 輸入欄位
* login button

---

### 6.2 Issue List Page

* 顯示 Issue 列表（table）
* 提供 filter（status）
* 提供 search（title）

---

### 6.3 Issue Detail Page

* 顯示 Issue 詳細內容
* 顯示 comments
* 可新增 comment

---

### 6.4 Issue Form Page

* 建立 Issue
* 編輯 Issue

---

## 7. Success Criteria

* 使用者可成功登入與登出
* Issue 可正常建立、修改、刪除與查看
* Comment 可正常新增與顯示
* 系統可穩定運作於基本使用情境

---

## 8. Implementation Constraint

建議技術：

* Backend: Node.js (Express)
* Frontend: EJS + Bootstrap
* Session: express-session
* Database: SQLite

---

## 9. Summary

本系統為一個**簡單、直接、可運作的 Issue 管理系統**，提供基本功能以支援日常使用需求。
