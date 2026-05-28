---
id: "generate-quality-report"
version: "2.3"
est_token_cost: 10000
depends_on:
  - "config.yaml"
  - "templates/quality_template.md"
---

# Generate Quality Report Stage

## 1. PURPOSE

Generate comprehensive quality report measuring source code implementation coverage, test code implementation coverage, test execution pass rate, and traceability completeness. This is the quality analysis mode when `/analysis --mode quality` is executed.

---

## 2. INPUTS

### 2.1 Syntax

```bash
/stage generate-quality-report --task-id <task-id>
```

**Triggered by**: `/analysis --mode quality`

### 2.2 Parameters

| Parameter   | Type   | Required | Default | Description     |
| ----------- | ------ | -------- | ------- | --------------- |
| `--task-id` | string | Yes      | -       | Task identifier |

### 2.3 Preconditions

- config.yaml exists and parseable
- task.md exists and parseable (if not, uses current task context)
- Required specs/source/test files exist
- quality_template.md exists and is valid

### 2.4 Configuration

Config: `skills/contract-coding/config.yaml`

```yaml
specs:
  path: "specs"
  language: "en"  # Supported: en, zh-TW, zh-CN, ja, ko, es, fr, de, pt, ru, ar, hi, it, nl, pl, tr, vi, th, id

project:
  mode:
    type: "fullstack"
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
```

**Language Configuration**: Report content language is determined by `specs.language` in config.yaml (section titles remain in English).

**Report Path Configuration**: Report file is generated at `{project.task.path}/{project.task.filename.report}` with `report_name="quality"`, resolving to `tasks/{task-id}/quality_report.md`. This is a one-time task output, stored in task directory, not in specs directory.

**Quality Thresholds Configuration**: All status determinations use thresholds from `quality.thresholds` section in config.yaml.

---

## 3. CONTRACT

### 3.1 MUST

- Output matches quality_template.md structure EXACTLY (6 sections with English titles)
- Report content language MUST match specs.language from config.yaml
- Include all 6 major sections: Executive Summary, Source Code Coverage, Test Code Coverage, Test Execution Results, Traceability Analysis, Recommendations
- Calculate source code coverage: (Implemented Spec Items / Total Spec Items) × 100%
- Calculate test code coverage: (Implemented Test Cases / Total Test Cases) × 100%
- Calculate test pass rate: (Passed Tests / Total Executed Tests) × 100%
- Calculate traceability completeness: (Complete Chains / Total Chains) × 100%
- Extract all Trace IDs from specifications and code
- Apply configurable thresholds from config.yaml
- Validate template structure BEFORE generating report
- Validate language consistency AFTER generating report
- Wait for user confirmation after completion

### 3.2 MUST_NOT

- Skip any steps
- Generate new Trace IDs (only extract existing)
- Modify existing spec or code files
- Require confirmation after steps (only after stage completion)
- Hardcode file paths
- Analyze files outside project scope
- Skip template structure validation
- Hardcode threshold values (always read from config)
- Hardcode language values (always read from config)
- Generate report in different language than config specifies
- Add extra sections beyond the 6 defined sections
- Change section titles from English

### 3.3 Scope

**Included**:
- Extract Trace IDs from specs (SRS, SDS, STS, CAS, CIS, CSS) and code
- Calculate source code coverage metrics
- Calculate test code coverage metrics
- Calculate test pass rate metrics
- Calculate traceability completeness
- Generate quality report with recommendations
- Validate template structure compliance
- Validate language consistency

**Excluded**:
- Generate new specs or code
- Modify existing files
- Run tests (test execution results are read from existing test runs)
- Language translation (language is determined by config)

### 3.4 Boundary Reference

> Comply with rules/base.md, rules/spec.md, rules/test_code.md, rules/source_code.md, rules/quality.md

---

## 4. STEPS

### Step 1: Pre-flight Check

