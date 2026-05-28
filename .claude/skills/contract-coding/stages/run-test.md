---
id: "run-tests"
version: "2.3"
est_token_cost: 12000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/source_code.md"
  - "rules/test_code.md"
  - "templates/test_template.md"
  - "templates/validation_template.md"
  - "task/{task_id}/task.md"
  - "task/{task_id}/boundary.md"
  - "specs/srs.md"
  - "specs/sds.md"
  - "specs/sts.md"
  - "specs/cas.md"
  - "specs/cis.md"
  - "specs/css.md"
---

# Run Tests Stage

## 1. PURPOSE

Based on test specifications and source code, execute tests and iteratively fix source code failures until all tests pass, then generate test execution report.

---

## 2. INPUTS

### 2.1 Syntax

```bash
/stage run-tests --task-id <task-id> [--target=<target>] [--test-level=<level>] [--execution-mode=<mode>]
```

### 2.2 Parameters

| Parameter          | Type   | Required | Default     | Description                                |
| ------------------ | ------ | -------- | ----------- | ------------------------------------------ |
| `--task-id`        | string | Yes      | -           | Task identifier                            |
| `--target`         | enum   | No       | full        | Execution target (full, frontend, backend) |
| `--test-level`     | enum   | No       | full        | Test level (full, unit, integration, e2e)  |
| `--execution-mode` | enum   | No       | from_config | Test execution mode (mock, real, hybrid)   |

### 2.3 Preconditions

- `.claude/skills/contract-coding/config.yaml` exists and is parseable
- `task.md` exists and contains valid configuration
- `boundary.md` exists and is parseable
- Upstream stages are complete: SRS, SDS, STS, CAS, CIS, CSS documents exist
- Source code exists in configured source directory
- Test code exists in configured tests directory

### 2.4 Configuration

Config file location: `.claude/skills/contract-coding/config.yaml` under project root

```yaml
project:
  mode:
    type: "fullstack"  # fullstack | frontend | backend | separated
    single:
      source:
        path: "src"
        language: "typescript"
      tests:
        path: "tests"
        language: "vitest"

test:
  levels:
    unit: true
    integration: true
    e2e: true
  retry:
    enabled: true
    max_retries: 2
    retry_on_failure: true
    retry_delay: 1000
    exponential_backoff: false

specs:
  path: "specs"
  language: "en"  # Supported: en, zh-TW, zh-CN, ja, ko, es, fr, de, pt, ru, ar, hi, it, nl, pl, tr, vi, th, id
```

**Language Configuration**: Test report language is determined by `specs.language` in config.yaml (any language code is supported).

**Target Parameter Validation**:
```yaml
mode = config.project.mode.type
target = parameters.target OR "full"

# Valid combinations
valid_combinations = {
  fullstack:  ["full", "frontend", "backend"],
  frontend:  ["full", "frontend"],
  backend:   ["full", "backend"],
  separated: ["full", "frontend", "backend"]
}

IF target NOT IN valid_combinations[mode]:
  IF mode == "frontend" AND target == "backend":
    ERROR "target='backend' is incompatible with mode='frontend'.
           frontend projects have no backend component.
           Allowed target values: full, frontend"

  IF mode == "backend" AND target == "frontend":
    ERROR "target='frontend' is incompatible with mode='backend'.
           backend projects have no frontend component.
           Allowed target values: full, backend"
```

**Test-Level Parameter Validation**:
```yaml
test_level = parameters.test-level OR "full"
config_levels = config.test.levels

IF test_level NOT IN ["full", "unit", "integration", "e2e"]:
  ERROR "Invalid test-level parameter: '{test_level}'.
         Allowed values: full, unit, integration, e2e"

IF test_level != "full":
  IF config_levels[test_level] == false:
    WARNING "test-level='{test_level}' but this test level is disabled in config.
             No tests will be executed.
             Please enable it in config.yaml or use a different test-level parameter."
```

