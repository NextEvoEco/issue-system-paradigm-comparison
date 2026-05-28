---
id: "generate-css-spec"
version: "2.3"
est_token_cost: 10000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/spec.md"
  - "templates/css_template.md"
  - "templates/validation_template.md"
  - "task/{task_id}/task.md"
  - "task/{task_id}/boundary.md"
  - "specs/cas.md"
  - "specs/cis.md"
---

# Generate CSS Spec Stage

## 1. PURPOSE

Analyze and adjust Coding Structure Specification (CSS) based on user goal or existing file.

**CSS Focus**: CSS serves as the **code structure definition** focusing on:
- **File Organization Structure** - Physical code organization and file hierarchies
- **Package and Module Structure** - Language-specific package organization
- **Class and Function Signatures** - Structural element definitions and interfaces
- **Structural Responsibilities** - WHAT structural elements exist, not HOW they work
- **Implementation Blueprint** - Concrete code structure that implements CAS/CIS decisions

**Relationship to Other Specs**: CSS provides the **detailed structural blueprint** that implements
the **programming architecture (CAS)** according to **implementation guidance (CIS)** which bridges
**abstract design (SDS)** and **architectural constraints (CAS)**.

---

## 2. INPUTS

### 2.1 Syntax

```bash
/stage generate-css-spec --task-id <task-id> [--file <path>] [--prompt <text>]
```

### 2.2 Parameters

| Parameter   | Type   | Required | Default | Description                  |
| ----------- | ------ | -------- | ------- | ---------------------------- |
| `--task-id` | string | Yes      | -       | Task identifier              |
| `--file`    | string | No       | -       | Existing CSS file to analyze |
| `--prompt`  | string | No       | -       | User prompt/goal description |

### 2.3 Preconditions

- config.yaml exists and parseable
- task.md and boundary.md exist
- specs/cas.md exists (provides programming architecture)
- specs/cis.md exists (provides implementation guidance)
- build-context stage complete

### 2.4 Configuration

Config: `skills/contract-coding/config.yaml`

```yaml
specs:
  path: "specs"
  language: "en"  # Supported: en, zh-TW, zh-CN, ja, ko, es, fr, de, pt, ru, ar, hi, it, nl, pl, tr, vi, th, id
```

**Language Configuration**: Document language is determined by `specs.language` in config.yaml (any language code is supported).

Resolution: `{specs.path}/css.md` → `specs/css.md`

---

## 3. CONTRACT

### 3.1 Rules

Comply with:
- `rules/base.md` - Base rules (BD, CN, TR, AR)
- `rules/spec.md` - Specification rules

### 3.2 Scope

**Included**:
- Extract/structure coding-level structural elements from prompt or file
- Analyze existing CSS, identify gaps
- Assign structural element IDs
- Produce CSS matching template
- Update boundary.md Actual Scope
- Define structural responsibilities (not behaviors or logic)

**Excluded**: Behavior specification, logic definition, algorithm implementation, execution flow

> Comply with rules/spec.md and rules/base.md. Respect boundary.md Scope and update Actual Scope. CSS defines structural responsibilities (WHAT structures exist), not behaviors (HOW they work).

---

## 4. STEPS

### Step 1: Pre-flight Check

**Actions**:
1. Read config.yaml
2. Resolve paths: task.md, boundary.md, templates/css_template.md
3. Verify files exist
4. Parse specs_dir and language settings
5. Verify upstream specs exist

**Validation**:
- [ ] config.yaml valid
- [ ] task.md and boundary.md exist
- [ ] css_template.md accessible
- [ ] specs_dir resolved
- [ ] Upstream specs available

**Auto-continue**

---

### Step 2: Load Boundary and Template

**Actions**:
1. Read boundary.md
2. Parse MUST/MUST_NOT rules
3. Read css_template.md
4. Identify structural element ID format rules
5. Load upstream specs (optional)

**Validation**:
- [ ] boundary.md contains Scope section
- [ ] Template structure complete
- [ ] ID format rules defined

**Auto-continue**

---

### Step 3: Analyze Input Requirements

**Actions**:
1. If --file: read existing CSS
2. If --prompt: parse user goal
3. Identify elements: packages, classes, functions, files
4. Extract components: title, description, responsibilities, signature
5. Assign temporary IDs
6. Compare with existing CSS (if applicable)
7. Determine modifications
8. Ensure responsibilities only, not behaviors

**Validation**:
- [ ] At least one element identified
- [ ] Descriptions clear and responsibility-focused
- [ ] ID format correct
- [ ] User goal understood
- [ ] No behaviors or logic

**Auto-continue**

---

### Step 4: Generate CSS Document

**Actions**:
1. Load css_template.md
2. Organize by category: PK, CL, FN, FL
3. Assign IDs: PK/CL/FN/FL-<MODULE>-<NNN>
4. **CRITICAL**: Read language from `specs.language` in config.yaml and generate all content in that language
5. Fill sections: Introduction, Structure Overview, Structural Elements using the determined language
6. For each element: title, description, responsibilities, signature/path
7. Write to specs/css.md
8. Verify output language matches config setting