**Actions**:
1. Read config.yaml
2. Read task.md (or use current task context)
3. Resolve paths: specs, source, tests directories
4. Verify required files exist
5. Read quality thresholds from config.yaml

**Validation**:
- [ ] config.yaml valid and parseable
- [ ] task.md exists or current context available
- [ ] quality_template.md accessible
- [ ] Required directories exist
- [ ] Quality thresholds loaded from config

**Auto-continue**

---

### Step 2: Load Boundary and Template

**Actions**:
1. Read boundary rules: base.md, spec.md, test_code.md, source_code.md, quality.md
2. Read templates/quality_template.md
3. Extract and validate template structure

**Validation**:
- [ ] All rule files exist
- [ ] Template file exists
- [ ] Template has exactly 6 major sections
- [ ] Template section titles are in English
- [ ] Template structure is valid

**Auto-continue**

---

### Step 3: Extract Trace IDs from Specifications

**Actions**:
1. Scan spec documents (srs.md, sds.md, sts.md, cas.md, cis.md, css.md)
2. Extract all Trace IDs by type:
   - SRS: FR-*, NFR-*, CON-*
   - SDS: SDS-DES-*, SDS-FLW-*, SDS-INT-*, SDS-XCUT-*, SDS-ERR-*, SDS-OPS-*
   - STS: STS-TC-*, STS-TD-*, STS-TE-*
   - CAS: CAS-AC-*, CAS-DC-*, CAS-TC-*, CAS-IC-*, CAS-INT-*
   - CIS: DC-*
   - CSS: PK-*, CL-*, FN-*, FL-*
3. Count total spec items by type
4. Document totals for coverage calculation

**Validation**:
- [ ] All Trace IDs extracted from specs
- [ ] Format validated
- [ ] Totals calculated correctly
- [ ] All spec types covered

**Auto-continue**

---

### Step 4: Extract Trace IDs from Source Code

**Actions**:
1. Scan source files for Trace ID references
2. Extract CODE-* and IMPL-* Trace IDs
3. Count implemented spec items by type
4. Identify orphan code (code without Trace ID)
5. Trace each CODE-* ID back to spec items

**Validation**:
- [ ] All Trace IDs extracted from source code
- [ ] Implementation counts correct
- [ ] Orphan code identified
- [ ] Traceability links established

**Auto-continue**

---

### Step 5: Extract Trace IDs from Test Code

**Actions**:
1. Scan test files for Trace ID references
2. Extract TEST-UNIT-*, TEST-INT-*, TEST-E2E-* Trace IDs
3. Count implemented test cases by level
4. Identify orphan tests (tests without Trace ID)
5. Trace each TEST-* ID back to STS test cases

**Validation**:
- [ ] All Trace IDs extracted from test code
- [ ] Test implementation counts correct
- [ ] Orphan tests identified
- [ ] Traceability links established

**Auto-continue**

---

### Step 6: Calculate Source Code Coverage

**Actions**:
1. Calculate coverage by spec type:
   - SDS Coverage: (CODE-* tracing to SDS-DES-* / Total SDS-DES-*) × 100%
   - CAS Coverage: (CODE-* tracing to CAS-* / Total CAS-*) × 100%
   - CIS Coverage: (CODE-* tracing to DC-* / Total DC-*) × 100%
   - CSS Coverage: (CODE-* tracing to CSS-* / Total CSS-*) × 100%
2. Calculate overall source code coverage:
   - Total Implemented / Total Spec Items × 100%
3. Determine status (PASS/WARNING/FAIL) using thresholds from config
4. Identify missing implementations

**Validation**:
- [ ] Coverage calculations mathematically correct
- [ ] Percentages match formula
- [ ] Status determined by config thresholds
- [ ] Missing implementations listed

**Auto-continue**

---

### Step 7: Calculate Test Code Coverage

