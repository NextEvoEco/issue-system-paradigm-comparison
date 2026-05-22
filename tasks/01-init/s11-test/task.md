---
id: "s11-test"
created: "2026-05-19T08:40:00Z"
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
Execute full stack tests (frontend + backend) with all test levels (unit, integration, e2e), fix source code failures iteratively, and generate comprehensive test execution report with full traceability to STS Test Case IDs.
```

### 2.2 Parameters

| Parameter       | Value                |
| --------------- | -------------------- |
| `--task-id`     | `s11-test`           |
| `--target`      | `full`               |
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

  backend:
    source:
      path: "src/backend"
      language: "python"
    tests:
      path: "tests/backend"
      language: "pytest"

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
| task.md      | `tasks/s11-test/task.md`                      | This file        |
| boundary.md  | `tasks/s11-test/boundary.md`                  | Boundary rules   |
| Rule file(s) | `skills/contract-coding/rules/base.md`        | Execution rule 1 |
| Rule file(s) | `skills/contract-coding/rules/source_code.md` | Execution rule 2 |
| Rule file(s) | `skills/contract-coding/rules/test_code.md`   | Execution rule 3 |

### 4.2 Expected Outputs

| Type    | Path                              | Description                |
| ------- | --------------------------------- | -------------------------- |
| task    | `tasks/s11-test/task.md`          | Task execution record      |
| boundary| `tasks/s11-test/boundary.md`      | Boundary scope tracking    |
| report  | `tasks/s11-test/test_report-s11-test.md` | Test execution report |

### 4.3 Test Configuration

- **Target**: Full Stack (Frontend + Backend)
- **Test Levels**: Unit, Integration, E2E (all enabled)
- **Frontend Framework**: Vitest (TypeScript)
- **Backend Framework**: pytest (Python)
- **Frontend Path**: `src/frontend` / `tests/frontend`
- **Backend Path**: `src/backend` / `tests/backend`
- **Language**: TypeScript (Frontend), Python (Backend)
- **Pass Rate Target**: 95% (minimum)