**Execution-Mode Parameter Validation**:
```yaml
execution_mode = parameters.execution-mode OR config.test.execution_mode OR "mock"

IF execution_mode NOT IN ["mock", "real", "hybrid"]:
  ERROR "Invalid execution-mode parameter: '{execution_mode}'.
         Allowed values: mock, real, hybrid"

# Hybrid mode validation
IF execution_mode == "hybrid":
  IF config.test.real_e2e NOT EXISTS:
    ERROR "execution-mode='hybrid' requires real_e2e configuration in config.yaml"
```

**Path Resolution**:

| Purpose          | Config Path                               | Resolved Path                                |
| ---------------- | ----------------------------------------- | -------------------------------------------- |
| Config file      | -                                         | `.claude/skills/contract-coding/config.yaml` |
| Task file        | `task/{task_id}/task.md`                  | `task/{task_id}/task.md`                     |
| Boundary file    | `task/{task_id}/boundary.md`              | `task/{task_id}/boundary.md`                 |
| Source directory | `{project.mode.single.source.path}`       | `src/` (for fullstack/frontend/backend)      |
| Tests directory  | `{project.mode.single.tests.path}`        | `tests/` (for fullstack/frontend/backend)    |
| Specs directory  | `{specs.path}`                            | `specs/`                                     |
| Test report      | `task/{task_id}/test_report-{task_id}.md` | `task/{task_id}/test_report-{task_id}.md`    |

---

## 3. CONTRACT

### 3.1 Rules

All outputs must comply with the following rule files:
- `rules/base.md` - Base rules (BD, CN, TR, AR)
- `rules/source_code.md` - Source code generation rules
- `rules/test_code.md` - Test code rules

### 3.2 Scope

**Included**:
- Execute all tests in the configured tests directory
- Analyze test failures and identify root causes
- Modify source code to fix failing tests
- Validate modified source code against all specifications (SRS, SDS, STS, CAS, CIS, CSS)
- Validate modified source code against all applicable rules
- Track modified source code files in boundary.md Actual Scope
- Generate test execution report following test_template.md structure
- Continue testing iterations until all tests pass

**Excluded**:
- Modifying test code (test code must remain unchanged)
- Modifying specification documents
- Modifying boundary rules
- Creating new test cases

> All outputs of this stage must comply with `rules/base.md`, `rules/source_code.md`, and `rules/test_code.md`.
>
> Source code modifications must comply with all specification documents: `srs.md`, `sds.md`, `sts.md`, `cas.md`, `cis.md`, `css.md`.

---

## 4. STEPS

### Step 1: Pre-flight Check

**Goal**: Verify preconditions, load configuration and test environment

**Actions**:
1. Read `.claude/skills/contract-coding/config.yaml` for complete settings
2. Read `task/{task_id}/task.md` to get task-specific configuration
3. Resolve paths: source_dir, tests_dir, specs_dir from config
4. Verify all specification documents exist (srs.md, sds.md, sts.md, cas.md, cis.md, css.md)
5. Verify source code directory exists and contains source files
6. Verify test directory exists and contains test files
7. Identify test framework from config or auto-detect
8. Validate target parameter
9. Validate test-level parameter
10. Read test retry configuration

**MUST EXECUTE: Target Parameter Validation**:
```yaml
mode = config.project.mode.type
target = parameters.target OR "full"

# Valid combinations
valid_combinations = {
  fullstack:  ["full", "frontend", "backend"],
  frontend:  ["full", "frontend"],
  backend:   ["full", "backend"],
  separated: ["full", "frontend", "backend"]
}

IF target NOT IN valid_combinations[mode]:
  IF mode == "frontend" AND target == "backend":
    ERROR "target='backend' is incompatible with mode='frontend'.
           frontend projects have no backend component.
           Allowed target values: full, frontend"

  IF mode == "backend" AND target == "frontend":
    ERROR "target='frontend' is incompatible with mode='backend'.
           backend projects have no frontend component.
           Allowed target values: full, backend"
```

**MUST EXECUTE: Test-Level Parameter Validation**:
```yaml
test_level = parameters.test-level OR "full"
config_levels = config.test.levels

# Validate value
IF test_level NOT IN ["full", "unit", "integration", "e2e"]:
  ERROR "Invalid test-level parameter: '{test_level}'.
         Allowed values: full, unit, integration, e2e"

# Check config enabled status
IF test_level != "full":
  IF config_levels[test_level] == false:
    WARNING "test-level='{test_level}' but this test level is disabled in config.
             No tests will be executed.
             Please enable it in config.yaml or use a different test-level parameter."
```

