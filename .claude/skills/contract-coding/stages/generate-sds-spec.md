---
id: "generate-sds-spec"
version: "2.3"
est_token_cost: 15000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/spec.md"
  - "templates/sds_template.md"
  - "templates/validation_template.md"
  - "task/{task_id}/task.md"
  - "task/{task_id}/boundary.md"
  - "specs/srs.md"
---

# Generate SDS Spec Stage

## 1. PURPOSE

Analyze and adjust Software Design Specification (SDS) based on user goal or existing file.

**SDS Focus**: SDS serves as the **pure abstract design specification** focusing on:
- System architecture concepts
- Component responsibility descriptions
- Design principles and patterns
- Traceability relationships
- Abstract interface definitions

**Implementation Details Allocation**: Concrete programming language implementation details are appropriately delegated to:
- **CAS.md** - Programming architecture constraints and concrete implementations
- **CIS.md** - Conceptual decision structures with programming language context
- **CSS.md** - Code structure definitions with programming-specific syntax

---

## 2. INPUTS

### 2.1 Syntax

```bash
/stage generate-sds-spec --task-id <task-id> [--file <path>] [--prompt <text>]
```

### 2.2 Parameters

| Parameter   | Type   | Required | Default | Description                  |
| ----------- | ------ | -------- | ------- | ---------------------------- |
| `--task-id` | string | Yes      | -       | Task identifier              |
| `--file`    | string | No       | -       | Existing SDS file to analyze |
| `--prompt`  | string | No       | -       | User prompt/goal description |

### 2.3 Preconditions

- config.yaml exists and parseable
- task.md and boundary.md exist
- specs/srs.md exists
- build-context stage complete

### 2.4 Configuration

Config: `skills/contract-coding/config.yaml`

```yaml
specs:
  path: "specs"
  language: "en"  # Supported: en, zh-TW, zh-CN, ja, ko, es, fr, de, pt, ru, ar, hi, it, nl, pl, tr, vi, th, id
```

**Language Configuration**: Document language is determined by `specs.language` in config.yaml (any language code is supported).

Resolution: `{specs.path}/sds.md` → `specs/sds.md`

---

## 3. CONTRACT

### 3.1 Rules

Comply with:
- `rules/base.md` - Base rules (BD, CN, TR, AR)
- `rules/spec.md` - Specification rules

### 3.2 Scope

**Included**:
- Extract/structure **abstract design decisions** from prompt or file
- Focus on **architecture concepts** and **component responsibilities**
- Define **design principles and patterns** at the abstract level
- Establish **traceability relationships** to SRS and between design components
- Specify **abstract interface definitions** (not language-specific)
- Analyze existing SDS, identify gaps
- Assign Trace IDs (SDS-DES-*, SDS-INT-*, SDS-XCUT-*, SDS-ERR-*, SDS-OPS-*)
- Produce SDS matching template
- Maintain traceability to SRS
- Update boundary.md Actual Scope

**Excluded**: Programming language syntax, implementation algorithms, concrete code structure, deployment configuration (these belong to CAS/CIS/CSS)

**Excluded**: SRS, STS, code generation, test execution

> Comply with rules/spec.md and rules/base.md. Respect boundary.md Scope and update Actual Scope.

---

## 4. STEPS

### Step 1: Pre-flight Check

**Actions**:
1. Read config.yaml
2. Resolve paths: task.md, boundary.md, templates/sds_template.md, specs/srs.md
3. Verify files exist
4. Parse specs_dir and language settings

**Validation**:
- [ ] config.yaml valid
- [ ] task.md and boundary.md exist
- [ ] srs.md exists
- [ ] sds_template.md accessible
- [ ] specs_dir resolved

**Auto-continue**

---

### Step 2: Load Boundary, Template and SRS

**Actions**:
1. Read boundary.md
2. Parse MUST/MUST_NOT rules
3. Read sds_template.md
4. Identify Trace ID format rules
5. Read specs/srs.md

**Validation**:
- [ ] boundary.md contains Scope section
- [ ] Template structure complete
- [ ] Trace ID format rules defined
- [ ] SRS requirements identified

**Auto-continue**

---

### Step 3: Analyze Design Requirements

**Actions**:
1. If --file: read existing SDS
2. If --prompt: parse user goal
3. Map SRS requirements to design components
4. Identify design decisions: components, interactions, interfaces, cross-cutting concerns
5. Assign temporary Trace IDs
6. Compare with existing SDS (if applicable)
7. Determine modifications

**Validation**:
- [ ] At least one design component identified
- [ ] Design decisions clear
- [ ] Trace ID format correct
- [ ] Traceability to SRS maintained
- [ ] User goal understood

**Auto-continue**

---

### Step 4: Generate SDS Document

**Actions**:
1. Load sds_template.md
2. Organize design by category: OVW, DES, FLW, INT, XCUT, ERR, OPS
3. Assign Trace IDs: SDS-<TYPE>-<ID>
4. **CRITICAL**: Read language from `specs.language` in config.yaml and generate all content in that language
5. Fill all required sections using the determined language
6. Write to specs/sds.md
7. Verify output language matches config setting

