---
id: r01-sds
created: 2026-05-21
author: Spark Tsai
---

# Task Execution Record

## 1. COMMAND INFO

### 1.1 Command

**Command ID**: `sds-spec`

**Command Name**: `Generate SDS Specification Command`

### 1.2 Execution Stage

**Flow**: `build-context` → `generate-sds-spec`

**Stage(s)** (from config.yaml):
- build-context
- generate-sds-spec

### 1.3 Execution Rules

**Rule File(s)** (from config.yaml):
- base
- spec

**Rule Files List**:

| Rule File | Full Path                              |
| --------- | -------------------------------------- |
| `base`    | `skills/contract-coding/rules/base.md` |
| `spec`    | `skills/contract-coding/rules/spec.md` |

---

## 2. REQUEST

### 2.1 Prompt

```
Refactor the SDS specification to align with the latest contract-coding-skill template.
Update section structure, traceability IDs, and design documentation only.
Do NOT generate or modify any source code. Output changes to specs/sds.md only.
```

### 2.2 Parameters

| Parameter   | Value                        |
| ----------- | ---------------------------- |
| `--task_id` | `r01-sds`                    |
| `--prompt`  | `Refactor SDS specification` |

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

command_stages:
  sds-spec:
    stages:
      - build-context
      - generate-sds-spec
    rules:
      - base
      - spec
```

---

## 4. OUTPUT STRUCTURE

### 4.1 Task Files

| File         | Path                                   | Description      |
| ------------ | -------------------------------------- | ---------------- |
| task.md      | `tasks/r01-sds/task.md`                | This file        |
| boundary.md  | `tasks/r01-sds/boundary.md`            | Boundary rules   |
| Rule file(s) | `skills/contract-coding/rules/base.md` | Execution rule 1 |
| Rule file(s) | `skills/contract-coding/rules/spec.md` | Execution rule 2 |

### 4.2 Expected Outputs

| Type | Path           | Description                |
| ---- | -------------- | -------------------------- |
| spec | `specs/sds.md` | SDS specification document |