**MUST EXECUTE: Test Retry Configuration**:
```yaml
retry_config = config.test.retry
retry_enabled = retry_config.enabled
max_retries = retry_config.max_retries
retry_on_failure = retry_config.retry_on_failure
retry_delay = retry_config.retry_delay  # milliseconds
exponential_backoff = retry_config.exponential_backoff
```

**MUST EXECUTE: Execution Mode Configuration**:
```yaml
execution_mode = parameters.execution-mode OR config.test.execution_mode OR "mock"

# Determine test execution strategy
IF execution_mode == "mock":
  test_strategy = {
    unit: "mock",
    integration: "mock",
    e2e: "mock"
  }
ELSE IF execution_mode == "real":
  test_strategy = {
    unit: "mock",  # Unit tests always use mocks
    integration: "real",
    e2e: "real"
  }
ELSE IF execution_mode == "hybrid":
  test_strategy = {
    unit: "mock",
    integration: "mock",
    e2e: "real"
  }

# Load real E2E configuration if needed
IF execution_mode IN ["real", "hybrid"]:
  IF config.test.real_e2e EXISTS:
    real_e2e_config = config.test.real_e2e
  ELSE:
    ERROR "execution-mode='{execution_mode}' requires real_e2e configuration"
```

**Validation**:
- [ ] config.yaml contains valid path and language settings
- [ ] task.md exists and is parseable
- [ ] boundary.md exists and is parseable
- [ ] All 6 spec documents exist
- [ ] Source code directory exists
- [ ] Test directory exists
- [ ] Test framework is identified
- [ ] Target parameter validated
- [ ] Test-level parameter validated
- [ ] Execution-mode parameter validated
- [ ] Retry configuration loaded
- [ ] Test execution strategy determined
- [ ] Real E2E configuration loaded (if needed)

**Auto-continue to next step**

---

### Step 2: Load Boundary and Specifications

**Goal**: Load boundary rules and all specification documents for validation

**Actions**:
1. Read `task/{task_id}/boundary.md` to get Visible Scope, Expected Scope, Actual Scope
2. Parse all MUST/MUST_NOT rules from boundary.md
3. Read all specification documents: srs.md, sds.md, sts.md, cas.md, cis.md, css.md
4. Read rule files: base.md, source_code.md, test_code.md
5. Parse Trace ID references from specifications
6. Read test report template: `templates/test_template.md`

**Validation**:
- [ ] boundary.md contains Visible Scope with all 6 spec documents
- [ ] Expected Scope is empty (pre-test state)
- [ ] All spec documents are parseable
- [ ] Rule files exist and contain rules
- [ ] test_template.md is accessible

**Auto-continue to next step**

---

### Step 3: Execute Tests

**Goal**: Run all tests and collect results based on execution mode

**Actions**:

1. **Determine Test Execution Strategy**:
   - Based on `test_strategy` from Step 1
   - For each test level (unit, integration, e2e):
     - `mock`: Run tests with mocked dependencies
     - `real`: Run tests against real services

2. **Service Setup (for real/hybrid modes)**:
   - **IF execution_mode in ["real", "hybrid"]**:
     - Check if backend service is running
     - **IF not running AND real_e2e_config.services.auto_start == true**:
       - Start backend service using `src/start-all.bat` or `src/start-all.sh`
       - Wait for health check (`real_e2e_config.backend.health_check_path`)
       - Verify frontend build is ready
     - **ELSE IF not running**:
       - ERROR "Services not running. Either start services manually or enable auto_start in config"

3. **Execute Tests by Level**:

   **For Unit Tests**:
   ```bash
   # Always use mocks for unit tests
   cd <tests_dir>
   <test_framework_command> --run unit
   # Example: npm test -- --run unit
   # Example: pytest tests/unit/
   ```

   **For Integration Tests**:
   ```bash
   IF test_strategy.integration == "mock":
     # Run with mocked services
     <test_framework_command> --run integration --mock
   ELSE:
     # Run against real services
     <test_framework_command> --run integration --real
   ```

   **For E2E Tests**:
   ```bash
   IF test_strategy.e2e == "mock":
     # Run E2E with mocked backend
     <test_framework_command> --run e2e --mock
   ELSE:
     # Run E2E against real services
     # Ensure services are running
     <test_framework_command> --run e2e --real \
       --base-url=<real_e2e_config.frontend.base_url> \
       --backend-url=<real_e2e_config.backend.base_url>
   ```

