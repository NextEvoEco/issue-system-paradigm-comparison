---
id: r03-cis
created: 2026-05-22
author: Spark Tsai
---

# Task Execution Record

## 1. COMMAND INFO

### 1.1 Command

**Command ID**: `cis-spec`

**Command Name**: Generate CIS Specification

### 1.2 Execution Stage

**Flow**: `build-context` → `generate-cis-spec`

**Stage(s)** (from config.yaml):
- build-context
- generate-cis-spec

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
Refactor the CIS specification to align with the latest contract-coding-skill template.
Update component implementation details and interfaces only.
Do NOT generate or modify any source code. Output changes to specs/cis.md only.
```

### 2.2 Parameters

| Parameter   | Value   |
| ----------- | ------- |
| `--task-id` | r03-cis |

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

specs:
  path: "specs"
  language: "en"

command_stages:
  cis-spec:
    stages:
      - build-context
      - generate-cis-spec
    rules:
      - base
      - spec
```

---

## 4. OUTPUT STRUCTURE

### 4.1 Task Files

| File         | Path                                 | Description      |
| ------------ | ------------------------------------ | ---------------- |
| task.md      | tasks/r03-cis/task.md                | This file        |
| boundary.md  | tasks/r03-cis/boundary.md            | Boundary rules   |
| Rule file(s) | skills/contract-coding/rules/base.md | Execution rule 1 |
| Rule file(s) | skills/contract-coding/rules/spec.md | Execution rule 2 |

### 4.2 Expected Outputs

| Type | Path         | Description                |
| ---- | ------------ | -------------------------- |
| spec | specs/cis.md | CIS specification document |
