---
id: "09-test-backend"
created: "2026-05-18T17:30:00Z"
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
| `base`          | `skills/contract-coding/rules/base.md`          |
| `source_code`   | `skills/contract-coding/rules/source_code.md`   |
| `test_code`     | `skills/contract-coding/rules/test_code.md`     |

---

## 2. REQUEST

### 2.1 Prompt

```
Execute backend unit and integration tests, fix source code failures, and generate test execution report.
```

### 2.2 Parameters

| Parameter      | Value              |
| ---------      | -----              |
| `--task-id`    | `09-test-backend`  |
| `--target`     | `backend`          |
| `--test-level` | `unit, integration` |

---

## 3. CONFIGURATION

### 3.1 Config File Location

`skills/contract-coding/config.yaml`

### 3.2 Config Values

```yaml
project:
  mode:
    type: "fullstack"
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

command_stages:
  test:
    stages:
      - build-context
      - run-tests
    rules:
      - base
      - source_code
      - test_code
```

---

## 4. OUTPUT STRUCTURE

### 4.1 Task Files

| File         | Path                                            | Description      |
| ------------ | ----------------------------------------------- | ---------------- |
| task.md      | `task/09-test-backend/task.md`                  | This file        |
| boundary.md  | `task/09-test-backend/boundary.md`              | Boundary rules   |
| Rule file(s) | `skills/contract-coding/rules/base.md`          | Execution rule 1 |
| Rule file(s) | `skills/contract-coding/rules/source_code.md`   | Execution rule 2 |
| Rule file(s) | `skills/contract-coding/rules/test_code.md`     | Execution rule 3 |

### 4.2 Expected Outputs

| Type     | Path                                   | Description              |
| ----     | ----                                   | ----------------------    |
| boundary | `task/09-test-backend/boundary.md`     | Boundary rules           |
| report   | `task/09-test-backend/test_report-09-test-backend.md` | Test execution report |