4. **Capture Test Results**:
   - Total test count
   - Passed tests
   - Failed tests with error messages and stack traces
   - Test duration for each level
   - API call counts (for E2E in real mode)
   - Network request logs (for E2E in real mode)

5. **Determine Next Step**:
   - **IF all tests pass**: Proceed to Step 5 (Generate Report)
   - **IF any tests fail**: Proceed to Step 4 (Analyze and Fix)

**Validation**:
- [ ] Services started successfully (if real/hybrid mode)
- [ ] Health checks passed
- [ ] Test commands executed successfully
- [ ] Test output captured completely
- [ ] Test results parsed correctly
- [ ] Pass/fail status determined
- [ ] API call counts recorded (real E2E)
- [ ] Network logs captured (real E2E)

**Auto-continue to next step or Step 4**

---

### Step 4: Analyze and Fix Failures (Iterative)

**Goal**: Analyze test failures and fix source code iteratively

**Actions**:

For each test failure iteration:

1. **Analyze Failure**:
   - Read the failing test code to understand expected behavior
   - Read the corresponding source code
   - Identify the discrepancy causing the failure
   - Check which specification requirements are violated

2. **Validate Against Specifications**:
   - Verify the issue against SRS (functional requirements)
   - Verify against SDS (design specifications)
   - Verify against STS (test specifications)
   - Verify against CAS (architecture specifications)
   - Verify against CIS (interface specifications)
   - Verify against CSS (structure specifications)

3. **Validate Against Rules**:
   - Check compliance with base.md rules
   - Check compliance with source_code.md rules
   - Check compliance with test_code.md rules

4. **Modify Source Code**:
   - Identify the specific source code file(s) to modify
   - Apply minimal changes to fix the failing test
   - Ensure modification does not break other tests
   - Ensure modification maintains specification compliance
   - Write the modified source code back to file

5. **Update Boundary**:
   - Add the modified source file path to boundary.md Actual Scope
   - Record the reason for modification

6. **Re-run Tests**:
   - Execute all tests again
   - If new failures appear, repeat from step 1
   - If all tests pass, proceed to Step 5

**Validation**:
- [ ] Only source code is modified (never test code)
- [ ] All modifications comply with specifications
- [ ] All modifications comply with rules
- [ ] Modified files are tracked in Actual Scope
- [ ] No regression in previously passing tests

**Auto-continue to Step 5 when all tests pass**

---

### Step 5: Generate Test Report

**Goal**: Generate comprehensive test execution report

**Actions**:
1. Read `templates/test_template.md` for report structure
2. **CRITICAL**: Read language setting from config.yaml → specs.language
3. Collect all test execution data:
   - Test execution date and time
   - Test runner and framework
   - Overall status (PASSED/FAILED)
   - Test counts by layer (unit, integration, e2e)
   - Pass rates for each layer
   - Code coverage metrics if available
4. Populate test report sections using the determined language:
   - Executive Summary
   - Unit Test Results
   - Integration Test Results
   - E2E Test Results
   - Failure Analysis (if any failures occurred during iterations)
   - Traceability (mapping to STS Test Case IDs)
   - Test Environment
   - Detailed Test Logs
5. **CRITICAL**: Ensure all content matches the language specified in config.yaml
6. Write completed report to `task/{task_id}/test_report-{task_id}.md`

**Validation**:
- [ ] Report follows test_template.md structure
- [ ] All test results are accurately recorded
- [ ] Trace ID mappings are correct
- [ ] File is written to correct path
- [ ] Report language matches config.yaml setting

**Auto-continue to next step**

---

### Step 6: Generate Validation Report

**Purpose**: Generate validation report for test execution using validation_template.md.

**Actions**:

1. **Read Validation Template**:
   - Load `templates/validation_template.md`
   - Extract expected validation structure

