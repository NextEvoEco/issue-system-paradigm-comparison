---
id: r03-cis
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
[create] task.md - Task execution record for r03-cis
[create] boundary.md - Boundary rules file for r03-cis
```

---

## generate-cis-spec

### Visible Scope

This scope defines what is currently visible/in-scope for this stage execution.

**Trace IDs**:
```
Existing CIS specification (specs/cis.md v1.0)
SRS specification (specs/srs.md)
SDS specification (specs/sds.md v2.0)
CAS specification (specs/cas.md v2.0)
```

---

### Expected Scope

This scope defines what should be produced/completed by this stage.

**Trace IDs**:
```
DC-AUTH-<001-N> - Authentication implementation guidance
DC-ISSUE-<001-N> - Issue management implementation guidance
DC-COMMENT-<001-N> - Comment implementation guidance
DC-STATE-<001-N> - State management implementation guidance
DC-DATA-<001-N> - Data integrity implementation guidance
DC-ERROR-<001-N> - Error handling implementation guidance
```

---

### Actual Scope

This scope defines what was actually produced/completed during stage execution.

Each trace ID should be annotated with its change nature: `[create]`, `[update]`, or `[delete]`.

**Trace IDs**:
```
[update] DC-AUTH-001 - Session-Based Authentication Implementation Guidance
[update] DC-AUTH-002 - Password Hashing Implementation Guidance
[update] DC-ISSUE-001 - Issue Status Values Implementation Guidance
[update] DC-ISSUE-002 - Issue Priority Values Implementation Guidance
[update] DC-ISSUE-003 - Issue Ownership Implementation Guidance
[update] DC-ISSUE-004 - Issue Filtering Implementation Guidance
[update] DC-COMMENT-001 - Comment Association Implementation Guidance
[update] DC-COMMENT-002 - Comment Visibility Implementation Guidance
[update] DC-STATE-001 - Frontend State Caching Implementation Guidance
[update] DC-STATE-002 - Authentication State Implementation Guidance
[update] DC-DATA-001 - Transaction Boundary Implementation Guidance
[update] DC-DATA-002 - Cascade Deletion Implementation Guidance
[update] DC-ERROR-001 - Error Response Implementation Guidance
[update] DC-ERROR-002 - Validation Error Implementation Guidance
[update] DC-ERROR-003 - Session Expiry Implementation Guidance
```

---

**IMPORTANT**: This boundary.md file contains ONLY scope information. All rule files and their content are referenced in task.md, not duplicated here.

---