**Actions**:
1. Calculate coverage by test level:
   - Unit Test Coverage: (TEST-UNIT-* / STS-TC-*) × 100%
   - Integration Test Coverage: (TEST-INT-* / STS-TC-*) × 100%
   - E2E Test Coverage: (TEST-E2E-* / STS-TC-*) × 100%
2. Calculate overall test code coverage:
   - Total TEST-* / Total STS-TC-* × 100%
3. Determine status (PASS/WARNING/FAIL) using thresholds from config
4. Identify missing tests

**Validation**:
- [ ] Coverage calculations mathematically correct
- [ ] Percentages match formula
- [ ] Status determined by config thresholds
- [ ] Missing tests listed

**Auto-continue**

---

### Step 8: Calculate Test Pass Rate

**Actions**:
1. Read test execution results (if available)
2. Count passed tests by level
3. Count failed tests by level
4. Calculate pass rate:
   - Passed Tests / Total Executed Tests × 100%
5. Determine status (PASS/WARNING/FAIL) using thresholds from config
6. List failed tests with error details

**Validation**:
- [ ] Pass rate calculations correct
- [ ] Status determined by config thresholds
- [ ] Failed tests documented
- [ ] If no test results, mark as PENDING

**Auto-continue**

---

### Step 9: Calculate Traceability Completeness

**Actions**:
1. Build traceability chains: SRS → SDS → STS → CAS → CIS → CSS → CODE → TEST
2. Determine chain status for each requirement:
   - COMPLETE: All links present
   - PARTIAL: Some links missing
   - PENDING: Not yet implemented
   - BROKEN: Links broken
3. Calculate completeness:
   - Complete Chains / Total Chains × 100%
4. Determine status (PASS/WARNING/FAIL) using thresholds from config
5. Identify broken chains and missing links

**Validation**:
- [ ] All requirements traced through chain
- [ ] Chain status correct
- [ ] Completeness percentage accurate
- [ ] Status determined by config thresholds
- [ ] Broken chains documented

**Auto-continue**

---

### Step 10: Generate Quality Report

**Actions**:
1. Read language setting from config.yaml → specs.language
2. Generate report content using language variable (section titles remain English)
3. **CRITICAL**: Ensure all content matches the language specified in config.yaml
4. Fill all 6 sections following template structure EXACTLY:
   - Section 1: Executive Summary
   - Section 2: Source Code Coverage Analysis
   - Section 3: Test Code Coverage Analysis
   - Section 4: Test Execution Results
   - Section 5: Traceability Analysis
   - Section 6: Recommendations
5. **DO NOT** add extra sections beyond template
6. Write to `{project.task.path}/{project.task.filename.report}` with report_name="quality"
   (resolves to: tasks/{task-id}/quality_report.md)

**Validation**:
- [ ] Matches template structure exactly (6 major sections)
- [ ] Section titles in English
- [ ] All sections complete
- [ ] Language matches config.yaml (verify content language)
- [ ] Filename uses project.task.filename.report template
- [ ] File path uses project.task.path (task directory, not specs directory)
- [ ] No extra sections added

**Auto-continue**

---

### Step 11: Post-Generation Validation

**Actions**:
1. Read generated report file
2. **Language Validation**:
   - Check report header and title match language from config
   - Sample content verification (first paragraph of each section)
   - Confirm no language mixing
   - Verify section titles remain in English
3. **Structure Validation**:
   - Count major sections (must be exactly 6)
   - Verify section titles match template (English titles)
4. **Content Validation**:
   - All metrics present and correctly calculated
   - All thresholds applied from config
   - Recommendations based on findings
   - Report language consistent throughout

**Validation**:
- [ ] Report language matches config.yaml
- [ ] Report structure matches template (6 sections)
- [ ] Section titles match template exactly (English)
- [ ] All required content present
- [ ] No extra sections beyond template
- [ ] Calculations verified correct

**Auto-continue**

---

### Step 12: Stage Completion