2. **Collect Validation Results from Previous Steps**:
   - Step 1-5 validation results (test execution, source modifications, specification compliance)
   - Test pass rate validations
   - Boundary compliance checks

3. **Generate Validation Report**:
   - Fill validation_template.md sections with collected results
   - Use Section 6 (Detailed Validation) for test-specific details
   - Write to `{project.task.path}/{project.task.filename.report}` with `report_name="validation"`
   - Resolves to: `tasks/{task-id}/validation_report.md`

**Validation**:
- [ ] Validation template structure followed
- [ ] Previous steps' validation results collected and documented
- [ ] Validation report generated in task directory

**Auto-continue to next step**

---

### Step 7: Stage Completion

**Goal**: Display completion summary, cleanup services, wait for user confirmation

**Actions**:

1. **Service Cleanup (for real/hybrid modes)**:
   - **IF execution_mode in ["real", "hybrid"] AND real_e2e_config.services.shutdown_after == true**:
     - Stop backend service gracefully
     - Stop frontend dev server (if started)
     - Cleanup temporary files
     - Display: "Services stopped successfully"

2. **Display Stage Completion Block**

3. **Show test execution summary**:
   - Execution mode used
   - Test results by level
   - Modified source files (if any)

4. **Show test report location**

5. **Display Service Status** (if real/hybrid mode):
   - Whether services are still running
   - How to manually stop them if needed

6. **Wait for user confirmation**

**Stage Completion Block Format**:
```
=== Stage Completion: run-tests ===

Task ID: <task-id>
Status: SUCCESS

Execution Mode: <execution_mode>

Test Execution Summary:
Total Tests: <total_count>
Passed: <passed_count>
Failed: <failed_count>
Pass Rate: <pass_rate>%

Breakdown by Level:
- Unit: <unit_passed>/<unit_total> (<unit_pass_rate>%)
- Integration: <int_passed>/<int_total> (<int_pass_rate>%)
- E2E: <e2e_passed>/<e2e_total> (<e2e_pass_rate>%)

Modified Source Files:
- <modified-file-1>
- <modified-file-2>
...

Outputs:
- task/<task_id>/test_report-<task_id>.md

Service Status: <running/stopped>
Boundary Compliance: <count>/<total> passed
```

**Service Status Display**:
```
Services:
- Backend: <status> (PID: <pid> or "stopped")
- Frontend: <status> (PID: <pid> or "stopped")

To manually stop services:
- Windows: Task Manager → End Process
- Linux/Mac: kill <pid> or Ctrl+C in terminal
```

---

## 5. OUTPUTS

### 5.1 Files Created

| Type        | Config Path                               | Resolved Path                             |
| ----------- | ----------------------------------------- | ----------------------------------------- |
| test_report | `task/{task_id}/test_report-{task_id}.md` | `task/{task_id}/test_report-{task_id}.md` |
| validation_report | `task/{task_id}/validation_report.md` | `task/{task_id}/validation_report.md` |

**Report Template**: `{project.task.filename.report}` with `report_name="validation"` for validation report

### 5.2 Files Modified

| Type     | Config Path                                 | Resolved Path                |
| -------- | ------------------------------------------- | ---------------------------- |
| source   | `{project.mode.single.source.path}/*.<ext>` | `src/*.<ext>`                |
| boundary | `task/{task_id}/boundary.md`                | `task/{task_id}/boundary.md` |

### 5.3 Trace ID Summary

- **Created**: None (this stage executes and verifies, does not create new Trace IDs)
- **Inherited**: All Trace IDs from SRS, SDS, STS, CAS, CIS, CSS

### 5.4 Boundary Updates

**Actual Scope Updated**: Modified source code files are added to boundary.md Actual Scope

---

## 6. VALIDATION

### 6.1 Success Criteria

- [ ] All tests executed successfully
- [ ] All tests pass (100% pass rate)
- [ ] Test report generated and follows test_template.md structure
- [ ] Only source code was modified (test code unchanged)
- [ ] All source code modifications comply with specifications
- [ ] All source code modifications comply with rules
- [ ] Modified files tracked in boundary.md Actual Scope
- [ ] File paths match config.yaml resolution
- [ ] Validation report generated and follows validation_template.md structure
- [ ] Validation report contains test execution validation results