**Validation**:
- [ ] Matches template structure
- [ ] All elements have IDs
- [ ] IDs unique
- [ ] Path and language match config
- [ ] All MUST rules pass
- [ ] All responsibilities, not behaviors
- [ ] No logic or algorithms

**Auto-continue**

---

### Step 5: Update Boundary Actual Scope

**Actions**:
1. Read boundary.md
2. Navigate to Actual Scope
3. Add all element IDs with descriptions
4. Update count and categories
5. Document deviations
6. Save boundary.md

**Validation**:
- [ ] Actual Scope updated
- [ ] All IDs listed
- [ ] Deviations documented
- [ ] boundary.md saved

**Auto-continue**

---

### Step 6: Generate Validation Report

**Purpose**: Generate validation report for generated CSS document using validation_template.md.

**Actions**:

1. **Read Validation Template**:
   - Load `templates/validation_template.md`
   - Extract expected validation structure

2. **Collect Validation Results from Previous Steps**:
   - Step 1-5 validation results (CSS generation, structural element validation, boundary compliance)
   - Template compliance checks
   - Language and path validations

3. **Generate Validation Report**:
   - Fill validation_template.md sections with collected results
   - Use Section 6 (Detailed Validation) for CSS-specific details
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
=== Stage Completion: generate-css-spec ===

Task ID: <task-id>
Status: SUCCESS

Outputs:
- specs/css.md
- task/boundary.md (Actual Scope updated)

Elements:
- PK: <count>
- CL: <count>
- FN: <count>
- FL: <count>

Boundary Compliance: PASSED
Responsibility-Only: PASSED
```

**Wait for confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

| Type | Config Path                                            | Resolved Path                 | Description             |
| ---- | ------------------------------------------------------ | ----------------------------- | ----------------------- |
| spec | `{specs.path}/css.md`                                 | `specs/css.md`                | CSS document            |
| task | `task/{task_id}/boundary.md`                         | `task/boundary.md`            | Actual Scope updated    |
| report | `{project.task.path}/{project.task.filename.report}` | `tasks/{task-id}/validation_report.md` | Validation report |

**Report Template**: `{project.task.filename.report}` with `report_name="validation"`

### 5.2 Trace ID Summary

- **Created**: PK-*, CL-*, FN-*, FL-*

---

## 6. VALIDATION

### 6.1 Success Criteria

- [ ] CSS exists, parseable, matches template
- [ ] IDs correct (PK/CL/FN/FL-MODULE-NNN) and unique
- [ ] Path and language match config
- [ ] All MUST rules pass
- [ ] boundary.md Actual Scope updated
- [ ] At least one element included
- [ ] User goal reflected in CSS
- [ ] All responsibilities, not behaviors
- [ ] No logic or algorithms
- [ ] Validation report generated and follows validation_template.md structure

### 6.2 Quality Gates

| Gate                       | Check Method                   | Pass Condition       |
| -------------------------- | ------------------------------ | -------------------- |
| Structural ID uniqueness   | Validate IDs                   | No duplicates        |
| Template compliance        | Compare with css_template.md   | All sections present |
| Boundary compliance        | Check MUST/MUST_NOT            | 100% MUST pass       |
| Responsibility-only nature | Review for behavioral keywords | No behaviors/logic   |

---

## 7. ERROR HANDLING

| Error Condition             | Action                |
| --------------------------- | --------------------- |
| Config/template missing     | Abort                 |
| Elements extraction         | Show error, wait      |
| ID format violation         | Show invalid, wait    |
| CSS write failed            | Show error, wait      |
| Validation failed           | Show failures, wait   |
| Behavioral content detected | Show violations, wait |

**Rollback**:
- CSS fails: Delete partial specs/css.md
- boundary.md fails: Keep CSS, manual update
- Validation fails: Display report, wait
- Behavioral content: Highlight sections, request rewrite

---

## 8. NOTES

- Handles new CSS generation and existing CSS adjustment
- Paths from config.yaml, no hardcoding
- **Language Enforcement**: Output language MUST match `specs.language` in config.yaml (any language code is supported)
- Path: specs.path
- Auto-continue after steps, confirm after completion
- ID formats: PK-<MODULE>-<NNN>, CL-<MODULE>-<NNN>, FN-<MODULE>-<NNN>, FL-<MODULE>-<NNN>
- Comply with boundary.md Scope, update Actual Scope
- CSS defines structural responsibilities (WHAT), not behaviors (HOW)
- Each element: title, description, responsibilities
- Do not define behaviors, logic, algorithms, or implementation details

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
| Template  | skills/contract-coding/templates/css_template.md | CSS template    |
| Input     | task/{task_id}/task.md                           | Task definition |
| Input     | task/{task_id}/boundary.md                       | Boundary rules  |
| Output    | specs/css.md                                     | Generated CSS   |
