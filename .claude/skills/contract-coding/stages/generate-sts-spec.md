---
id: "generate-sts-spec"
version: "3.0"
est_token_cost: 25000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/spec.md"
  - "templates/sts_template.md"
  - "templates/validation_template.md"
  - "task/{task_id}/task.md"
  - "task/{task_id}/boundary.md"
  - "specs/srs.md"
  - "specs/sds.md"
  - "specs/cas.md"
  - "specs/cis.md"
  - "specs/css.md"
  - "source/"
---

# Generate STS Spec Stage

## 1. PURPOSE

Generate comprehensive Software Test Specification (STS) based on complete system design and implementation analysis.

STS defines test strategy and acceptance criteria for three test types:
- **Unit Tests**: Verify individual functions, methods, and classes in isolation (input from CSS, SRS)
- **Integration Tests**: Verify interactions between components and data flow (input from CAS, SRS)
- **End-to-End Tests**: Verify complete user workflows through the UI (input from SRS Test Story, source/)

This stage generates test specifications (what to test) after all design and implementation stages are complete, ensuring accurate and comprehensive test coverage based on the actual system architecture and implementation.

---

## 2. INPUTS

### 2.1 Syntax

```bash
/stage generate-sts-spec --task-id <task-id> [--file <path>] [--prompt <text>]
```

### 2.2 Parameters

| Parameter   | Type   | Required | Default | Description                  |
| ----------- | ------ | -------- | ------- | ---------------------------- |
| `--task-id` | string | Yes      | -       | Task identifier              |
| `--file`    | string | No       | -       | Existing STS file to analyze |
| `--prompt`  | string | No       | -       | User prompt/goal description |

### 2.3 Preconditions

- config.yaml exists and parseable
- task.md and boundary.md exist
- specs/srs.md, sds.md, cas.md, cis.md, css.md exist
- source/ directory exists (for E2E component reference)
- build-context stage complete

### 2.4 Configuration

Config: `skills/contract-coding/config.yaml`

```yaml
specs:
  path: "specs"
  language: "en"  # Supported: en, zh-TW, zh-CN, ja, ko, es, fr, de, pt, ru, ar, hi, it, nl, pl, tr, vi, th, id
```

**Language Configuration**: Document language is determined by `specs.language` in config.yaml (any language code is supported).

Resolution: `{specs.path}/sts.md` → `specs/sts.md`

---

## 3. CONTRACT

### 3.1 Rules

Comply with:
- `rules/base.md` - Base rules (BD, CN, TR, AR)
- `rules/spec.md` - Specification rules

### 3.2 Scope

**Included**:
- Extract/structure test scenarios from prompt or file
- Analyze existing STS, identify gaps
- Assign Trace IDs (STS-TC-UNIT-*, STS-TC-INT-*, STS-TC-E2E-*)
- Produce STS matching template with three test layers based on comprehensive specification analysis
- Maintain traceability to all relevant specification documents:
  - Unit tests → CSS, SRS
  - Integration tests → CAS, SRS
  - E2E tests → SRS Test Story, source/
- Update boundary.md Actual Scope
- Define test strategy and acceptance criteria (what to test)

**Excluded**: SRS, SDS, CAS, CIS, CSS, code generation, test implementation, test execution, generating concrete test values

> Comply with rules/spec.md and rules/base.md. Respect boundary.md Scope and update Actual Scope.

---

## 4. STEPS

### Step 1: Pre-flight Check

**Actions**:
1. Read config.yaml
2. Resolve paths: task.md, boundary.md, templates/sts_template.md, specs/sds.md
3. Verify files exist
4. Parse specs_dir and language settings

**Validation**:
- [ ] config.yaml valid
- [ ] task.md and boundary.md exist
- [ ] specs/srs.md, sds.md, cas.md, cis.md, css.md exist
- [ ] source/ directory accessible
- [ ] sts_template.md accessible
- [ ] specs_dir resolved

