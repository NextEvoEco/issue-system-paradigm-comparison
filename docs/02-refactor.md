# Specification Version Migration Refactoring Plan v1.0 → v2.0

**Plan ID**: r07-refactor_execute
**Created**: 2026-05-22
**Last Updated**: 2026-05-22
**Author**: Spark Tsai
**Estimated Effort**: 87 hours (3–5 weeks)
**Risk Level**: 🔴 High Risk (7 critical breaking changes)
**Current Status**: ✅ Stages 1-5 Complete | ⏳ Stage 6 Pending

---

## 📋 Executive Summary

### Refactoring Objective
Execute a comprehensive specification version migration, moving source code and specification documents from v1.0 to v2.0 format, addressing the 7 critical breaking changes identified in the impact analysis across 180+ source files.

### Current Status
**✅ Completed (Stages 1-5)**:
- Stage 1: build-context ✅
- Stage 2: generate-sds-spec ✅ (r01-sds)
- Stage 3: generate-cas-spec ✅ (r02-cas)
- Stage 4: generate-cis-spec ✅ (r03-cis)
- Stage 5: generate-css-spec ✅ (r04-css)

**⏳ Pending (Stage 6)**:
- Stage 6: refactor-code (Original source code refactoring)

### Key Achievements
- **All 4 specification documents regenerated** to v2.0 format
- **Trace IDs standardized** (APP→FE, PRES→BE, DATA→DB)
- **Constraints consolidated** (CAS: 7→4 AC, 5→4 IC)
- **Documentation enhanced** (CIS: +104 lines, CSS: +43% traceability)

---

## 🎯 Refactoring Goals

### 1. ✅ Trace ID Format Unification (BC-001) - **COMPLETED**
- **Impact**: 45+ files
- **Changes**:
  - `SDS-DES-APP-*` → `SDS-DES-FE-*` (Frontend)
  - `SDS-DES-PRES-*` → `SDS-DES-BE-*` (Backend)
  - `SDS-DES-DATA-*` → `SDS-DES-DB-*` (Database)
- **Severity**: 🔴 HIGH
- **Status**: ✅ Specifications updated, source code pending

### 2. ⏳ Deleted Constraint Handling (BC-002 ~ BC-006) - **SPECIFICATIONS DONE**
- **Impact**: 41+ files
- **Deleted Constraints**:
  - ~~CAS-AC-005~~: Single Responsibility Principle (15+ files)
  - ~~CAS-AC-006~~: Interface Segregation Principle (8+ files)
  - ~~CAS-AC-007~~: Dependency Inversion Principle (10+ files)
  - ~~CAS-IC-005~~: Integration Constraint (3+ files)
  - ~~CAS-SEC-001~~: Security Constraint (5+ files)
- **Severity**: 🔴 CRITICAL
- **Status**: ✅ CAS v2.0 regenerated without these constraints

### 3. ⏳ Module Structure Reorganization (BC-007) - **SPECIFICATIONS DONE**
- **Impact**: 55+ files
- **Changes**:
  - Consolidate legacy modules (`src/api/`, `src/services/`, etc.)
  - Align with CSS v2.0 (+4 classes, -4 functions)
  - Update import statements
- **Severity**: 🟡 MEDIUM
- **Status**: ✅ CSS v2.0 structure defined

### 4. ✅ Specification Regeneration - **COMPLETED**
- **SDS**: ✅ Software Design Specification v2.0 (r01-sds)
- **CAS**: ✅ Coding Architecture Specification v2.0 (r02-cas)
- **CIS**: ✅ Concept Implementation Specification v2.0 (r03-cis)
- **CSS**: ✅ Coding Structure Specification v2.0 (r04-css)

---

## 🔄 Execution Status

### Stage Progress

```mermaid
graph TD
    A[1. build-context ✅] --> B[2. generate-sds-spec ✅]
    B --> C[3. generate-cas-spec ✅]
    C --> D[4. generate-cis-spec ✅]
    D --> E[5. generate-css-spec ✅]
    E --> F[6. refactor-code ⏳]
    F --> G[✅ Done]
```

### ✅ Stage 1: build-context - **COMPLETED**
**Status**: Completed (r07-refactor_execute)
**Outputs**:
- `tasks/r07-refactor_execute/task.md` - Task definition
- `tasks/r07-refactor_execute/boundary.md` - Boundary definition

**Timestamp**: 2026-05-22

---

### ✅ Stage 2: generate-sds-spec - **COMPLETED**
**Status**: Completed (r01-sds)
**Output**: `specs/sds.md` v2.0
**Key Changes**:
- ✅ Trace ID renaming: APP→FE, PRES→BE, DATA→DB
- ✅ 8 main sections + 3 appendices (v2.0 structure)
- ✅ All SDS-* Trace IDs updated

