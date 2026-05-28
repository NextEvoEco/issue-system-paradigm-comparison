---
id: "generate-cas-spec"
version: "2.3"
est_token_cost: 15000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/spec.md"
  - "templates/cas_template.md"
  - "templates/validation_template.md"
  - "task/{task_id}/task.md"
  - "task/{task_id}/boundary.md"
---

# Generate CAS Spec Stage

## 1. PURPOSE

Analyze and adjust Coding Architecture Specification (CAS) based on user goal or existing file.

**CAS Focus**: CAS serves as the **programming architecture specification** focusing on:
- **Programming Architecture Constraints** - Language-specific architectural boundaries and rules
- **Concrete Implementation Patterns** - Framework-specific patterns and implementation approaches
- **Technology Stack Decisions** - Programming languages, frameworks, libraries, and tools
- **Integration Architecture** - Language-level integration patterns and APIs
- **Module and Package Organization** - Programming-level module structure and dependencies

**Relationship to SDS**: While SDS defines **abstract design concepts**, CAS defines how those concepts
are **concretely implemented** in specific programming languages and frameworks.

---

## 2. INPUTS

### 2.1 Syntax

```bash
/stage generate-cas-spec --task-id <task-id> [--file <path>] [--prompt <text>]
```

### 2.2 Parameters

| Parameter   | Type   | Required | Default | Description                  |
| ----------- | ------ | -------- | ------- | ---------------------------- |
| `--task-id` | string | Yes      | -       | Task identifier              |
| `--file`    | string | No       | -       | Existing CAS file to analyze |
| `--prompt`  | string | No       | -       | User prompt/goal description |

### 2.3 Preconditions

- config.yaml exists and parseable
- task.md and boundary.md exist
- build-context stage complete

### 2.4 Configuration

Config: `skills/contract-coding/config.yaml`

```yaml
specs:
  path: "specs"
  language: "en"  # Supported: en, zh-TW, zh-CN, ja, ko, es, fr, de, pt, ru, ar, hi, it, nl, pl, tr, vi, th, id
```

**Language Configuration**: Document language is determined by `specs.language` in config.yaml (any language code is supported).

Resolution: `{specs.path}/cas.md` → `specs/cas.md`

---

## 3. CONTRACT

### 3.1 Rules

Comply with:
- `rules/base.md` - Base rules (BD, CN, TR, AR)
- `rules/spec.md` - Specification rules

### 3.2 Scope

**Included**:
- Extract/structure **programming architecture constraints** from prompt or file
- Define **language-specific architectural patterns** and frameworks
- Specify **technology stack decisions** (programming languages, libraries, tools)
- Establish **integration architecture** at the programming language level
- Define **module organization** specific to chosen technologies
- Analyze existing CAS, identify gaps
- Assign Trace IDs (CAS-AC-*, CAS-DC-*, CAS-TC-*, CAS-IC-*, CAS-INT-*)
- Produce CAS matching template
- Maintain traceability to SRS/SDS
- Update boundary.md Actual Scope

**Excluded**: Abstract design concepts (SDS), conceptual decisions without language context (CIS), detailed code structure (CSS)

**Excluded**: SRS, SDS, code implementation, test execution

> Comply with rules/spec.md and rules/base.md. Respect boundary.md Scope and update Actual Scope.

---

## 4. STEPS

### Step 1: Pre-flight Check

**Actions**:
1. Read config.yaml
2. Resolve paths: task.md, boundary.md, templates/cas_template.md
3. Verify files exist
4. Parse specs_dir and language settings

**Validation**:
- [ ] config.yaml valid
- [ ] task.md and boundary.md exist
- [ ] cas_template.md accessible
- [ ] specs_dir resolved

**Auto-continue**

---

### Step 2: Load Boundary and Template

**Actions**:
1. Read boundary.md
2. Parse MUST/MUST_NOT rules
3. Read cas_template.md
4. Identify Trace ID format rules
5. Read upstream specs (SRS, SDS)

**Validation**:
- [ ] boundary.md contains Scope section
- [ ] Template structure complete
- [ ] Trace ID format rules defined
- [ ] Upstream specs identified

**Auto-continue**

---

### Step 3: Analyze Architectural Constraints

**Actions**:
1. If --file: read existing CAS
2. If --prompt: parse user goal
3. Identify constraints: AC, DC, TC, IC, INT
4. Assign temporary Trace IDs
5. Compare with existing CAS (if applicable)
6. Determine modifications
7. Map to SRS/SDS

**Validation**:
- [ ] At least one constraint identified
- [ ] Constraints clear
- [ ] Trace ID format correct
- [ ] Traceability to SRS/SDS established
- [ ] User goal understood

**Auto-continue**

---

### Step 4: Generate CAS Document

**Actions**:
1. Load cas_template.md
2. Organize by category: AC, DC, TC, IC, INT
3. Assign Trace IDs: CAS-<TYPE>-<ID>
4. **CRITICAL**: Read language from `specs.language` in config.yaml and generate all content in that language
5. Fill all required sections using the determined language
6. Write to specs/cas.md
7. Verify output language matches config setting

**Validation**:
- [ ] Matches template structure
- [ ] All constraints have Trace ID
- [ ] Trace IDs unique
- [ ] Path and language match config
- [ ] All MUST rules pass
- [ ] All trace to SRS/SDS

**Auto-continue**

---

### Step 5: Update Boundary Actual Scope

**Actions**:
1. Read boundary.md
2. Navigate to Actual Scope
3. Add all Trace IDs with descriptions
4. Update count and categories
5. Document deviations
6. Establish traceability matrix to SRS/SDS
7. Save boundary.md

