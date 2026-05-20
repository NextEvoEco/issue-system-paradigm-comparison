---
id: "run-tests"
version: "1.0"
est_token_cost: 12000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/source_code.md"
  - "rules/test_code.md"
  - "templates/test_template.md"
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
/stage run-tests --task-id <task-id>
```

### 2.2 Parameters

| Parameter   | Type   | Required | Default | Description     |
| ----------- | ------ | -------- | ------- | --------------- |
| `--task-id` | string | Yes      | -       | Task identifier |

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
  paths:
    specs_dir: "specs"
    source_dir: "src"
    tests_dir: "tests"

  language:
    specs: "en"  # Supported: en, zh-TW, zh-CN
    source: "typescript"
    test: "auto"
```

**Language Configuration**: Test report language is determined by `project.language.specs` in config.yaml (any language code is supported).

**Path Resolution**:

| Purpose          | Config Path                               | Resolved Path                                |
| ---------------- | ----------------------------------------- | -------------------------------------------- |
| Config file      | -                                         | `.claude/skills/contract-coding/config.yaml` |
| Task file        | `task/{task_id}/task.md`                  | `task/{task_id}/task.md`                     |
| Boundary file    | `task/{task_id}/boundary.md`              | `task/{task_id}/boundary.md`                 |
| Source directory | `{project.paths.source_dir}`              | `src/`                                       |
| Tests directory  | `{project.paths.tests_dir}`               | `tests/`                                     |
| Specs directory  | `{project.paths.specs_dir}`               | `specs/`                                     |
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

**Validation**:
- [ ] config.yaml contains valid path and language settings
- [ ] task.md exists and is parseable
- [ ] boundary.md exists and is parseable
- [ ] All 6 spec documents exist
- [ ] Source code directory exists
- [ ] Test directory exists
- [ ] Test framework is identified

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

**Goal**: Run all tests and collect results

**Actions**:
1. Determine test command based on test framework (jest, pytest, go test, etc.)
2. Execute tests from the project root directory
3. Capture test output including pass/fail status
4. Parse test results to identify:
   - Total test count
   - Passed tests
   - Failed tests with error messages
   - Test duration
5. If all tests pass, proceed to Step 5
6. If any tests fail, proceed to Step 4 for remediation

**Validation**:
- [ ] Test command executed successfully
- [ ] Test output captured completely
- [ ] Test results parsed correctly
- [ ] Pass/fail status determined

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
2. **CRITICAL**: Read language setting from config.yaml → project.language.specs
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

### Step 6: Stage Completion

**Goal**: Display completion summary, wait for user confirmation

**Actions**:
1. Display Stage Completion Block
2. Show test execution summary
3. List modified source files (if any)
4. Show test report location
5. Wait for user confirmation

**Stage Completion Block Format**:
```
=== Stage Completion: run-tests ===

Task ID: <task-id>
Status: SUCCESS

Test Execution Summary:
Total Tests: <total_count>
Passed: <passed_count>
Failed: <failed_count>
Pass Rate: <pass_rate>%

Modified Source Files:
- <modified-file-1>
- <modified-file-2>
...

Outputs:
- task/<task_id>/test_report-<task_id>.md

Boundary Compliance: <count>/<total> passed
```

**Wait for user confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

| Type        | Config Path                               | Resolved Path                             |
| ----------- | ----------------------------------------- | ----------------------------------------- |
| test_report | `task/{task_id}/test_report-{task_id}.md` | `task/{task_id}/test_report-{task_id}.md` |

### 5.2 Files Modified

| Type     | Config Path                          | Resolved Path                |
| -------- | ------------------------------------ | ---------------------------- |
| source   | `{project.paths.source_dir}/*.<ext>` | `src/*.<ext>`                |
| boundary | `task/{task_id}/boundary.md`         | `task/{task_id}/boundary.md` |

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
- Source code language from `project.language.source` setting
- **Language Enforcement**: Test report content language MUST match `project.language.specs` in config.yaml (any language code is supported)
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
