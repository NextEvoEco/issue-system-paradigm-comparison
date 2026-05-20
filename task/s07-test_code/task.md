---
id: s07-test_code
created: 2026-05-15
author: Claude Code
---

# Task Execution Record

## 1. COMMAND INFO

### 1.1 Command

**Command ID**: `test-code`

**Command Name**: `Test Code Command`

### 1.2 Execution Stage

**Flow**: `build-context` → `generate-test-code` → `verify-test-code` → `run-tests`

**Stage(s)** (from command documentation):
- build-context         # produce task.md, boundary.md
- generate-test-code    # generate tests/
- verify-test-code      # validate syntax and structure
- run-tests             # execute suite, fix errors, report

### 1.3 Execution Rules

**Rule File(s)** (from config.yaml):
- base
- test_code

**Rule Files List**:

| Rule File | Full Path                                 |
| --------- | ----------------------------------------- |
| base      | skills/contract-coding/rules/base.md      |
| test_code | skills/contract-coding/rules/test_code.md |

---

## 2. REQUEST

### 2.1 Prompt

```
Execute complete test pipeline: build-context → generate-test-code → verify-test-code → run-tests.

Generate tests at three levels (unit, integration, e2e) with mock implementations, verify executability, run test suite, and auto-fix errors.
```

### 2.2 Parameters

| Parameter   | Value         |
| ----------- | ------------- |
| `--task_id` | s07-test_code |
| `specs`     | specs\sts.md  |

---

## 3. CONFIGURATION

### 3.1 Config File Location

`skills/contract-coding/config.yaml`

### 3.2 Config Values

```yaml
project:
  paths:
    specs_dir: "specs"
    source_dir: "src"
    tests_dir: "tests"

  language:
    specs: "en"
    source: "typescript"
    test: "auto"

command_stages:
  test-code:
    stages:
      - build-context
      - generate-test-code
    rules:
      - base
      - test_code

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
```

---

## 4. OUTPUT STRUCTURE

### 4.1 Task Files

| File         | Path                                      | Description      |
| ------------ | ----------------------------------------- | ---------------- |
| task.md      | task/s07-test_code/task.md                | This file        |
| boundary.md  | task/s07-test_code/boundary.md            | Boundary rules   |
| Rule file(s) | skills/contract-coding/rules/base.md      | Execution rule 1 |
| Rule file(s) | skills/contract-coding/rules/test_code.md | Execution rule 2 |

### 4.2 Expected Outputs

| Type       | Path                                                                         | Description          |
| ---------- | ---------------------------------------------------------------------------- | -------------------- |
| Task       | task/s07-test_code/task.md                                                   | Execution summary    |
| Boundary   | task/s07-test_code/boundary.md                                               | Actual scope         |
| Tests      | tests/**/*.unit.test.*, tests/**/*.integration.test.*, tests/**/*.e2e.test.* | Generated tests      |
| Mocks      | tests/mocks/*.*                                                              | Mock implementations |
| Setup      | tests/setup.*                                                                | Test configuration   |
| Validation | tests/.validation-report.md                                                  | Validation results   |
| Results    | tests/.test-results.txt                                                      | Test results         |