**Output**:
```
=== Stage Completion: generate-quality-report ===

Task ID: <task-id>
Status: SUCCESS

Mode: Quality Analysis
Outputs:
- tasks/{task-id}/quality_report.md (from project.task.path and project.task.filename.report template)

Configuration Verified:
- Language: <language-from-config>
- Filename Template: project.task.filename.report = "{report_name}_report.md" (report_name="quality")
- File Location: project.task.path = "tasks/{task-id}" (one-time task output, not in specs directory)
- Template Structure: 6 major sections (English titles)
- Thresholds: source_coverage=<pass>/<warning>, test_coverage=<pass>/<warning>, test_pass_rate=<pass>/<warning>, traceability=<pass>/<warning>

Quality Metrics:
- Source Code Coverage: <percentage>% (<status>)
- Test Code Coverage: <percentage>% (<status>)
- Test Pass Rate: <percentage>% (<status>)
- Traceability Completeness: <percentage>% (<status>)

Validation Results:
- Template Structure: PASS
- Language Consistency: PASS
- Calculation Accuracy: PASS
- Boundary Compliance: <count>/<total> passed
```

**Wait for confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

| Type | Config Path                                          | Resolved Path                                 |
| ---- | ---------------------------------------------------- | --------------------------------------------- |
| task | `{project.task.path}/{project.task.filename.report}` | `tasks/{task-id}/quality_report-{task_id}.md` |

**Filename Template**: `{report_name}_report.md` where `{report_name}` = "quality"
**Note**: Report is a one-time task output, stored in task directory, not specs directory

### 5.2 Quality Metrics Summary

- **Source Code Coverage**: (Implemented Spec Items / Total Spec Items) × 100%
- **Test Code Coverage**: (Implemented Test Cases / Total Test Cases) × 100%
- **Test Pass Rate**: (Passed Tests / Total Executed Tests) × 100%
- **Traceability Completeness**: (Complete Chains / Total Chains) × 100%

### 5.3 Thresholds Configuration

- **Source**: `config.yaml` → `quality.thresholds`
- **Application**: All status determinations use these thresholds
- **Validation**: Thresholds are configurable per project

### 5.4 Language Configuration

- **Source**: `config.yaml` → `specs.language`
- **Application**: All report content MUST use this language (section titles remain English)
- **Validation**: Post-generation verification confirms consistency

---

## 6. VALIDATION

### 6.1 Success Criteria

- [ ] Report exists and parseable
- [ ] Report structure matches template EXACTLY (6 major sections)
- [ ] Section titles are in English
- [ ] Report language matches config.yaml exactly
- [ ] All coverage calculations are mathematically correct
- [ ] All thresholds applied from config.yaml
- [ ] Trace ID format correct
- [ ] File path matches project.task.path/project.task.filename.report template (stored in task directory, not specs directory)
- [ ] Boundary rules pass
- [ ] All spec types analyzed
- [ ] All test levels covered
- [ ] Traceability chains complete
- [ ] Recommendations based on findings
- [ ] No extra sections beyond template

### 6.2 Quality Gates

| Gate                  | Check Method                                                                                   | Pass Condition                                    |
| --------------------- | ---------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| Template structure    | Count major sections from template and report                                                  | Both have exactly 6 sections                      |
| Section titles        | Verify section titles are in English                                                           | All titles match template                         |
| Calculation accuracy  | Verify coverage formulas                                                                       | Calculations mathematically correct               |
| Threshold application | Compare with config.yaml                                                                       | Thresholds applied correctly                      |
| Language consistency  | Read config, sample report content                                                             | Content matches config language                   |
| Language source       | Verify language variable origin                                                                | From config.yaml, not hardcoded                   |
| Trace ID format       | Validate against rules                                                                         | All valid                                         |
| Path compliance       | Verify file is in project.task.path and filename follows project.task.filename.report template | File in task directory, filename matches template |
| Boundary compliance   | Check all rules                                                                                | 100% pass                                         |
| Metric completeness   | Verify all 4 metrics present                                                                   | All metrics calculated                            |
| Traceability          | Verify chains built correctly                                                                  | All chains traced                                 |

