---
id: "s10-test-frontend"
created: "2026-05-19T12:00:00Z"
author: "Claude Code"
---

# Task Execution Record

## 1. COMMAND INFO

### 1.1 Command

**Command ID**: `test`

**Command Name**: `Run Tests`

### 1.2 Execution Stage

**Flow**: `build-context` → `run-tests`

**Stage(s)** (from config.yaml):
- build-context
- run-tests

### 1.3 Execution Rules

**Rule File(s)** (from config.yaml):
- base
- source_code
- test_code

**Rule Files List**:

| Rule File       | Full Path                                       |
| --------------- | ----------------------------------------------- |
| base            | `skills/contract-coding/rules/base.md`          |
| source_code     | `skills/contract-coding/rules/source_code.md`   |
| test_code       | `skills/contract-coding/rules/test_code.md`     |

---

## 2. REQUEST

### 2.1 Prompt

```
Execute frontend unit, integration, and e2e tests, fix source code failures iteratively, and generate test execution report with full traceability to STS Test Case IDs.
```

### 2.2 Parameters

| Parameter       | Value               |
| --------------- | ------------------- |
| `--task-id`     | `s10-test-frontend` |
| `--target`      | `frontend`          |
| `--test-level`  | `unit, integration, e2e` |

---

## 3. CONFIGURATION

### 3.1 Config File Location

`skills/contract-coding/config.yaml`

### 3.2 Config Values

```yaml
project:
  mode:
    type: "fullstack"
  
  frontend:
    source:
      path: "src/frontend"
      language: "typescript"
    tests:
      path: "tests/frontend"
      language: "vitest"
  
  task:
    path: "tasks"

specs:
  path: "specs"
  language: "en"

test:
  levels:
    unit: true
    integration: true
    e2e: true
  
  retry:
    enabled: true
    max_retries: 3
    retry_on_failure: true
    retry_delay: 1000
    exponential_backoff: false

quality:
  thresholds:
    test_pass_rate:
      pass: 95
      warning: 85
    test_coverage:
      pass: 90
      warning: 70
```

---

## 4. OUTPUT STRUCTURE

### 4.1 Task Files

| File         | Path                                          | Description      |
| ------------ | --------------------------------------------- | ---------------- |
| task.md      | `tasks/s10-test-frontend/task.md`             | This file        |
| boundary.md  | `tasks/s10-test-frontend/boundary.md`         | Boundary rules   |
| Rule file(s) | `skills/contract-coding/rules/base.md`        | Execution rule 1 |
| Rule file(s) | `skills/contract-coding/rules/source_code.md` | Execution rule 2 |
| Rule file(s) | `skills/contract-coding/rules/test_code.md`   | Execution rule 3 |

### 4.2 Expected Outputs

| Type    | Path                                    | Description                |
| ------- | --------------------------------------- | -------------------------- |
| task    | `tasks/s10-test-frontend/task.md`       | Task execution record      |
| boundary| `tasks/s10-test-frontend/boundary.md`   | Boundary scope tracking    |
| report  | `tasks/s10-test-frontend/test_report-s10-test-frontend.md` | Test execution report      |

### 4.3 Test Configuration

- **Target**: Frontend only
- **Test Levels**: Unit, Integration, E2E (all enabled)
- **Test Framework**: Vitest
- **Source Path**: `src/frontend`
- **Test Path**: `tests/frontend`
- **Language**: TypeScript
- **Pass Rate Target**: 95% (minimum)
