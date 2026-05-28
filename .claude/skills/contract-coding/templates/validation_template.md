---
id: `{{task.id}}`
timestamp: `{{task.timestamp}}`
author: {{task.author}}
stage_id: `{{stage.id}}`
---

# Stage Validation Report

**Stage**: {{stage.name}} ({{stage.id}})
**Task**: {{task.id}}
**Status**: {{overall.status}}
**Duration**: {{execution.duration}}s

---

## 1. Validation Summary

| Metric       | Value                                             |
| ------------ | ------------------------------------------------- |
| Total Checks | {{validation.total}}                              |
| Passed       | {{validation.passed}} ({{validation.pass_rate}}%) |
| Failed       | {{validation.failed}} ({{validation.fail_rate}}%) |
| Warnings     | {{validation.warnings}}                           |

{{summary.findings}}

---

## 2. Execution Context

**Parameters**: mode={{execution.mode}}, target={{execution.target}}, language={{execution.language}}

**Inputs**: {{execution.inputs}}
**Outputs**: {{execution.outputs}}

---

## 3. Validation Results

| Check Category | Status | Details |
| -------------- | ------ | ------- |
{{validation.results}}

---

## 4. Quality Gates

| Gate | Required | Actual | Status |
| ---- | -------- | ------ | ------ |
{{quality_gates}}

**Overall**: {{quality_gates.status}}

---

## 5. Issues & Actions

### Blockers
{{issues.blockers}}

### Warnings
{{issues.warnings}}

### Required Actions
{{actions.required}}

---

## 6. Detailed Validation (Optional)

{{detailed_validation}}

*This section provides stage-specific validation details when needed*

---

## 7. Metrics

| Metric               | Value                            | Target | Status                          |
| -------------------- | -------------------------------- | ------ | ------------------------------- |
| Validation Pass Rate | {{metrics.validation_pass}}%     | 100%   | {{metrics.validation_status}}   |
| Boundary Compliance  | {{metrics.boundary_compliance}}% | 100%   | {{metrics.boundary_status}}     |
| Traceability         | {{metrics.traceability}}%        | 100%   | {{metrics.traceability_status}} |

**Execution**: {{metrics.total_duration}}s total
**Files**: {{metrics.files_created}} created, {{metrics.files_modified}} modified
**Trace IDs**: {{metrics.trace_ids}} generated

---

## 8. Sign-off

**Stage Validation**: {{sign_off.status}}
**Ready for Next**: {{sign_off.ready}}
**Requires Intervention**: {{sign_off.intervention}}

**Related**: task.md | boundary.md | stages/{{stage.id}}.md
