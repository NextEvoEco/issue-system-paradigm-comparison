---
id: "10"
created: "2026-05-23T15:10:00Z"
author: "Spark Tsai"
command: "test-code"
git_hash: "a4d77e9"
---

# Task Execution Record

## 1. COMMAND INFO

### 1.1 Command

**Command ID**: `test-code`

**Command Name**: `Test Code Generation and Execution`

### 1.2 Execution Stage

**Flow**: `build-context` → `generate-test-code` → `verify-test-code` → `run-tests`

**Stage(s)** (from config.yaml):
- build-context
- generate-test-code
- verify-test-code
- run-tests

### 1.3 Execution Rules

**Rule File(s)** (from config.yaml):
- base.md
- test_code.md

**Rule Files List**:

| Rule File       | Full Path                                       |
| --------------- | ----------------------------------------------- |
| base.md         | .claude/skills/contract-coding/rules/base.md    |
| test_code.md    | .claude/skills/contract-coding/rules/test_code.md |

---

## 2. REQUEST

### 2.1 Prompt

```
Execute complete test pipeline: build-context → generate-test-code → verify-test-code → run-tests.

Generate tests at three levels (unit, integration, e2e) with mock implementations, verifies executability, runs test suite, and auto-fixes errors.

Target: Task ID 10, STS specification: specs\sts.md
```

### 2.2 Parameters

| Parameter      | Value            |
| -------------- | ---------------- |
| `--task_id`    | `10`             |
| `specs\sts.md` | `specs\sts.md`   |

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
    path: "tasks/03-user"
    filename:
      task: "{task-id}_task.md"
      boundary: "{task-id}_boundary.md"
    id_format: "{git_hash8}"

specs:
  path: "specs"
  language: "en"

quality:
  thresholds:
    source_coverage:
      pass: 80
      warning: 60
    test_coverage:
      pass: 90
      warning: 70
    test_pass_rate:
      pass: 95
      warning: 85
    traceability:
      pass: 95
      warning: 80

mock:
  single:
    directory: "tests/mocks"
    files:
      database: "database.*"
      services: "services.*"
      middleware: "middleware.*"
      api: "api.*"
      router: "router.*"
      app: "app.*"

test:
  execution_mode: "hybrid"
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
  test-code:
    stages:
      - build-context
      - generate-test-code
      - verify-test-code
      - run-tests
    rules:
      - base
      - test_code
```

---

## 4. OUTPUT STRUCTURE

### 4.1 Task Files

| File         | Path                                            | Description      |
| ------------ | ----------------------------------------------- | ---------------- |
| task.md      | tasks/03-user/10_task.md                        | This file        |
| boundary.md  | tasks/03-user/10_boundary.md                    | Boundary rules   |
| Rule file(s) | .claude/skills/contract-coding/rules/base.md    | Execution rule 1 |
| Rule file(s) | .claude/skills/contract-coding/rules/test_code.md | Execution rule 2 |

### 4.2 Expected Outputs

| Type    | Path                            | Description                    |
| ------- | ------------------------------- | ------------------------------ |
| task    | tasks/03-user/10_task.md        | Task execution record          |
| boundary| tasks/03-user/10_boundary.md    | Boundary scope record          |
| tests   | tests/unit/*.unit.test.*        | Unit test files                |
| tests   | tests/integration/*.integration.test.* | Integration test files   |
| tests   | tests/e2e/*.e2e.test.*          | E2E test files                 |
| mocks   | tests/mocks/*.*                 | Mock implementations           |
| setup   | tests/setup.*                   | Test framework configuration   |

---

## 5. TRACEABILITY

### 5.1 Input Specifications

| Specification | Location          | Version |
| ------------- | ----------------- | ------- |
| STS           | specs/sts.md      | 1.7     |
| CIS           | specs/cis.md      | 2.1     |
| SRS           | specs/srs.md      | 1.1     |
| SDS           | specs/sds.md      | 2.1     |
| CAS           | specs/cas.md      | 2.1     |
| CSS           | specs/css.md      | 2.1     |

### 5.2 Test Coverage Requirements

From STS v1.7:
- **Unit Tests**: 72 test cases (STS-TC-UNIT-001 to STS-TC-UNIT-072)
- **Integration Tests**: 32 test cases (STS-TC-INT-001 to STS-TC-INT-032)  
- **E2E Tests**: 12 test cases (STS-TC-E2E-001 to STS-TC-E2E-012)

Total: **116 test cases**

---