**Auto-continue**

---

### Step 2: Load Specifications and Context

**Actions**:
1. Read boundary.md
2. Parse MUST/MUST_NOT rules
3. Read sts_template.md
4. Identify Trace ID format rules
5. Read specs/srs.md (Test Story source for E2E tests)
6. Read specs/sds.md (Architecture reference for all test layers)
7. Read specs/cas.md (Component interfaces for Integration tests)
8. Read specs/cis.md (Concept implementations for test value reference)
9. Read specs/css.md (Functional units for Unit tests)
10. Analyze source/ directory structure (E2E component reference)

**Validation**:
- [ ] boundary.md contains Scope section
- [ ] Template structure complete
- [ ] Trace ID format rules defined
- [ ] All specification files loaded successfully
- [ ] SRS Test Story identified
- [ ] SDS architecture items identified
- [ ] CAS components and interfaces mapped
- [ ] CIS concept implementations analyzed
- [ ] CSS functional units listed
- [ ] Source directory structure analyzed

**Auto-continue**

---

### Step 3: Analyze Test Requirements

**Actions**:
1. If --file: read existing STS
2. If --prompt: parse user goal
3. Analyze test requirements by layer with specific inputs:

   **Unit Test Analysis** (STS-TC-UNIT-*):
   - Extract test requirements from srs.md (functional requirements)
   - Identify functional units from css.md (individual functions/methods)
   - Reference concept implementations from cis.md (test value guidance)
   - Reference architecture patterns from sds.md (design patterns)
   - Assign STS-TC-UNIT-* Trace IDs

   **Integration Test Analysis** (STS-TC-INT-*):
   - Extract test requirements from srs.md (integration scenarios)
   - Identify components and interfaces from cas.md (API contracts, data flows)
   - Reference concept application scenarios from cis.md (integration patterns)
   - Reference architecture from sds.md (component interactions)
   - Assign STS-TC-INT-* Trace IDs

   **E2E Test Analysis** (STS-TC-E2E-*):
   - Extract Test Story from srs.md (complete user workflows)
   - Analyze component structure from source/ (actual implementation)
   - Reference CSS functional units for workflow steps
   - Reference CAS component boundaries for workflow scope
   - Define complete user workflows with acceptance criteria
   - Assign STS-TC-E2E-* Trace IDs

4. Assign temporary Trace IDs with layer prefix
5. Compare with existing STS (if applicable)
6. Determine modifications

**Validation**:
- [ ] At least one test scenario identified per layer
- [ ] Test scenarios clear and appropriate for layer
- [ ] Trace ID format correct (STS-TC-UNIT-*, STS-TC-INT-*, STS-TC-E2E-*)
- [ ] Traceability to all specification documents maintained
- [ ] User goal understood
- [ ] Unit tests reference CSS functional units
- [ ] Integration tests reference CAS component interfaces
- [ ] E2E tests reference SRS Test Story
- [ ] All test layers have appropriate input sources documented

**Auto-continue**

---

### Step 4: Generate STS Document

**Actions**:
1. Load sts_template.md
2. Organize tests by layer and category based on comprehensive specification analysis:
   - Unit Test Suite (STS-TC-UNIT-*) - from CSS functional units and SRS requirements
   - Integration Test Suite (STS-TC-INT-*) - from CAS component interfaces and SRS scenarios
   - E2E Test Suite (STS-TC-E2E-*) - from SRS Test Story and source components
3. Assign Trace IDs: STS-TC-<LAYER>-<ID>
4. **CRITICAL**: Read language from `specs.language` in config.yaml and generate all content in that language
5. Fill all required sections with layer-specific content using the determined language
6. Ensure each test layer references its appropriate specification sources:
   - Unit tests: Reference CSS functional units and SRS requirement IDs
   - Integration tests: Reference CAS component/interface IDs and SRS scenario IDs
   - E2E tests: Reference SRS Test Story IDs and source component paths
