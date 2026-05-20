---
id: s04-cas
created: 2026-05-15
author: Claude Code
---

# Task Execution Record

## 1. COMMAND INFO

### 1.1 Command

**Command ID**: `cas-spec`

**Command Name**: Generate CAS Specification Command

### 1.2 Execution Stage

**Flow**: `build-context` → `generate-cas-spec`

**Stage(s)** (from config.yaml):
- build-context
- generate-cas-spec

### 1.3 Execution Rules

**Rule File(s)** (from config.yaml):
- base
- spec

**Rule Files List**:

| Rule File | Full Path                            |
| --------- | ------------------------------------ |
| base      | skills/contract-coding/rules/base.md |
| spec      | skills/contract-coding/rules/spec.md |

---

## 2. REQUEST

### 2.1 Prompt

```
Generate Coding Architecture Specification (CAS) for Issue Management System
Based on: docs/01-init.md, specs/srs.md, specs/sds.md
```

### 2.2 Parameters

| Parameter       | Value                                         |
| --------------- | --------------------------------------------- |
| `--task_id`     | `s04-cas`                                     |
| `--input_files` | `docs\01-init.md, specs\srs.md, specs\sds.md` |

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
  cas-spec:
    stages:
      - build-context
      - generate-cas-spec
    rules:
      - base
      - spec
```

---

## 4. OUTPUT STRUCTURE

### 4.1 Task Files

| File         | Path                                   | Description      |
| ------------ | -------------------------------------- | ---------------- |
| task.md      | `task/s04-cas/task.md`                 | This file        |
| boundary.md  | `task/s04-cas/boundary.md`             | Boundary rules   |
| Rule file(s) | `skills/contract-coding/rules/base.md` | Execution rule 1 |
| Rule file(s) | `skills/contract-coding/rules/spec.md` | Execution rule 2 |

### 4.2 Expected Outputs

| Type | Path           | Description                |
| ---- | -------------- | -------------------------- |
| spec | `specs/cas.md` | CAS specification document |