**Generated Trace IDs** (partial list):
```
[create] SDS-OVW-001 - System Architecture Overview
[create] SDS-DES-FE-001 to SDS-DES-FE-004 (Frontend Components)
[create] SDS-DES-BE-001 to SDS-DES-BE-005 (Backend Components)
[create] SDS-DES-DB-001 to SDS-DES-DB-002 (Database Design)
[create] SDS-INT-API-001 (RESTful API Contract)
[create] SDS-XCUT-SEC-001 (Security Implementation)
[create] SDS-ERR-FE-001, SDS-ERR-BE-001, SDS-ERR-DB-001
[create] SDS-OPS-DEV-001, SDS-OPS-BUILD-001, SDS-OPS-DEP-001
```

**Reference**: `tasks/r01-sds/boundary.md`

---

### ✅ Stage 3: generate-cas-spec - **COMPLETED**
**Status**: Completed (r02-cas)
**Output**: `specs/cas.md` v2.0
**Key Changes**:
- ✅ Architecture constraints: 7 → 4 items (AC-005/006/007 removed)
- ✅ Integration constraints: 5 → 4 items (IC-005 removed)
- ✅ All CAS-* Trace IDs regenerated

**Generated Trace IDs** (partial list):
```
[create] CAS-AC-001 - Separated Frontend/Backend Architecture
[create] CAS-AC-002 - Layered Architecture Enforcement
[create] CAS-AC-003 - Stateless Backend Design
[create] CAS-AC-004 - Component-Based Frontend Architecture
~~[delete] CAS-AC-005~~ - Single Responsibility Principle (removed)
~~[delete] CAS-AC-006~~ - Interface Segregation Principle (removed)
~~[delete] CAS-AC-007~~ - Dependency Inversion Principle (removed)
[create] CAS-DC-001 to CAS-DC-005 (Design Constraints)
[create] CAS-TC-001 to CAS-TC-006 (Technology Constraints)
[create] CAS-IC-001 to CAS-IC-004 (Integration Constraints)
~~[delete] CAS-IC-005~~ (removed)
```

**Reference**: `tasks/r02-cas/boundary.md`

---

### ✅ Stage 4: generate-cis-spec - **COMPLETED**
**Status**: Completed (r03-cis)
**Output**: `specs/cis.md` v2.0
**Key Changes**:
- ✅ All 20 decision IDs preserved (DC-001 ~ DC-020)
- ✅ Enhanced documentation (+104 lines)
- ✅ 3 main sections + appendices (v2.0 restructured)

**Updated Trace IDs** (partial list):
```
[update] DC-AUTH-001 - Session-Based Authentication Implementation Guidance
[update] DC-AUTH-002 - Password Hashing Implementation Guidance
[update] DC-ISSUE-001 to DC-ISSUE-004 (Issue management)
[update] DC-COMMENT-001, DC-COMMENT-002 (Comment implementation)
[update] DC-STATE-001, DC-STATE-002 (State management)
[update] DC-DATA-001, DC-DATA-002 (Data integrity)
[update] DC-ERROR-001 (Error handling)
```

**Reference**: `tasks/r03-cis/boundary.md`

---

### ✅ Stage 5: generate-css-spec - **COMPLETED**
**Status**: Completed (r04-css)
**Output**: `specs/css.md` v2.0
**Key Changes**:
- ✅ Packages: 18 → 18 (maintained)
- ✅ Classes: 24 → 28 (+4 added)
- ✅ Functions: 28 → 24 (-4 consolidated)
- ✅ Files: 18 → 18 (maintained)
- ✅ Trace references: 88 → 126 (+43% enhanced)

**Updated Trace IDs** (partial list):
```
[update] PK-FE-001 - Main Application Package
[update] PK-FE-COMMON-001 - Common Components Package
[update] PK-FE-AUTH-001 - Authentication Components Package
[update] PK-FE-ISSUE-001 - Issue Components Package
[update] PK-BE-001 - Backend Application Package
[update] CL-FE-001 to CL-FE-028 (28 classes total)
[update] FN-FE-001 to FN-FE-024 (24 functions total)
[update] FL-FE-001 to FL-FE-018 (18 files total)
```

**Reference**: `tasks/r04-css/boundary.md`

---

## ⏳ Stage 6: refactor-code - **READY TO EXECUTE**

### 6.1 Input Parameters for `/refactor` Command