7. Write to specs/sts.md
8. Verify output language matches config setting

**Validation**:
- [ ] Matches template structure
- [ ] All test items have Trace ID with layer prefix
- [ ] Trace IDs unique across all layers
- [ ] Path and language match config
- [ ] All items trace to specification documents:
  - Unit tests trace to CSS functional units and SRS requirements
  - Integration tests trace to CAS component interfaces and SRS scenarios
  - E2E tests trace to SRS Test Story and source components
- [ ] Unit tests have appropriate granularity (function-level)
- [ ] Integration tests have appropriate granularity (component-level)
- [ ] E2E tests have appropriate granularity (workflow-level)
- [ ] All MUST rules pass

**Auto-continue**

---

### Step 5: Update Boundary Actual Scope

**Actions**:
1. Read boundary.md
2. Navigate to Actual Scope
3. Add all Trace IDs with descriptions
4. Update count and categories
5. Document deviations
6. Establish traceability matrix to SDS
7. Save boundary.md

**Validation**:
- [ ] Actual Scope updated
- [ ] All Trace IDs listed
- [ ] Deviations documented
- [ ] Traceability to all specification documents established:
  - STS-TC-UNIT-* → CSS functional units, SRS requirements
  - STS-TC-INT-* → CAS component interfaces, SRS scenarios
  - STS-TC-E2E-* → SRS Test Story, source components
- [ ] boundary.md saved

**Auto-continue**

---

### Step 6: Generate Validation Report

**Purpose**: Generate validation report for generated STS document using validation_template.md.

**Actions**:

1. **Read Validation Template**:
   - Load `templates/validation_template.md`
   - Extract expected validation structure

2. **Collect Validation Results from Previous Steps**:
   - Step 1-5 validation results (STS generation, specification traceability, boundary compliance)
   - Template compliance checks
   - Language and path validations
   - Multi-specification traceability verification:
     - Unit tests → CSS, SRS
     - Integration tests → CAS, SRS
     - E2E tests → SRS Test Story, source/

3. **Generate Validation Report**:
   - Fill validation_template.md sections with collected results
   - Use Section 6 (Detailed Validation) for STS-specific details
   - Document all specification traceability relationships
   - Write to `{project.task.path}/{project.task.filename.report}` with `report_name="validation"`
   - Resolves to: `tasks/{task-id}/validation_report.md`

**Validation**:
- [ ] Validation template structure followed
- [ ] Previous steps' validation results collected and documented
- [ ] Validation report generated in task directory
- [ ] All specification traceability documented

**Auto-continue**

---

### Step 7: Stage Completion

**Output**:
```
=== Stage Completion: generate-sts-spec ===

Task ID: <task-id>
Status: SUCCESS

Outputs:
- specs/sts.md
- task/boundary.md (Actual Scope updated)

Trace IDs:
- STS-TC-UNIT: <count>
- STS-TC-INT: <count>
- STS-TC-E2E: <count>

Boundary Compliance: PASSED
SDS Traceability: 100%
```

**Wait for confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

| Type | Config Path                                            | Resolved Path                 | Description             |
| ---- | ------------------------------------------------------ | ----------------------------- | ----------------------- |
| spec | `{specs.path}/sts.md`                                 | `specs/sts.md`                | STS document            |
| task | `task/{task_id}/boundary.md`                         | `task/boundary.md`            | Actual Scope updated    |
| report | `{project.task.path}/{project.task.filename.report}` | `tasks/{task-id}/validation_report.md` | Validation report |

**Report Template**: `{project.task.filename.report}` with `report_name="validation"`

### 5.2 Trace ID Summary

- **Created**: STS-TC-UNIT-*, STS-TC-INT-*, STS-TC-E2E-*

---

## 6. VALIDATION

### 6.1 Success Criteria

