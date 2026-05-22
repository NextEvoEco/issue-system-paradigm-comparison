---
id: r08-test-real
created: 2026-05-22T12:13:00Z
author: Claude Code
---

# Task Execution Record

## 1. COMMAND INFO

### 1.1 Command

**Command ID**: `test`

**Command Name**: `Run Tests Command`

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

| Rule File     | Full Path                                     |
| ------------- | --------------------------------------------- |
| `base`        | `skills/contract-coding/rules/base.md`        |
| `source_code` | `skills/contract-coding/rules/source_code.md` |
| `test_code`   | `skills/contract-coding/rules/test_code.md`   |

---

## 2. REQUEST

### 2.1 Prompt

```
Execute test suite with real execution mode
```

### 2.2 Parameters

| Parameter          | Value           |
| ------------------ | --------------- |
| `--task_id`        | `r08-test-real` |
| `--target`         | `full`          |
| `--test_level`     | `full`          |
| `--execution_mode` | `real`          |

---

## 3. CONFIGURATION

### 3.1 Config File Location

`skills/contract-coding/config.yaml`

### 3.2 Config Values

```yaml
project:
  mode:
    type: "fullstack"
    single:
      source:
        path: "src"
        language: "typescript"
      tests:
        path: "tests"
        language: "vitest"

  task:
    path: "tasks"
    id_format: "YYYYMMDD-{NN}"

specs:
  path: "specs"
  language: "en"

test:
  execution_mode: "real"
  levels:
    unit: true
    integration: true
    e2e: true

  real_e2e:
    frontend:
      framework: "playwright"
      base_url: "http://localhost:5173"
      browser: "chromium"
      headless: true
      timeout: 30000
      viewport: { "width": 1280, "height": 720 }
      screenshot: "only-on-failure"
      video: "retain-on-failure"

    backend:
      base_url: "http://localhost:8000"
      health_check_path: "/health"
      startup_timeout: 10000
      connection_timeout: 5000
      max_retries: 3
      retry_delay: 1000

    services:
      auto_start: false
      shutdown_after: false
      docker_compose: null
      environment: "development"

    database:
      type: "sqlite"
      connection_url: "sqlite:///./data/test.db"
      cleanup: true
      migrations: true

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

| File         | Path                                          | Description      |
| ------------ | --------------------------------------------- | ---------------- |
| task.md      | `tasks/r08-test-real/task.md`                 | This file        |
| boundary.md  | `tasks/r08-test-real/boundary.md`             | Boundary rules   |
| Rule file(s) | `skills/contract-coding/rules/base.md`        | Execution rule 1 |
| Rule file(s) | `skills/contract-coding/rules/source_code.md` | Execution rule 2 |
| Rule file(s) | `skills/contract-coding/rules/test_code.md`   | Execution rule 3 |

### 4.2 Expected Outputs

| Type        | Path                                               | Description           |
| ----------- | -------------------------------------------------- | --------------------- |
| task        | `tasks/r08-test-real/task.md`                      | Task execution record |
| boundary    | `tasks/r08-test-real/boundary.md`                  | Boundary tracking     |
| test_report | `tasks/r08-test-real/test_report-r08-test-real.md` | Test execution report |