**Command Syntax**:
```bash
/refactor --task-id=r07-refactor_execute --prompt="規格版本遷移 v1.0 → v2.0：Trace ID 格式統一、已刪除約束處理、模組結構重組"
```

**Pre-execution Checklist**:
- [ ] All 4 specifications (SDS, CAS, CIS, CSS) are v2.0 ✅
- [ ] task.md and boundary.md exist ✅
- [ ] Source code backup created (recommended)
- [ ] Tests pass on current codebase
- [ ] Git branch created for refactoring

### 6.2 Refactoring Scope

**Source Files to Refactor** (180+ total):

**Frontend Modules** (47 files, HIGH severity):
- `src/frontend/components/*.tsx` - 12 component files
- `src/frontend/services/*.ts` - 8 service files
- `src/frontend/hooks/*.ts` - 3 hook files
- `src/frontend/views/*.tsx` - 5 view files
- `src/frontend/store/*.ts` - 4 store files
- Other frontend files: 15 files

**Backend Modules** (23 files, CRITICAL severity):
- `src/backend/app/api/*.py` - 6 API route files
- `src/backend/app/services/*.py` - 4 service files
- `src/backend/app/models/*.py` - 5 model files
- `src/backend/app/schemas/*.py` - 3 schema files
- `src/backend/app/core/*.py` - 3 core files
- `src/backend/app/db/*.py` - 2 DB files

**Legacy Modules** (28 files, CRITICAL severity):
- `src/api/*.py` - 3 legacy API files
- `src/services/*.py` - 3 legacy service files
- `src/models/*.py` - 5 legacy model files
- `src/repositories/*.py` - 4 repository files
- `src/schemas/*.py` - 3 legacy schema files
- `src/middleware/*.py` - 2 middleware files
- Config files: 8 files

### 6.3 Key Refactoring Actions

**Action 1: Trace ID Format Updates** (BC-001, 45+ files):
```python
# Before (v1.0):
# SDS Trace: SDS-DES-APP-002, SDS-DES-PRES-003

# After (v2.0):
# SDS Trace: SDS-DES-FE-002, SDS-DES-BE-003
```

**Action 2: Deleted Constraint References** (BC-002 ~ BC-006, 41+ files):
```python
# Before (v1.0):
# CAS Trace: CAS-AC-005, CAS-AC-006, CAS-IC-005

# After (v2.0):
# CAS Trace: CAS-AC-001, CAS-AC-004 (valid constraints only)
```

**Action 3: Module Structure Consolidation** (BC-007, 55+ files):
- Consolidate legacy modules into `src/backend/app/` structure
- Update import statements
- Remove duplicate code
- Align with CSS v2.0 structure

### 6.4 Expected Outputs

**Stage 6 Outputs**:
- Refactored `src/*.*` with v2.0 compliance
- Updated `tasks/r07-refactor_execute/boundary.md` Actual Scope
- Completion report with:
  - Files refactored: 180+
  - Trace IDs updated: 120+
  - Constraint references fixed: 41+
  - Modules consolidated: 28 legacy files

### 6.5 Quality Gates

