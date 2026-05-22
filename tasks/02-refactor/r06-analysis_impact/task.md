---
task_id: r06-analysis_impact
timestamp: 2026-05-22
author: Spark Tsai
command: /analysis
mode: impact
---

# Task: Specification v1.0 → v2.0 Impact Analysis on Source Code

## Command Parameters

```yaml
command: /analysis
task_id: r06-analysis_impact
mode: impact
goal: assess_impact
scope: full
```

## Task Description

Based on the version comparison results from r05-analysis_versions, this task maps specification changes to source code modules, identifies breaking changes, and recommends refactoring scope for the v1.0 → v2.0 specification migration.

## Analysis Context

**Baseline**: Version comparison results from `specs/impact_report-r05-analysis_versions.md`

**Key Specification Changes Identified**:
1. **SDS**: Trace ID renaming (APP→FE, PRES→BE, DATA→DB)
2. **CAS**: Architecture constraints consolidated (7→4 AC, 5→4 IC)
3. **CIS**: All decision IDs preserved with enhanced documentation
4. **CSS**: Structural elements reorganized with +43% traceability enhancement

## Analysis Goals

1. **Map Specification Changes to Source Code Modules**
   - Identify which source files are affected by Trace ID changes
   - Map renamed Trace IDs to existing code references
   - Determine scope of architectural constraint changes

2. **Identify Breaking Changes**
   - Locate code references to old Trace ID names
   - Assess impact of consolidated constraints
   - Determine interface compatibility issues

3. **Recommend Refactoring Scope**
   - Prioritize affected modules by impact severity
   - Estimate refactoring effort
   - Define migration strategy

## Expected Outputs

- **Impact Analysis Report**: `specs/impact_report-r06-analysis_impact.md`
- **Task Execution Record**: `tasks/r06-analysis_impact/task.md` (this file)
- **Boundary Definition**: `tasks/r06-analysis_impact/boundary.md`

## Configuration Values

From `.claude/skills/contract-coding/config.yaml`:
- **Project Type**: fullstack (separated frontend/backend)
- **Source Language**: TypeScript (frontend), Python (backend)
- **Test Framework**: vitest (frontend), pytest (backend)
- **Specs Directory**: `specs/`
- **Source Directory**: `src/`
- **Tests Directory**: `tests/`

## Analysis Scope

**Included**:
- Specification v1.0 → v2.0 changes mapping to source code
- Breaking change identification
- Refactoring recommendations
- Impact severity assessment

**Excluded**:
- Code refactoring execution
- Test updates
- Documentation regeneration

## Success Criteria

1. All specification changes mapped to affected source modules
2. Breaking changes identified with severity levels
3. Refactoring scope defined with effort estimates
4. Impact analysis report generated following template structure