**Validation**:
- [ ] Actual Scope updated
- [ ] All Trace IDs listed
- [ ] Deviations documented
- [ ] Traceability to SRS/SDS established
- [ ] boundary.md saved

**Auto-continue**

---

### Step 6: Generate Validation Report

**Purpose**: Generate validation report for generated CAS document using validation_template.md.

**Actions**:

1. **Read Validation Template**:
   - Load `templates/validation_template.md`
   - Extract expected validation structure

2. **Collect Validation Results from Previous Steps**:
   - Step 1-5 validation results (CAS generation, SRS/SDS traceability, boundary compliance)
   - Template compliance checks
   - Language and path validations

3. **Generate Validation Report**:
   - Fill validation_template.md sections with collected results
   - Use Section 6 (Detailed Validation) for CAS-specific details
   - Write to `{project.task.path}/{project.task.filename.report}` with `report_name="validation"`
   - Resolves to: `tasks/{task-id}/validation_report.md`

**Validation**:
- [ ] Validation template structure followed
- [ ] Previous steps' validation results collected and documented
- [ ] Validation report generated in task directory

**Auto-continue**

---

### Step 7: Stage Completion

**Output**:
```
=== Stage Completion: generate-cas-spec ===

Task ID: <task-id>
Status: SUCCESS

Outputs:
- specs/cas.md
- task/boundary.md (Actual Scope updated)

Trace IDs:
- CAS-AC: <count>
- CAS-DC: <count>
- CAS-TC: <count>
- CAS-IC: <count>
- CAS-INT: <count>

Boundary Compliance: PASSED
SRS/SDS Traceability: 100%
```

**Wait for confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

| Type | Config Path                                            | Resolved Path                 | Description             |
| ---- | ------------------------------------------------------ | ----------------------------- | ----------------------- |
| spec | `{specs.path}/cas.md`                                 | `specs/cas.md`                | CAS document            |
| task | `task/{task_id}/boundary.md`                         | `task/boundary.md`            | Actual Scope updated    |
| report | `{project.task.path}/{project.task.filename.report}` | `tasks/{task-id}/validation_report.md` | Validation report |

**Report Template**: `{project.task.filename.report}` with `report_name="validation"`

### 5.2 Trace ID Summary

- **Created**: CAS-AC-*, CAS-DC-*, CAS-TC-*, CAS-IC-*, CAS-*

---

## 6. VALIDATION

### 6.1 Success Criteria

- [ ] CAS exists, parseable, matches template
- [ ] Trace IDs correct (CAS-<TYPE>-<ID>) and unique
- [ ] Path and language match config
- [ ] All MUST rules pass
- [ ] boundary.md Actual Scope updated
- [ ] At least one constraint included
- [ ] User goal reflected in CAS
- [ ] All trace to SRS/SDS
- [ ] Validation report generated and follows validation_template.md structure
- [ ] Validation report contains SRS/SDS traceability validation

### 6.2 Quality Gates

| Gate                 | Check Method                 | Pass Condition       |
| -------------------- | ---------------------------- | -------------------- |
| Trace ID uniqueness  | Validate IDs                 | No duplicates        |
| Template compliance  | Compare with cas_template.md | All sections present |
| Boundary compliance  | Check MUST/MUST_NOT          | 100% MUST pass       |
| SRS/SDS traceability | Verify trace to SRS/SDS      | 100% traceability    |

---

## 7. ERROR HANDLING

| Error Condition             | Action              |
| --------------------------- | ------------------- |
| Config/template missing     | Abort               |
| Architectural extraction    | Show error, wait    |
| Trace ID violation          | Show invalid, wait  |
| CAS write failed            | Show error, wait    |
| Validation failed           | Show failures, wait |
| Broken SRS/SDS traceability | Show unlinked, wait |

**Rollback**:
- CAS fails: Delete partial specs/cas.md
- boundary.md fails: Keep CAS, manual update
- Validation fails: Display report, wait
- Broken traceability: Show unlinked items, wait

---

## 8. NOTES

- Handles new CAS generation and existing CAS adjustment
- Paths from config.yaml, no hardcoding
- **Language Enforcement**: Output language MUST match `specs.language` in config.yaml (any language code is supported)
- Path: specs.path
- Auto-continue after steps, confirm after completion
- Trace ID format: CAS-<TYPE>-<ID>
- Comply with boundary.md Scope, update Actual Scope
- All constraints MUST trace to SRS/SDS

**Specification Responsibility Separation:**
- **SDS** = Abstract design concepts (architecture, components, principles, interfaces)
- **CAS** = Programming architecture constraints (language-specific patterns, frameworks)
- **CIS** = Conceptual decision structures (reasoning, tradeoffs, implementation guidance)
- **CSS** = Code structure definitions (files, packages, classes, functions)

---

## 9. RELATED FILES

| File Type | Path                                             | Description     |
| --------- | ------------------------------------------------ | --------------- |
| Config    | skills/contract-coding/config.yaml               | Configuration   |
| Rules     | skills/contract-coding/rules/base.md             | Base rules      |
| Rules     | skills/contract-coding/rules/spec.md             | Spec rules      |
| Template  | skills/contract-coding/templates/cas_template.md | CAS template    |
| Input     | task/{task_id}/task.md                           | Task definition |
| Input     | task/{task_id}/boundary.md                       | Boundary rules  |
| Input     | specs/srs.md                                     | Upstream SRS    |
| Input     | specs/sds.md                                     | Upstream SDS    |
| Output    | specs/cas.md                                     | Generated CAS   |