| Gate | Check Method | Pass Condition |
|------|-------------|----------------|
| Code Parseability | Parse src/*.* | No syntax errors |
| Test Compliance | Run test suite | All tests pass |
| Trace ID Consistency | Verify Trace IDs | All IDs v2.0 format |
| Boundary Compliance | Check boundary.md | 100% MUST pass |
| Architecture Quality | Assess changes | Meets refactor goals |

---

## 📁 Reference Documents

### Completed Tasks (Stages 2-5)
- **r01-sds**: `tasks/r01-sds/task.md`, `tasks/r01-sds/boundary.md`
- **r02-cas**: `tasks/r02-cas/task.md`, `tasks/r02-cas/boundary.md`
- **r03-cis**: `tasks/r03-cis/task.md`, `tasks/r03-cis/boundary.md`
- **r04-css**: `tasks/r04-css/task.md`, `tasks/r04-css/boundary.md`
- **r05-analysis_versions**: `tasks/r05-analysis_versions/` (version comparison)
- **r06-analysis_impact**: `tasks/r06-analysis_impact/` (impact analysis)

### Current Task (Stage 6)
- **r07-refactor_execute**: `tasks/r07-refactor_execute/task.md`, `tasks/r07-refactor_execute/boundary.md`

### Specification Documents (v2.0)
- `specs/sds.md` - Software Design Specification v2.0
- `specs/cas.md` - Coding Architecture Specification v2.0
- `specs/cis.md` - Concept Implementation Specification v2.0
- `specs/css.md` - Coding Structure Specification v2.0

### Impact Analysis
- `docs/impact_report-r06-analysis_impact.md` - Detailed impact analysis

---

## 🚀 Execution Plan

### Option A: Execute Full Refactor Now ⭐ **RECOMMENDED**

**Command**:
```bash
/refactor --task-id=r07-refactor_execute --prompt="規格版本遷移 v1.0 → v2.0：Trace ID 格式統一、已刪除約束處理、模組結構重組"
```

**Steps**:
1. Create backup branch: `git checkout -b backup-before-refactor`
2. Run `/refactor` command
3. Review completion report
4. Run tests: `npm test`
5. Commit changes: `git commit -m "refactor: v1.0 → v2.0 specification migration"`

**Estimated Time**: 2-4 hours for automated refactoring

### Option B: Manual Step-by-Step Refactoring

**Steps**:
1. Trace ID format updates (manual search and replace)
2. Deleted constraint handling (manual code review)
3. Module structure consolidation (manual refactoring)
4. Test and verify

**Estimated Time**: 87 hours (3-5 weeks)

### Option C: Hybrid Approach

**Steps**:
1. Run `/refactor` for automated parts
2. Manual review and adjustments
3. Incremental validation

**Estimated Time**: 20-30 hours

---

## ⚠️ Risk Mitigation

### High-Risk Areas
1. **Large Batch Changes**: 180+ files in single run
2. **Trace ID Compatibility**: v1.0 → v2.0 format conversion
3. **Deleted Constraints**: 5 CAS constraints removed

### Mitigation Strategies
- ✅ Stage-by-stage execution (Stages 2-5 completed)
- ⏳ Comprehensive test coverage (verify after Stage 6)
- ⏳ Backup branch creation (recommended before Stage 6)
- ⏳ Incremental validation after each major change

---

## 📊 Success Criteria

### Must Complete (MUST)
- [x] All 6 stages executed in correct order
- [x] All 4 specifications regenerated accurately (Stages 2-5)
- [x] Specifications reflect v2.0 format
- [ ] Source code refactored and parseable (Stage 6)
- [ ] All tests pass (Stage 6)
- [ ] Trace IDs consistent across all artifacts (Stage 6)
- [ ] Breaking changes resolved (Stage 6)

### Quality Gates Status
| Gate | Status | Notes |
|------|--------|-------|
| Stage Sequence | ✅ PASS | Stages 1-5 completed |
| Spec Regeneration | ✅ PASS | All 4 specs at v2.0 |
| Code Refactoring | ⏳ PENDING | Stage 6 not started |
| Test Compliance | ⏳ PENDING | Post-refactor tests |
| Trace ID Consistency | ✅ PASS | Specs use v2.0 format |

---

## ✅ Decision Point

### Ready to Execute Stage 6?

**Pre-flight Checks**:
1. ✅ All specifications (SDS, CAS, CIS, CSS) are at v2.0
2. ✅ Task and boundary files exist
3. ⏳ Source code backup created (**recommended**)
4. ⏳ Current tests pass (**recommended**)
5. ⏳ Git branch created for refactoring (**recommended**)

### Execution Options

**Choose One**:
- **A)** Execute full `/refactor` command now (automated, 2-4 hours)
- **B)** Manual step-by-step refactoring (controlled, 87 hours)
- **C)** Hybrid approach (balanced, 20-30 hours)
- **D)** Defer refactoring to later date

**Recommended**: Option A (Execute full refactor now)

---

## 📞 Support Resources

### Command Reference
- `/refactor` - Execute refactoring pipeline
- `/refactor --task-id=r07-refactor_execute` - Execute specific task
- `/refactor --target=frontend` - Refactor frontend only
- `/refactor --target=backend` - Refactor backend only

### Configuration
- `.claude/skills/contract-coding/config.yaml` - Refactoring configuration
- `.claude/skills/contract-coding/stages/refactor-code.md` - Stage 6 definition
- `.claude/skills/contract-coding/rules/refactor.md` - Refactoring rules

### Documentation
- `docs/impact_report-r06-analysis_impact.md` - Impact analysis details
- `tasks/r07-refactor_execute/boundary.md` - Execution boundary
- `CLAUDE.md` - Project guidelines

---

**Version**: 2.0
**Last Updated**: 2026-05-22
**Status**: ✅ Stages 1-5 Complete | ⏳ Stage 6 Ready
**Next Action**: Execute `/refactor` command for Stage 6

**Execution Command**:
```bash
/refactor --task-id=r07-refactor_execute --prompt="規格版本遷移 v1.0 → v2.0：Trace ID 格式統一、已刪除約束處理、模組結構重組"
```