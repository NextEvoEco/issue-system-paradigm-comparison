---
id: "generate-srs-spec"
version: "1.0"
est_token_cost: 12000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/spec.md"
  - "templates/srs_template.md"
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
project:
  paths:
    specs_dir: "specs"
  language:
    specs: "en"  # Supported: en, zh-TW, zh-CN
```

**Language Configuration**: Document language is determined by `project.language.specs` in config.yaml (e.g., en, zh-TW, zh-CN, ja, etc.).

Resolution: `{project.paths.specs_dir}/srs.md` → `specs/srs.md`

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
4. **CRITICAL**: Read language from `project.language.specs` in config.yaml and generate all content in that language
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

### Step 6: Stage Completion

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

| Type | Config Path                        | Resolved Path      | Description          |
| ---- | ---------------------------------- | ------------------ | -------------------- |
| spec | `{project.paths.specs_dir}/srs.md` | `specs/srs.md`     | SRS document         |
| task | `task/{task_id}/boundary.md`       | `task/boundary.md` | Actual Scope updated |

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
- **Language Enforcement**: Output language MUST match `project.language.specs` in config.yaml (any language code is supported)
- Path: project.paths.specs_dir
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

