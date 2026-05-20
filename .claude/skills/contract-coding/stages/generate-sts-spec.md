---
id: "generate-sts-spec"
version: "1.0"
est_token_cost: 18000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/spec.md"
  - "templates/sts_template.md"
  - "task/{task_id}/task.md"
  - "task/{task_id}/boundary.md"
  - "specs/sds.md"
---

# Generate STS Spec Stage

## 1. PURPOSE

Analyze and adjust Software Test Specification (STS) based on user goal or existing file.

STS covers three test types:
- **Unit Tests**: Verify individual functions, methods, and classes in isolation
- **Integration Tests**: Verify interactions between components and data flow
- **End-to-End Tests**: Verify complete user workflows through the UI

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
- specs/sds.md exists
- build-context stage complete

### 2.4 Configuration

Config: `skills/contract-coding/config.yaml`

```yaml
project:
  paths:
    specs_dir: "specs"
  language:
    specs: "en"  # Supported: en, zh-TW, zh-CN
```

**Language Configuration**: Document language is determined by `project.language.specs` in config.yaml (e.g., en, zh-TW, zh-CN, ja, etc.).

Resolution: `{project.paths.specs_dir}/sts.md` → `specs/sts.md`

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
- Produce STS matching template with three test layers
- Maintain traceability to SDS
- Update boundary.md Actual Scope

**Excluded**: SRS, SDS, code generation, test execution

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
- [ ] sds.md exists
- [ ] sts_template.md accessible
- [ ] specs_dir resolved

**Auto-continue**

---

### Step 2: Load Boundary, Template and SDS

**Actions**:
1. Read boundary.md
2. Parse MUST/MUST_NOT rules
3. Read sts_template.md
4. Identify Trace ID format rules
5. Read specs/sds.md

**Validation**:
- [ ] boundary.md contains Scope section
- [ ] Template structure complete
- [ ] Trace ID format rules defined
- [ ] SDS design items identified

**Auto-continue**

---

### Step 3: Analyze Test Requirements

**Actions**:
1. If --file: read existing STS
2. If --prompt: parse user goal
3. Map SDS design items to test scenarios
4. Identify test scenarios by layer:
   - **Unit Tests**: Test individual functions (e.g., Issue.validateStatus())
   - **Integration Tests**: Test component interactions (e.g., Controller → Model → Database)
   - **E2E Tests**: Test user workflows (e.g., Login → Create Issue → Logout)
5. Assign temporary Trace IDs with layer prefix
6. Compare with existing STS (if applicable)
7. Determine modifications

**Validation**:
- [ ] At least one test scenario identified per layer
- [ ] Test scenarios clear and appropriate for layer
- [ ] Trace ID format correct (STS-TC-UNIT-*, STS-TC-INT-*, STS-TC-E2E-*)
- [ ] Traceability to SDS maintained
- [ ] User goal understood

**Auto-continue**

---

### Step 4: Generate STS Document

**Actions**:
1. Load sts_template.md
2. Organize tests by layer and category:
   - Unit Test Suite (STS-TC-UNIT-*)
   - Integration Test Suite (STS-TC-INT-*)
   - E2E Test Suite (STS-TC-E2E-*)
3. Assign Trace IDs: STS-TC-<LAYER>-<ID>
4. **CRITICAL**: Read language from `project.language.specs` in config.yaml and generate all content in that language
5. Fill all required sections with layer-specific content using the determined language
6. Write to specs/sts.md
7. Verify output language matches config setting

**Validation**:
- [ ] Matches template structure
- [ ] All test items have Trace ID with layer prefix
- [ ] Trace IDs unique across all layers
- [ ] Path and language match config
- [ ] All items trace to SDS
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
- [ ] Traceability to SDS established
- [ ] boundary.md saved

**Auto-continue**

---

### Step 6: Stage Completion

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

| Type | Config Path                        | Resolved Path      | Description          |
| ---- | ---------------------------------- | ------------------ | -------------------- |
| spec | `{project.paths.specs_dir}/sts.md` | `specs/sts.md`     | STS document         |
| task | `task/{task_id}/boundary.md`       | `task/boundary.md` | Actual Scope updated |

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
- [ ] All items trace to SDS

### 6.2 Quality Gates

| Gate                | Check Method                  | Pass Condition                 |
| ------------------- | ----------------------------- | ------------------------------ |
| Trace ID uniqueness | Validate IDs                  | No duplicates across layers    |
| Template compliance | Compare with sts_template.md  | All sections present           |
| Boundary compliance | Check MUST/MUST_NOT           | 100% MUST pass                 |
| SDS traceability    | Verify all items trace to SDS | 100% traceability              |
| Test layer coverage | Verify layer distribution     | Unit, Integration, E2E present |

---

## 7. ERROR HANDLING

| Error Condition         | Action              |
| ----------------------- | ------------------- |
| Config/template missing | Abort               |
| SDS not found           | Abort               |
| Test extraction         | Show error, wait    |
| Trace ID violation      | Show invalid, wait  |
| STS write failed        | Show error, wait    |
| Validation failed       | Show failures, wait |
| Broken SDS traceability | Show unlinked, wait |

**Rollback**:
- STS fails: Delete partial specs/sts.md
- boundary.md fails: Keep STS, manual update
- Validation fails: Display report, wait
- Broken traceability: Show unlinked items, wait

---

## 8. NOTES

- Handles new STS generation and existing STS adjustment
- Paths from config.yaml, no hardcoding
- **Language Enforcement**: Output language MUST match `project.language.specs` in config.yaml (any language code is supported)
- Path: project.paths.specs_dir
- Auto-continue after steps, confirm after completion
- Trace ID format: STS-TC-<LAYER>-<ID> where LAYER ∈ {UNIT, INT, E2E}
- Comply with boundary.md Scope, update Actual Scope
- All test items MUST trace to SDS
- Test layer differences:
  - **Unit**: Isolated function testing, mocked dependencies, fast execution
  - **Integration**: Component interaction testing, real dependencies, medium execution
  - **E2E**: Full workflow testing, real UI and browser, slow execution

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
| Input     | specs/sds.md                                     | Upstream SDS    |
| Output    | specs/sts.md                                     | Generated STS   |
