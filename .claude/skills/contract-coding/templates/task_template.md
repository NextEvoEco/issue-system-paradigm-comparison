---
id: `{{task.id}}`
timestamp: `{{task.timestamp}}`
Author: {{task.author}}
---

# Task Execution Record

## 1. COMMAND INFO

### 1.1 Command

**Command ID**: `<command-id>`

**Command Name**: `<display-name>`

### 1.2 Execution Stage

**Flow**: `build-context` → `<execution-stage-definition>`

**Stage(s)** (from command parameter):
- build-context
- `<stage-id-1>`
- `<stage-id-2>`
- ...

### 1.3 Execution Rules

**Rule File(s)** (from command parameter):
- `<rule-file-1>`
- `<rule-file-2>`
- ...

**Rule Files List**:

| Rule File       | Full Path                                       |
| --------------- | ----------------------------------------------- |
| `<rule-file-1>` | `skills/contract-coding/rules/<rule-file-1>.md` |
| `<rule-file-2>` | `skills/contract-coding/rules/<rule-file-2>.md` |
| ...             | ...                                             |

---

## 2. REQUEST

### 2.1 Prompt

```
<prompt/goal/objective>
```

### 2.2 Parameters

| Parameter | Value |
| --------- | ----- |
| `--<>`    | `<>`  |

---

## 3. CONFIGURATION

### 3.1 Config File Location

`skills/contract-coding/config.yaml`

### 3.2 Config Values

```yaml
project:
  mode:
    type: "fullstack"  # or "single" or "separated"
    single:
      source:
        path: "src"
        language: "typescript"
      tests:
        path: "tests"
        language: "vitest"
  
  task:
    path: "tasks/{task-id}"
    filename:
      task: "task.md"
      boundary: "boundary.md"
      report: "{report_name}_report.md"
    id_format: "{git_hash8}"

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
  single:
    directory: "tests/mocks"
    files:
      database: "database.*"
      services: "services.*"
      middleware: "middleware.*"
      api: "api.*"
      router: "router.*"
      app: "app.*"

test:
  execution_mode: "hybrid"  # or "mock" or "real"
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

## 4. OUTPUT STRUCTURE

### 4.1 Task Files

| File         | Path                                                   | Description      |
| ------------ | ------------------------------------------------------ | ---------------- |
| task.md      | `{project.task.path}/{project.task.filename.task}`     | This file        |
| boundary.md  | `{project.task.path}/{project.task.filename.boundary}` | Boundary rules   |
| Rule file(s) | `skills/contract-coding/rules/<rule-file-1>.md`        | Execution rule 1 |
| Rule file(s) | `skills/contract-coding/rules/<rule-file-2>.md`        | Execution rule 2 |
| ...          | ...                                                    | ...              |

*Note: Task path format is configured in `project.task.path` and `project.task.filename`*

### 4.2 Expected Outputs

Output paths are configured in config.yaml:

- **Specs path**: `specs` (from `specs.path`)
- **Source path**: `src` (from `project.mode.single.source.path`)
- **Tests path**: `tests` (from `project.mode.single.tests.path`)

| Type | Path                                  | Description            |
| ---- | ------------------------------------- | ---------------------- |
| spec | `{specs.path}/<spec-name>.md`         | Specification document |
| code | `{source.path}/<module-name>.ts`      | Source code (example)  |
| test | `{tests.path}}/<module-name>.test.ts` | Test code (example)    |

*Note: Actual paths depend on project mode configuration (`project.mode.type: fullstack|single|separated`)*

---

## 5. VALIDATION SUMMARY

### 5.1 Stage Validation Status

| Stage          | Status             | Pass Rate              | Report   | Timestamp                   |
| -------------- | ------------------ | ---------------------- | -------- | --------------------------- |
| build-context  | PASSED             | 100%                   | -        | {{timestamp.build_context}} |
| {{stage_1_id}} | {{stage_1_status}} | {{stage_1_pass_rate}}% | [report] | {{timestamp.stage_1}}       |
| {{stage_2_id}} | {{stage_2_status}} | {{stage_2_pass_rate}}% | [report] | {{timestamp.stage_2}}       |
| ...            | ...                | ...                    | ...      | ...                         |

**Report Links**: `{project.task.path}/{project.task.filename.report}` with `report_name="validation"`

### 5.2 Overall Validation Summary

| Metric                | Value                             |
| --------------------- | --------------------------------- |
| **Total Stages**      | {{validation.total_stages}}       |
| **Stages Passed**     | {{validation.stages_passed}}      |
| **Stages Failed**     | {{validation.stages_failed}}      |
| **Overall Pass Rate** | {{validation.overall_pass_rate}}% |
| **Critical Issues**   | {{validation.critical_issues}}    |
| **Total Warnings**    | {{validation.total_warnings}}     |

### 5.3 Validation Metrics Summary

| Metric                   | Overall Status | Details                      |
| ---------------------- | ------------- | ----------------------------- |
| **Validation Pass Rate**  | {{metrics.validation_pass_rate}}% | From all validation reports     |
| **Boundary Compliance**   | {{metrics.boundary_compliance}}% | From all validation reports     |
| **Traceability**          | {{metrics.traceability}}%        | From all validation reports     |

*Metrics calculated from individual stage validation reports*

### 5.3 Blockers and Actions

**Current Blockers**:
- {{blocker_1}} (if any)
- {{blocker_2}} (if any)

**Required Actions**:
- {{action_1}} (if any)
- {{action_2}} (if any)

*Note: Detailed validation reports are available in `{project.task.path}/{project.task.filename.report}` files*
