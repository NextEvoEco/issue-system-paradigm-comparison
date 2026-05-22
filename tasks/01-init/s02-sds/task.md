---
id: s02-sds
created: 2026-05-17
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

| Rule File | Full Path                            |
| --------- | ------------------------------------ |
| base      | skills/contract-coding/rules/base.md |
| spec      | skills/contract-coding/rules/spec.md |

---

## 2. REQUEST

### 2.1 Prompt

```
Generate SDS specification from docs/01-init.md and specs/srs.md

Input files:
- docs/01-init.md (project initialization)
- specs/srs.md (SRS requirements)
Project: Issue Management System - Contract Coding Skill Sample Project
```

### 2.2 Parameters

| Parameter   | Value                           |
| ----------- | ------------------------------- |
| `--task_id` | `s02-sds`                       |
| `--file`    | `docs\01-init.md, specs\srs.md` |

---

## 3. CONFIGURATION

### 3.1 Config File Location

`skills/contract-coding/config.yaml`

### 3.2 Config Values

```yaml
project:
  mode:
    type: "separated"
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

test:
  levels:
    unit: true
    integration: true
    e2e: true
```

---

## 4. INPUT SPECIFICATIONS

### 4.1 SRS Document

| File | Path           | Description       |
| ---- | -------------- | ----------------- |
| SRS  | `specs/srs.md` | Requirements spec |

### 4.2 SRS Trace IDs (Upstream)

**Functional Requirements (13)**:
- FR-ISSUE-001 to FR-ISSUE-007: Issue Management
- FR-AUTH-001 to FR-AUTH-004: Authentication
- FR-COMMENT-001 to FR-COMMENT-002: Comment System

**Non-Functional Requirements (9)**:
- NFR-PERF-001, NFR-PERF-002: Performance
- NFR-SEC-001 to NFR-SEC-003: Security
- NFR-REL-001, NFR-REL-002: Reliability
- NFR-USB-001, NFR-USB-002: Usability
- NFR-MAINT-001: Maintainability
- NFR-PORT-001: Portability

**Business Rules (5)**: BR-ISSUE-001 to BR-AUTH-002

**Interface Requirements (10)**: UI, API, Data requirements

---

## 5. OUTPUT STRUCTURE

### 5.1 Task Files

| File        | Path                        | Description    |
| ----------- | --------------------------- | -------------- |
| task.md     | `tasks/s02-sds/task.md`     | This file      |
| boundary.md | `tasks/s02-sds/boundary.md` | Boundary rules |

### 5.2 Expected Outputs

| Type | Path           | Description  |
| ---- | -------------- | ------------ |
| spec | `specs/sds.md` | SDS document |