### 6.3 Coverage Calculation Validation

**Source Code Coverage**:
```
Total Spec Items = SDS-DES-* + CAS-* + DC-* + CSS-*
Implemented Items = Count of CODE-* or IMPL-* in source code
Coverage = (Implemented Items / Total Spec Items) × 100%
```

**Test Code Coverage**:
```
Total Test Cases = Count of STS-TC-*
Implemented Tests = Count of TEST-UNIT-* + TEST-INT-* + TEST-E2E-*
Coverage = (Implemented Tests / Total Test Cases) × 100%
```

**Test Pass Rate**:
```
Pass Rate = (Passed Tests / Total Executed Tests) × 100%
```

**Traceability Completeness**:
```
Complete Chains = Count of requirements with complete chains
Total Chains = Count of all requirements
Completeness = (Complete Chains / Total Chains) × 100%
```

---

## 7. ERROR HANDLING

| Error Condition             | Action                      |
| --------------------------- | --------------------------- |
| config.yaml missing         | Abort                       |
| config.yaml invalid         | Abort                       |
| task.md missing             | Use current task context    |
| quality_template.md missing | Abort                       |
| Template structure invalid  | Abort with structure error  |
| Language not set in config  | Abort with config error     |
| Language empty in config    | Abort with config error     |
| Thresholds not in config    | Use default thresholds      |
| Boundary load failed        | Abort                       |
| Spec files not found        | Report error, continue      |
| Source files not found      | Report error, continue      |
| Test files not found        | Report error, continue      |
| Extraction failed           | Show error, wait            |
| Calculation failed          | Show error, wait            |
| Report structure mismatch   | Fail validation, retry      |
| Language mismatch detected  | Fail validation, regenerate |
| Write failed                | Show error, wait            |
| Validation failed           | Show failures, wait         |

**Rollback**: Delete generated report file from project.task.path on validation failure (file is in task directory, not specs directory)

**Graceful Degradation**: If source or test files don't exist, report as PENDING with 0% coverage

---

## 8. NOTES

- Quality analysis only: does not generate new specs or code
- File paths from config.yaml, no hardcoding
- **Language Enforcement**: Report content language MUST match `specs.language` in config.yaml (any language code is supported)
- **Section Title Enforcement**: Section titles MUST remain in English as per template
- **Thresholds MUST be loaded from config.yaml**
- **Template structure MUST be validated before generation**
- **Language MUST be validated after generation**
- Auto-continue after steps, wait after stage completion
- Extracts existing Trace IDs, does not create new ones
- Gracefully handles missing files (reports as PENDING)
- Template structure is immutable (6 sections with English titles)
- All calculations follow documented formulas exactly
- Recommendations are generated based on gap analysis

---

## 9. Related Files

| File Type | Path                                               | Description                                                               |
| --------- | -------------------------------------------------- | ------------------------------------------------------------------------- |
| Config    | skills/contract-coding/config.yaml                 | Skill configuration                                                       |
| Boundary  | rules/base.md                                      | Base rules                                                                |
| Boundary  | rules/spec.md                                      | Spec rules                                                                |
| Boundary  | rules/test_code.md                                 | Test code rules                                                           |
| Boundary  | rules/source_code.md                               | Source code rules                                                         |
| Boundary  | rules/quality.md                                   | Quality rules                                                             |
| Template  | templates/quality_template.md                      | Report template                                                           |
| Input     | task.md                                            | Task definition                                                           |
| Input     | {specs.path}/*.md                                  | Specs documents                                                           |
| Input     | {project.mode.single.source.path}/**/*             | Source files                                                              |
| Input     | {project.mode.single.tests.path}/**/*              | Test files                                                                |
| Output    | {project.task.path}/{project.task.filename.report} | Quality analysis report (report_name="quality", stored in task directory) |