### 6.2 Quality Gates

| Gate                     | Check Method                                              | Pass Condition                |
| ------------------------ | --------------------------------------------------------- | ----------------------------- |
| Test execution           | Run tests and verify completion                           | Tests complete without errors |
| Pass rate                | Calculate passed / total                                  | 100% pass rate                |
| Source-only modification | Compare modified files with test directory                | No test files modified        |
| Specification compliance | Verify changes against SRS, SDS, STS, CAS, CIS, CSS       | All compliant                 |
| Rule compliance          | Verify changes against base, source_code, test_code rules | All compliant                 |
| Report structure         | Compare report with test_template.md                      | Structure matches             |
| Actual Scope updated     | Check boundary.md Actual Scope                            | All modified files listed     |

---

## 7. ERROR HANDLING

### Error Conditions

| Error Condition                       | Handling Action                      |
| ------------------------------------- | ------------------------------------ |
| config.yaml does not exist            | Report error and abort               |
| task.md or boundary.md does not exist | Report error and abort               |
| Specification documents missing       | Report error and abort               |
| Source code directory missing         | Report error and abort               |
| Test directory missing                | Report error and abort               |
| Test framework detection failed       | Show error, ask user to specify      |
| Test execution failed (framework)     | Show error, wait for handling        |
| No tests found to run                 | Warning, continue with empty report  |
| Source code modification failed       | Show error, wait for handling        |
| Cannot fix failing test               | Report issue, suggest manual review  |
| Test report generation failed         | Show error, wait for handling        |
| Rule validation fails                 | Show failed rules, wait for handling |

### Rollback Procedures

If test execution fails catastrophically:
1. Stop test execution
2. Preserve test output for debugging
3. Do NOT revert source code changes (successful fixes should be kept)
4. Document failure in test report if partially generated

If specification validation fails:
1. Identify which specification is violated
2. Determine if specification needs clarification
3. Document the discrepancy
4. Ask user for guidance

---

## 8. NOTES

- This stage operates in step mode with auto-continue between steps
- Test failures trigger iterative fix-and-retest loop
- Only source code may be modified; test code is immutable
- All source modifications must comply with all 6 specification documents
- All source modifications must comply with all applicable rules
- Modified files are tracked in boundary.md Actual Scope
- Test report provides full traceability to STS Test Case IDs
- Test execution continues until 100% pass rate is achieved
- If tests cannot pass due to specification conflicts, user intervention is required
- File paths are resolved from config.yaml; no hardcoded paths
- Test framework is auto-detected from project configuration
- Source code language from `project.mode.single.source.language` setting (or frontend/backend.source.language for separated mode)
- **Language Enforcement**: Test report content language MUST match `specs.language` in config.yaml (any language code is supported)
- Config file location: `.claude/skills/contract-coding/config.yaml`

---

## 9. RELATED FILES

| File Type | Path                                         | Description                 |
| --------- | -------------------------------------------- | --------------------------- |
| Config    | `.claude/skills/contract-coding/config.yaml` | Configuration file          |
| Boundary  | `rules/base.md`                              | Base rules                  |
| Boundary  | `rules/source_code.md`                       | Source code rules           |
| Boundary  | `rules/test_code.md`                         | Test code rules             |
| Template  | `templates/test_template.md`                 | Test report template        |
| Input     | `task/{task_id}/task.md`                     | Task definition             |
| Input     | `task/{task_id}/boundary.md`                 | Boundary rules              |
| Input     | `specs/srs.md`                               | Software Requirements Spec  |
| Input     | `specs/sds.md`                               | Software Design Spec        |
| Input     | `specs/sts.md`                               | Software Test Spec          |
| Input     | `specs/cas.md`                               | Component Architecture Spec |
| Input     | `specs/cis.md`                               | Component Interface Spec    |
| Input     | `specs/css.md`                               | Component Structure Spec    |
| Input     | `src/*.<ext>`                                | Source code files           |
| Input     | `tests/*.<ext>`                              | Test code files             |
| Output    | `task/{task_id}/test_report-{task_id}.md`    | Test execution report       |
