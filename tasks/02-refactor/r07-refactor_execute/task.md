---
task_id: r07-refactor_execute
timestamp: 2026-05-22
author: Spark Tsai
command: /refactor
mode: full
---

# Task: Specification v1.0 → v2.0 Refactoring Execution

## Command Parameters

```yaml
command: /refactor
task_id: r07-refactor_execute
mode: full
target: full
prompt: Specification Version Migration v1.0 → v2.0: Trace ID Format Standardization, Deleted Constraint Resolution, and Module Structure Reorganization
```

## Task Description

Execute comprehensive refactoring to migrate source code and specifications from v1.0 to v2.0 format. This refactoring addresses the 7 critical breaking changes identified in the impact analysis (r06-analysis_impact), affecting 180+ source files across frontend, backend, and legacy modules.

## Refactoring Context

**Baseline**: Impact analysis from `docs/impact_report-r06-analysis_impact.md`

**Critical Breaking Changes to Address**:
1. **BC-001**: SDS Trace ID Renaming (45+ files) - APP→FE, PRES→BE, DATA→DB
2. **BC-002**: CAS-AC-005 Deleted (15+ files) - Single Responsibility Principle
3. **BC-003**: CAS-AC-006 Deleted (8+ files) - Interface Segregation Principle
4. **BC-004**: CAS-AC-007 Deleted (10+ files) - Dependency Inversion Principle
5. **BC-005**: CAS-IC-005 Deleted (3+ files) - Integration Constraint
6. **BC-006**: CAS-SEC-001 Deleted (5+ files) - Security Constraint
7. **BC-007**: CSS Structure Reorganization (55+ files) - +4 classes, -4 functions

**Estimated Effort**: 87 hours (3-5 weeks for 1 developer)

## Refactoring Goals

1. **Trace ID Format Unification**
   - Convert all SDS-DES-APP-* → SDS-DES-FE-*
   - Convert all SDS-DES-PRES-* → SDS-DES-BE-*
   - Convert all SDS-DES-DATA-* → SDS-DES-DB-*
   - Update code comments and documentation references

2. **Deleted Constraint Handling**
   - Remove references to deleted CAS constraints (AC-005, AC-006, AC-007, IC-005, SEC-001)
   - Update code to comply with new constraint structure
   - Revalidate architectural decisions

3. **Module Structure Reorganization**
   - Consolidate legacy modules (`src/api/`, `src/services/`, etc.) into new structure
   - Align with CSS v2.0 structure (+4 classes, -4 functions)
   - Update import statements and dependencies

4. **Specification Regeneration**
   - Regenerate SDS, CAS, CIS, CSS to reflect refactored code
   - Ensure traceability between code and specifications
   - Maintain consistency across all specification documents

## Expected Outputs

- **Refactored Source Code**: Updated `src/*.*` with v2.0 compliance
- **Regenerated Specifications**: Updated `specs/{sds,cas,cis,css}.md`
- **Task Execution Record**: `tasks/r07-refactor_execute/task.md` (this file)
- **Boundary Definition**: `tasks/r07-refactor_execute/boundary.md`

## Configuration Values

From `.claude/skills/contract-coding/config.yaml`:
- **Project Type**: fullstack (unified directory)
- **Source Language**: TypeScript
- **Test Framework**: vitest
- **Specs Directory**: `specs/`
- **Source Directory**: `src/`
- **Tests Directory**: `tests/`
- **Specs Language**: en

## Refactoring Scope

**Included**:
- All 6 refactoring stages (build-context + 4 spec regenerations + refactor-code)
- Trace ID format updates across all source files
- Deleted constraint handling and code updates
- Module structure consolidation
- Specification regeneration to match refactored code
- Architectural improvements within refactor rules
- Test compliance verification

**Excluded**:
- SRS and STS modifications (requirements remain stable)
- Test logic modifications (existing tests preserved)
- New feature additions
- Requirements scope expansion

## Execution Stages

Based on `command_stages.refactor.stages` from config.yaml:

1. **build-context** → Generate task.md, boundary.md
2. **generate-sds-spec** → Regenerate specs/sds.md
3. **generate-cas-spec** → Regenerate specs/cas.md
4. **generate-cis-spec** → Regenerate specs/cis.md
5. **generate-css-spec** → Regenerate specs/css.md
6. **refactor-code** → Refactor src/*.*

## Rule Files Applied

From `command_stages.refactor.rules`:
- `base.md` - Base rules for all operations (BD, CN, TR, AR)
- `spec.md` - Spec generation rules
- `refactor.md` - Refactoring-specific rules (CODE-ST-*, CODE-TI-*)

## Success Criteria

1. All 6 stages executed successfully in correct order
2. All 4 specifications regenerated accurately reflect refactored code
3. Source code refactored and parseable
4. All tests pass
5. File paths match config.yaml
6. All rule validations pass (base, spec, refactor)
7. Trace IDs maintained across specifications
8. Breaking changes resolved
9. Module structure consolidated
10. Documentation updated

## Risk Mitigation

**High-Risk Areas**:
- 180+ files require Trace ID updates
- 5 deleted CAS constraints affect architectural compliance
- Dual module structure requires careful consolidation

**Mitigation Strategies**:
- Stage-by-stage execution with validation at each step
- Preserve backward compatibility where possible
- Comprehensive testing after each major change
- Incremental updates to minimize blast radius