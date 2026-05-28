---
id: "generate-srs-spec"
version: "2.3"
est_token_cost: 12000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/spec.md"
  - "templates/srs_template.md"
  - "templates/validation_template.md"
  - "task/{task_id}/task.md"
  - "task/{task_id}/boundary.md"
---

# Generate SRS Spec Stage

## 1. PURPOSE

Analyze and adjust Software Requirements Specification (SRS) based on user goal or existing file.

---

## 2. INPUTS

### 2.1 Syntax

```bash
/stage generate-srs-spec --task-id <task-id> [--file <path>] [--prompt <text>]
```

### 2.2 Parameters

| Parameter   | Type   | Required | Default | Description                  |
| ----------- | ------ | -------- | ------- | ---------------------------- |
| `--task-id` | string | Yes      | -       | Task identifier              |
| `--file`    | string | No       | -       | Existing SRS file to analyze |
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

Resolution: `{specs.path}/srs.md` → `specs/srs.md`

---

## 3. CONTRACT

### 3.1 Rules

Comply with:
- `rules/base.md` - Base rules (BD, CN, TR, AR)
- `rules/spec.md` - Specification rules

### 3.2 Scope

**Included**:
- Extract/structure requirements from prompt or file
- Analyze existing SRS, identify gaps
- Assign Trace IDs (FR-*, NFR-*, CON-*)
- Produce SRS matching template
- Update boundary.md Actual Scope

**Excluded**: SDS, STS, code generation, test execution

> Comply with rules/spec.md and rules/base.md. Respect boundary.md Scope and update Actual Scope.

---

## 4. STEPS

### Step 1: Pre-flight Check

**Actions**:
1. Read config.yaml
2. Resolve paths: task.md, boundary.md, templates/srs_template.md
3. Verify files exist
4. Parse specs_dir and language settings

**Validation**:
- [ ] config.yaml valid
- [ ] task.md and boundary.md exist
- [ ] srs_template.md accessible
- [ ] specs_dir resolved

**Auto-continue**

---

### Step 2: Load Boundary and Template

**Actions**:
1. Read boundary.md
2. Parse MUST/MUST_NOT rules
3. Read srs_template.md
4. Identify Trace ID format rules

**Validation**:
- [ ] boundary.md contains Scope section
- [ ] Template structure complete
- [ ] Trace ID format rules defined

**Auto-continue**

---

### Step 3: Analyze Input Requirements

**Actions**:
1. If --file: read existing SRS
2. If --prompt: parse user goal
3. Identify FR, NFR, CON
4. Assign temporary Trace IDs
5. Compare with existing SRS (if applicable)
6. Determine modifications

**Validation**:
- [ ] At least one FR identified
- [ ] Requirements clear
- [ ] Trace ID format correct
- [ ] User goal understood

**Auto-continue**

---

### Step 4: Generate SRS Document

**Actions**:
1. Load srs_template.md
2. Organize requirements by category
3. Assign Trace IDs: <TYPE>-<MODULE>-<NNN>
4. **CRITICAL**: Read language from `specs.language` in config.yaml and generate all content in that language
5. Fill sections: Introduction, Overall Description, FR, NFR, Constraints using the determined language
6. Write to specs/srs.md
7. Verify output language matches config setting

**Validation**:
- [ ] Matches template structure
- [ ] All requirements have Trace ID
- [ ] Trace IDs unique
- [ ] Path and language match config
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
6. Save boundary.md

**Validation**:
- [ ] Actual Scope updated
- [ ] All Trace IDs listed
- [ ] Deviations documented
- [ ] boundary.md saved

**Auto-continue**

---

### Step 6: Generate Validation Report

**Purpose**: Generate validation report for generated SRS document using validation_template.md.

**Actions**:

1. **Read Validation Template**:
   - Load `templates/validation_template.md`
   - Extract expected validation structure

2. **Collect Validation Results from Previous Steps**:
   - Step 1-5 validation results (SRS generation, Trace IDs, boundary compliance)
   - Template compliance checks
   - Language and path validations

3. **Generate Validation Report**:
   - Fill validation_template.md sections with collected results
   - Use Section 6 (Detailed Validation) for SRS-specific details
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
=== Stage Completion: generate-srs-spec ===

Task ID: <task-id>
Status: SUCCESS

Outputs:
- specs/srs.md
- task/boundary.md (Actual Scope updated)

Trace IDs:
- FR: <count>
- NFR: <count>
- CON: <count>

Boundary Compliance: PASSED
```

**Wait for confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

| Type | Config Path                                            | Resolved Path                 | Description             |
| ---- | ------------------------------------------------------ | ----------------------------- | ----------------------- |
| spec | `{specs.path}/srs.md`                                 | `specs/srs.md`                | SRS document            |
| task | `task/{task_id}/boundary.md`                         | `task/boundary.md`            | Actual Scope updated    |
| report | `{project.task.path}/{project.task.filename.report}` | `tasks/{task-id}/validation_report.md` | Validation report |

**Report Template**: `{project.task.filename.report}` with `report_name="validation"`

### 5.2 Trace ID Summary

- **Created**: FR-*, NFR-*, CON-*

---

## 6. VALIDATION

### 6.1 Success Criteria

- [ ] SRS exists, parseable, matches template
- [ ] Trace IDs correct (TYPE-MODULE-NNN) and unique
- [ ] Path and language match config
- [ ] All MUST rules pass
- [ ] boundary.md Actual Scope updated
- [ ] At least one FR included
- [ ] User goal reflected in SRS
- [ ] Validation report generated and follows validation_template.md structure
- [ ] Validation report contains all required validation results

### 6.2 Quality Gates

| Gate                | Check Method                 | Pass Condition       |
| ------------------- | ---------------------------- | -------------------- |
| Trace ID uniqueness | Validate IDs                 | No duplicates        |
| Template compliance | Compare with srs_template.md | All sections present |
| Boundary compliance | Check MUST/MUST_NOT          | 100% MUST pass       |

---

## 7. ERROR HANDLING

| Error Condition         | Action              |
| ----------------------- | ------------------- |
| Config/template missing | Abort               |
| Requirements extraction | Show error, wait    |
| Trace ID violation      | Show invalid, wait  |
| SRS write failed        | Show error, wait    |
| Validation failed       | Show failures, wait |

**Rollback**:
- SRS fails: Delete partial specs/srs.md
- boundary.md fails: Keep SRS, manual update
- Validation fails: Display report, wait

---

## 8. NOTES

- Handles new SRS generation and existing SRS adjustment
- Paths from config.yaml, no hardcoding
- **Language Enforcement**: Output language MUST match `specs.language` in config.yaml (any language code is supported)
- Path: specs.path
- Auto-continue after steps, confirm after completion
- Trace ID format: <TYPE>-<MODULE>-<NNN>
- Comply with boundary.md Scope, update Actual Scope

---

## 9. RELATED FILES

| File Type | Path                                             | Description     |
| --------- | ------------------------------------------------ | --------------- |
| Config    | skills/contract-coding/config.yaml               | Configuration   |
| Rules     | skills/contract-coding/rules/base.md             | Base rules      |
| Rules     | skills/contract-coding/rules/spec.md             | Spec rules      |
| Template  | skills/contract-coding/templates/srs_template.md | SRS template    |
| Input     | task/{task_id}/task.md                           | Task definition |
| Input     | task/{task_id}/boundary.md                       | Boundary rules  |
| Output    | specs/srs.md                                     | Generated SRS   |

