---
id: s08-source_code
created: 2026-05-17T11:04:00Z
author: Spark Tsai
---

# Task Execution Record

## 1. COMMAND INFO

### 1.1 Command

**Command ID**: `source-code`

**Command Name**: `Source Code Command`

### 1.2 Execution Stage

**Flow**: `build-context` → `generate-source-code`

**Stage(s)** (from config.yaml):
- build-context
- generate-source-code

### 1.3 Execution Rules

**Rule File(s)** (from config.yaml):
- base
- source_code

**Rule Files List**:

| Rule File     | Full Path                                     |
| ------------- | --------------------------------------------- |
| `base`        | `skills/contract-coding/rules/base.md`        |
| `source_code` | `skills/contract-coding/rules/source_code.md` |

---

## 2. REQUEST

### 2.1 Prompt

```
Generate source code for Issue Management System based on specifications (SDS, CAS, CIS, CSS) and test requirements.
```

### 2.2 Parameters

| Parameter   | Value                                                    |
| ----------- | -------------------------------------------------------- |
| `--task_id` | `s08-source_code`                                        |
| `<args>`    | `specs\sds.md, specs\cas.md, specs\cis.md, specs\css.md` |

---

## 3. CONFIGURATION

### 3.1 Config File Location

`skills/contract-coding/config.yaml`

### 3.2 Config Values

```yaml
project:
  mode:
    type: "fullstack"

  paths:
    specs_dir: "specs"
    source_dir: "src"
    tests_dir: "tests"

  language:
    specs: "en"
    source:
      frontend: "typescript"
      backend: "python"
    test:
      frontend: "vitest"
      backend: "pytest"

command_stages:
  source-code:
    stages:
      - build-context
      - generate-source-code
    rules:
      - base
      - source_code

specs:
  path: "specs"
  language: "en"
```

---

## 4. OUTPUT STRUCTURE

### 4.1 Task Files

| File         | Path                                          | Description      |
| ------------ | --------------------------------------------- | ---------------- |
| task.md      | `task/s08-source_code/task.md`                | This file        |
| boundary.md  | `task/s08-source_code/boundary.md`            | Boundary rules   |
| Rule file(s) | `skills/contract-coding/rules/base.md`        | Execution rule 1 |
| Rule file(s) | `skills/contract-coding/rules/source_code.md` | Execution rule 2 |

### 4.2 Expected Outputs

| Type | Path               | Description              |
| ---- | ------------------ | ------------------------ |
| spec | `specs/sds.md`     | Software Design Spec     |
| spec | `specs/cas.md`     | Coding Architecture Spec |
| spec | `specs/cis.md`     | Conceptual Impl Spec     |
| spec | `specs/css.md`     | Coding Structure Spec    |
| code | `src/frontend/*`   | Frontend source code     |
| code | `src/backend/*`    | Backend source code      |
| test | `tests/frontend/*` | Frontend test code       |
| test | `tests/backend/*`  | Backend test code        |