**Validation**:
- [ ] Matches template structure
- [ ] All design items have Trace ID
- [ ] Trace IDs unique
- [ ] Path and language match config
- [ ] All items trace to SRS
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
6. Establish traceability matrix to SRS
7. Save boundary.md

**Validation**:
- [ ] Actual Scope updated
- [ ] All Trace IDs listed
- [ ] Deviations documented
- [ ] Traceability to SRS established
- [ ] boundary.md saved

**Auto-continue**

---

### Step 6: Generate Validation Report

**Purpose**: Generate validation report for generated SDS document using validation_template.md.

**Actions**:

1. **Read Validation Template**:
   - Load `templates/validation_template.md`
   - Extract expected validation structure

2. **Collect Validation Results from Previous Steps**:
   - Step 1-5 validation results (SDS generation, SRS traceability, boundary compliance)
   - Template compliance checks
   - Language and path validations

3. **Generate Validation Report**:
   - Fill validation_template.md sections with collected results
   - Use Section 6 (Detailed Validation) for SDS-specific details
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
=== Stage Completion: generate-sds-spec ===

Task ID: <task-id>
Status: SUCCESS

Outputs:
- specs/sds.md
- task/boundary.md (Actual Scope updated)

Trace IDs:
- SDS-OVW: <count>
- SDS-DES: <count>
- SDS-FLW: <count>
- SDS-INT: <count>
- SDS-XCUT: <count>
- SDS-ERR: <count>
- SDS-OPS: <count>

Boundary Compliance: PASSED
SRS Traceability: 100%
```

**Wait for confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

| Type | Config Path                                            | Resolved Path                 | Description             |
| ---- | ------------------------------------------------------ | ----------------------------- | ----------------------- |
| spec | `{specs.path}/sds.md`                                 | `specs/sds.md`                | SDS document            |
| task | `task/{task_id}/boundary.md`                         | `task/boundary.md`            | Actual Scope updated    |
| report | `{project.task.path}/{project.task.filename.report}` | `tasks/{task-id}/validation_report.md` | Validation report |

**Report Template**: `{project.task.filename.report}` with `report_name="validation"`

### 5.2 Trace ID Summary

- **Created**: SDS-OVW-*, SDS-DES-*, SDS-FLW-*, SDS-INT-*, SDS-XCUT-*, SDS-ERR-*, SDS-OPS-*

---

## 6. VALIDATION

### 6.1 Success Criteria

- [ ] SDS exists, parseable, matches template
- [ ] Trace IDs correct (SDS-<TYPE>-<ID>) and unique
- [ ] Path and language match config
- [ ] All MUST rules pass
- [ ] boundary.md Actual Scope updated
- [ ] At least one design component included
- [ ] User goal reflected in SDS
- [ ] All items trace to SRS
- [ ] Validation report generated and follows validation_template.md structure
- [ ] Validation report contains SRS traceability validation

### 6.2 Quality Gates

| Gate                | Check Method                  | Pass Condition       |
| ------------------- | ----------------------------- | -------------------- |
| Trace ID uniqueness | Validate IDs                  | No duplicates        |
| Template compliance | Compare with sds_template.md  | All sections present |
| Boundary compliance | Check MUST/MUST_NOT           | 100% MUST pass       |
| SRS traceability    | Verify all items trace to SRS | 100% traceability    |

---

## 7. ERROR HANDLING

| Error Condition         | Action              |
| ----------------------- | ------------------- |
| Config/template missing | Abort               |
| SRS not found           | Abort               |
| Design extraction       | Show error, wait    |
| Trace ID violation      | Show invalid, wait  |
| SDS write failed        | Show error, wait    |
| Validation failed       | Show failures, wait |
| Broken SRS traceability | Show unlinked, wait |

**Rollback**:
- SDS fails: Delete partial specs/sds.md
- boundary.md fails: Keep SDS, manual update
- Validation fails: Display report, wait
- Broken traceability: Show unlinked items, wait

---

## 8. NOTES

- Handles new SDS generation and existing SDS adjustment
- Paths from config.yaml, no hardcoding
- **Language Enforcement**: Output language MUST match `specs.language` in config.yaml (any language code is supported)
- Path: specs.path
- Auto-continue after steps, confirm after completion
- Trace ID format: SDS-<TYPE>-<ID>
- Comply with boundary.md Scope, update Actual Scope
- All design items MUST trace to SRS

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
| Template  | skills/contract-coding/templates/sds_template.md | SDS template    |
| Input     | task/{task_id}/task.md                           | Task definition |
| Input     | task/{task_id}/boundary.md                       | Boundary rules  |
| Input     | specs/srs.md                                     | Upstream SRS    |
| Output    | specs/sds.md                                     | Generated SDS   |
