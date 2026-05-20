---
id: s07-test_code
created: 2026-05-17
author: Spark Tsai
---

# Task Execution Record

## 1. COMMAND INFO

### 1.1 Command

**Command ID**: `test-code`

**Command Name**: `Generate and Execute Test Code Command`

### 1.2 Execution Stage

**Flow**: `build-context` → `generate-test-code` → `verify-test-code` → `run-tests`

**Stage(s)** (from config.yaml):
- build-context
- generate-test-code
- verify-test-code
- run-tests

### 1.3 Execution Rules

**Rule File(s)** (from config.yaml):
- base
- test_code

**Rule Files List**:

| Rule File | Full Path                                         |
| --------- | ------------------------------------------------- |
| base      | .claude/skills/contract-coding/rules/base.md      |
| test_code | .claude/skills/contract-coding/rules/test_code.md |

---

## 2. REQUEST

### 2.1 Prompt

```
Generate test code from docs/01-init.md, specs/srs.md, and specs/sts.md

Input files:
- docs/01-init.md (project initialization)
- specs/srs.md (SRS requirements)
- specs/sts.md (STS test specification)
Project: Issue Management System - Contract Coding Skill Sample Project
```

### 2.2 Parameters

| Parameter      | Value                                         |
| -------------- | --------------------------------------------- |
| `--task_id`    | `s07-test_code`                               |
| `--file`       | `docs\01-init.md, specs\srs.md, specs\sts.md` |
| `--target`     | `full` (default)                              |
| `--test-level` | `full` (default)                              |

---

## 3. CONFIGURATION

### 3.1 Config File Location

`.claude/skills/contract-coding/config.yaml`

### 3.2 Config Values

```yaml
project:
  mode:
    type: "fullstack"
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

mock:
  frontend:
    directory: "tests/frontend/mocks"
    files:
      api: "api.*"
      router: "router.*"
      state: "state.*"
      app: "app.*"
  backend:
    directory: "tests/backend/mocks"
    files:
      database: "database.*"
      services: "services.*"
      middleware: "middleware.*"
      app: "app.*"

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
```

---

## 4. INPUT SPECIFICATIONS

### 4.1 Upstream Documents

| File | Path           | Description                    |
| ---- | -------------- | ------------------------------ |
| SRS  | `specs/srs.md` | Requirements specification     |
| SDS  | `specs/sds.md` | Design specification           |
| CAS  | `specs/cas.md` | Architecture specification     |
| CIS  | `specs/cis.md` | Conceptual implementation spec |
| STS  | `specs/sts.md` | Test specification             |
| CSS  | `specs/css.md` | Coding structure specification |

### 4.2 Upstream Trace IDs

**SRS Trace IDs** (37 requirements):
- FR-ISSUE-001 to FR-ISSUE-007 (Issue Management)
- FR-AUTH-001 to FR-AUTH-004 (Authentication)
- FR-COMMENT-001 to FR-COMMENT-002 (Comments)
- NFR-PERF-001 to NFR-PORT-001 (Non-Functional Requirements)
- BR-ISSUE-001 to BR-AUTH-002 (Business Rules)
- UI-ISSUE-001 to DATA-COMMENT-001 (Interface Requirements)

**SDS Trace IDs** (25 design items):
- SDS-OVW-001 to SDS-OVW-003 (System Overview)
- SDS-DES-FE-001 to SDS-DES-FE-004 (Frontend Design)
- SDS-DES-BE-001 to SDS-DES-BE-005 (Backend Design)
- SDS-DES-DB-001 to SDS-DES-DB-002 (Database Design)
- SDS-INT-API-001 to SDS-INT-DB-001 (Interface Specifications)
- SDS-XCUT-SEC-001 to SDS-XCUT-CORS-001 (Cross-Cutting Concerns)
- SDS-ERR-FE-001 to SDS-ERR-DB-001 (Error Handling)
- SDS-OPS-DEV-001 to SDS-OPS-DEP-001 (Operations and Deployment)

**CAS Trace IDs** (29 constraints):
- CAS-AC-001 to CAS-AC-007 (Architecture Constraints)
- CAS-DC-001 to CAS-DC-005 (Design Constraints)
- CAS-TC-001 to CAS-TC-006 (Technology Constraints)
- CAS-IC-001 to CAS-IC-005 (Integration Constraints)
- CAS-INT-001 to CAS-INT-006 (Interface Architecture)

**CIS Trace IDs** (15 conceptual decisions):
- DC-AUTH-001 to DC-AUTH-002 (Authentication Decisions)
- DC-ISSUE-001 to DC-ISSUE-004 (Issue Management Decisions)
- DC-COMMENT-001 to DC-COMMENT-002 (Comment Decisions)
- DC-STATE-001 to DC-STATE-002 (State Management Decisions)
- DC-DATA-001 to DC-DATA-002 (Data Integrity Decisions)
- DC-ERROR-001 to DC-ERROR-003 (Error Handling Decisions)

**STS Trace IDs** (56 test cases):
- STS-TC-UNIT-001 to STS-TC-UNIT-024 (Unit Tests)
- STS-TC-INT-001 to STS-TC-INT-017 (Integration Tests)
- STS-TC-E2E-001 to STS-TC-E2E-021 (E2E Tests)

**CSS Trace IDs** (79 structural elements):
- PK-FE-001 to PK-FE-TYPE-001 (Frontend Packages)
- PK-BE-001 to PK-BE-DB-001 (Backend Packages)
- CL-FE-COMMON-001 to CL-FE-ISSUE-005 (Frontend Classes)
- CL-BE-CORE-001 to CL-BE-SERVICE-004 (Backend Classes)
- FN-FE-CORE-001 to FN-FE-STATE-002 (Frontend Functions)
- FN-BE-DB-001 to FN-BE-API-009 (Backend Functions)
- FL-FE-001 to FL-FE-008 (Frontend Files)
- FL-BE-001 to FL-BE-020 (Backend Files)

---

## 5. OUTPUT STRUCTURE

### 5.1 Task Files

| File        | Path                              | Description    |
| ----------- | --------------------------------- | -------------- |
| task.md     | `tasks/s07-test_code/task.md`     | This file      |
| boundary.md | `tasks/s07-test_code/boundary.md` | Boundary rules |

### 5.2 Expected Outputs

| Type   | Path                                 | Description           |
| ------ | ------------------------------------ | --------------------- |
| tests  | `tests/frontend/**/*.test.ts`        | Frontend test files   |
| tests  | `tests/backend/**/*.test.py`         | Backend test files    |
| mocks  | `tests/frontend/mocks/*.*`           | Frontend mock files   |
| mocks  | `tests/backend/mocks/*.*`            | Backend mock files    |
| setup  | `tests/frontend/setup.ts`            | Frontend test setup   |
| setup  | `tests/backend/setup.py`             | Backend test setup    |
| report | `tasks/s07-test_code/test_report.md` | Test execution report |
