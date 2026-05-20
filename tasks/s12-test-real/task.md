---
id: "s12-test-real"
created: "2026-05-19T09:29:16Z"
author: "Spark Tsai"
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
- `base`
- `source_code`
- `test_code`

**Rule Files List**:

| Rule File       | Full Path                                         |
| --------------- | ------------------------------------------------- |
| `base`          | `.claude/skills/contract-coding/rules/base.md`    |
| `source_code`   | `.claude/skills/contract-coding/rules/source_code.md` |
| `test_code`     | `.claude/skills/contract-coding/rules/test_code.md`   |

---

## 2. REQUEST

### 2.1 Prompt

```
Execute build-context and run-tests stage to execute test suite, fix source code failures iteratively, and generate test execution report.
```

### 2.2 Parameters

| Parameter          | Value           |
| ------------------ | --------------- |
| `--task-id`        | s12-test-real   |
| `--target`         | full            |
| `--test-level`     | full            |
| `--execution-mode` | real            |

---

## 3. CONFIGURATION

### 3.1 Config File Location

`.claude/skills/contract-coding/config.yaml`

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
  execution_mode: "mock"  # overridden by --execution-mode=real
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
      health_check_path: "/api/health"
      startup_timeout: 10000
      connection_timeout: 5000
      max_retries: 3
      retry_delay: 1000

    services:
      auto_start: false
      shutdown_after: false
      environment: "development"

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

| File         | Path                                           | Description      |
| ------------ | ---------------------------------------------- | ---------------- |
| task.md      | `tasks/s12-test-real/task.md`                  | This file        |
| boundary.md  | `tasks/s12-test-real/boundary.md`              | Boundary rules   |
| Rule file(s) | `.claude/skills/contract-coding/rules/base.md` | Execution rule 1 |
| Rule file(s) | `.claude/skills/contract-coding/rules/source_code.md` | Execution rule 2 |
| Rule file(s) | `.claude/skills/contract-coding/rules/test_code.md`   | Execution rule 3 |

### 4.2 Expected Outputs

| Type | Path                  | Description                     |
| ---- | --------------------- | ------------------------------- |
| task | `tasks/s12-test-real/task.md`     | Task record                     |
| boundary | `tasks/s12-test-real/boundary.md` | Compiled contracts              |
| test | `tasks/s12-test-real/test_report-s12-test-real.md` | Test execution report            |