- [ ] STS exists, parseable, matches template
- [ ] Trace IDs correct (STS-<TYPE>-<ID>) and unique
- [ ] Path and language match config
- [ ] All MUST rules pass
- [ ] boundary.md Actual Scope updated
- [ ] At least one test scenario included
- [ ] User goal reflected in STS
- [ ] All items trace to appropriate specification documents:
  - Unit tests → CSS functional units, SRS requirements
  - Integration tests → CAS component interfaces, SRS scenarios
  - E2E tests → SRS Test Story, source components
- [ ] Validation report generated and follows validation_template.md structure

### 6.2 Quality Gates

| Gate                | Check Method                  | Pass Condition                 |
| ------------------- | ----------------------------- | ------------------------------ |
| Trace ID uniqueness | Validate IDs                  | No duplicates across layers    |
| Template compliance | Compare with sts_template.md  | All sections present           |
| Boundary compliance | Check MUST/MUST_NOT           | 100% MUST pass                 |
| Specification traceability | Verify all items trace to appropriate specs | 100% traceability to CSS, CAS, SRS, source |
| Test layer coverage | Verify layer distribution     | Unit, Integration, E2E present |
| Multi-spec input validation | Verify each layer uses correct inputs | Unit→CSS/SRS, Integration→CAS/SRS, E2E→SRS/source |

---

## 7. ERROR HANDLING

| Error Condition         | Action              |
| ----------------------- | ------------------- |
| Config/template missing | Abort               |
| Required specifications not found (SRS, SDS, CAS, CIS, CSS) | Abort               |
| Source directory inaccessible | Abort               |
| Test extraction         | Show error, wait    |
| Trace ID violation      | Show invalid, wait  |
| STS write failed        | Show error, wait    |
| Validation failed       | Show failures, wait |
| Broken specification traceability | Show unlinked items with missing source specification, wait |

**Rollback**:
- STS fails: Delete partial specs/sts.md
- boundary.md fails: Keep STS, manual update
- Validation fails: Display report, wait
- Broken traceability: Show unlinked items with their expected specification source, wait

---

## 8. NOTES

- Handles new STS generation and existing STS adjustment
- Paths from config.yaml, no hardcoding
- **Language Enforcement**: Output language MUST match `specs.language` in config.yaml (any language code is supported)
- Path: specs.path
- Auto-continue after steps, confirm after completion
- Trace ID format: STS-TC-<LAYER>-<ID> where LAYER ∈ {UNIT, INT, E2E}
- Comply with boundary.md Scope, update Actual Scope
- All test items MUST trace to appropriate specification documents:
  - Unit tests → CSS functional units and SRS requirements
  - Integration tests → CAS component interfaces and SRS scenarios
  - E2E tests → SRS Test Story and source components
- Test layer differences:
  - **Unit**: Isolated function testing, mocked dependencies, fast execution
  - **Integration**: Component interaction testing, real dependencies, medium execution
  - **E2E**: Full workflow testing, real UI and browser, slow execution
- Multi-specification input strategy ensures comprehensive test coverage based on complete system design and implementation

---

## 9. RELATED FILES

| File Type | Path                                             | Description     |
| --------- | ------------------------------------------------ | --------------- |
| Config    | skills/contract-coding/config.yaml               | Configuration   |
| Rules     | skills/contract-coding/rules/base.md             | Base rules      |
| Rules     | skills/contract-coding/rules/spec.md             | Spec rules      |
| Template  | skills/contract-coding/templates/sts_template.md | STS template    |
| Input     | task/{task_id}/task.md                           | Task definition |
| Input     | task/{task_id}/boundary.md                       | Boundary rules  |
| Input     | specs/srs.md                                     | Requirements and Test Story source |
| Input     | specs/sds.md                                     | Architecture reference |
| Input     | specs/cas.md                                     | Component architecture and interfaces |
| Input     | specs/cis.md                                     | Concept implementations reference |
| Input     | specs/css.md                                     | Functional units and specifications |
| Input     | source/                                         | Implementation reference for E2E |
| Output    | specs/sts.md                                     | Generated STS   |
