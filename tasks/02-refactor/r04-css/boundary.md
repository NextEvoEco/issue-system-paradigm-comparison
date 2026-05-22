---
id: r04-css
created: 2026-05-22
author: Spark Tsai
---

# Task Boundary Record

## build-context

### Visible Scope

This scope defines what is currently visible/in-scope for this stage execution.

**Trace IDs**:
```
None (context building stage)
```

---

### Expected Scope

This scope defines what should be produced/completed by this stage.

**Trace IDs**:
```
task.md - Task execution record
boundary.md - This file with scope definitions
```

---

### Actual Scope

This scope defines what was actually produced/completed during stage execution.

Each trace ID should be annotated with its change nature: `[create]`, `[update]`, or `[delete]`.

**Trace IDs**:
```
[create] task.md - Task execution record for r04-css
[create] boundary.md - Boundary rules file for r04-css
```

---

## generate-css-spec

### Visible Scope

This scope defines what is currently visible/in-scope for this stage execution.

**Trace IDs**:
```
Existing CSS specification (specs/css.md v1.0)
SRS specification (specs/srs.md)
SDS specification (specs/sds.md v2.0)
CAS specification (specs/cas.md v2.0)
CIS specification (specs/cis.md v2.0)
```

---

### Expected Scope

This scope defines what should be produced/completed by this stage.

**Trace IDs**:
```
PK-FE-<001-N> - Frontend package structures
PK-BE-<001-N> - Backend package structures
CL-FE-<001-N> - Frontend class structures
CL-BE-<001-N> - Backend class structures
FN-FE-<001-N> - Frontend function structures
FN-BE-<001-N> - Backend function structures
FL-FE-<001-N> - Frontend file structures
FL-BE-<001-N> - Backend file structures
```

---

### Actual Scope

This scope defines what was actually produced/completed during stage execution.

Each trace ID should be annotated with its change nature: `[create]`, `[update]`, or `[delete]`.

**Trace IDs**:
```
[update] PK-FE-001 - Main Application Package
[update] PK-FE-COMMON-001 - Common Components Package
[update] PK-FE-AUTH-001 - Authentication Components Package
[update] PK-FE-ISSUE-001 - Issue Components Package
[update] PK-FE-VIEW-001 - Views Package
[update] PK-FE-SERVICE-001 - API Services Package
[update] PK-FE-HOOK-001 - Custom Hooks Package
[update] PK-FE-STATE-001 - State Management Package
[update] PK-FE-TYPE-001 - Type Definitions Package
[update] PK-BE-001 - Backend Application Package
[update] PK-BE-API-001 - API Routes Package
[update] PK-BE-CORE-001 - Core Functionality Package
[update] PK-BE-MODEL-001 - ORM Models Package
[update] PK-BE-SCHEMA-001 - Pydantic Schemas Package
[update] PK-BE-SERVICE-001 - Service Layer Package
[update] PK-BE-DB-001 - Database Session Package
[update] CL-FE-COMMON-001 to CL-FE-ISSUE-005 - Frontend components (9 classes)
[update] CL-BE-CORE-001 to CL-BE-SERVICE-004 - Backend classes (9 classes)
[update] FN-FE-CORE-001 to FN-FE-STATE-002 - Frontend functions (7 functions)
[update] FN-BE-DB-001 to FN-BE-API-009 - Backend functions (9 functions)
[update] FL-FE-001 to FL-FE-008 - Frontend files (8 files)
[update] FL-BE-001 to FL-BE-020 - Backend files (20 files)
```

---

**IMPORTANT**: This boundary.md file contains ONLY scope information. All rule files and their content are referenced in task.md, not duplicated here.

---
