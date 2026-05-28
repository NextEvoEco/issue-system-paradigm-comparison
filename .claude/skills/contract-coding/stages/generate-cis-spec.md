---
id: "generate-cis-spec"
version: "2.3"
est_token_cost: 10000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/spec.md"
  - "templates/cis_template.md"
  - "templates/validation_template.md"
  - "task/{task_id}/task.md"
  - "task/{task_id}/boundary.md"
  - "specs/sds.md"
  - "specs/cas.md"
---

# Generate CIS Spec Stage

## 1. PURPOSE

Analyze and adjust Conceptual Implementation Specification (CIS) based on user goal or existing file.

**CIS Focus**: CIS serves as the **conceptual implementation guidance** focusing on:
- **Implementation Approach** - How to conceptually implement abstract design within architectural constraints
- **Design-to-Architecture Mapping** - Mapping SDS components to CAS architectural elements
- **Integration Patterns** - How different architectural components should conceptually interact
- **Implementation Sequencing** - Conceptual order and dependencies for implementation
- **Technical Considerations** - Key technical factors to consider during implementation

**Relationship to Other Specs**: CIS is **based on SDS and CAS**, providing guidance on how to
implement abstract design (SDS) within architectural constraints (CAS), which then informs detailed code structure (CSS).

---

## 2. INPUTS

### 2.1 Syntax

```bash
/stage generate-cis-spec --task-id <task-id> [--file <path>] [--prompt <text>]
```

### 2.2 Parameters

| Parameter   | Type   | Required | Default | Description                  |
| ----------- | ------ | -------- | ------- | ---------------------------- |
| `--task-id` | string | Yes      | -       | Task identifier              |
| `--file`    | string | No       | -       | Existing CIS file to analyze |
| `--prompt`  | string | No       | -       | User prompt/goal description |

### 2.3 Preconditions

- config.yaml exists and parseable
- task.md and boundary.md exist
- specs/sds.md exists (SDS provides abstract design)
- specs/cas.md exists (CAS provides programming architecture)
- build-context stage complete

### 2.4 Configuration

Config: `skills/contract-coding/config.yaml`

```yaml
specs:
  path: "specs"
  language: "en"  # Supported: en, zh-TW, zh-CN, ja, ko, es, fr, de, pt, ru, ar, hi, it, nl, pl, tr, vi, th, id
```

**Language Configuration**: Document language is determined by `specs.language` in config.yaml (any language code is supported).

Resolution: `{specs.path}/cis.md` → `specs/cis.md`

---

## 3. CONTRACT

### 3.1 Rules

Comply with:
- `rules/base.md` - Base rules (BD, CN, TR, AR)
- `rules/spec.md` - Specification rules

### 3.2 Scope

**Included**:
- Extract/structure conceptual implementation guidance from SDS and CAS
- Analyze existing CIS, identify gaps
- Assign implementation guidance IDs
- Produce CIS matching template
- Update boundary.md Actual Scope
- Define implementation approaches (not detailed algorithms)

**Excluded**: Code generation, detailed algorithms, implementation syntax, execution flow

> Comply with rules/spec.md and rules/base.md. Respect boundary.md Scope and update Actual Scope. CIS describes HOW to approach implementation based on SDS design and CAS architecture, not specific algorithms or code.

---

## 4. STEPS

### Step 1: Pre-flight Check

**Actions**:
1. Read config.yaml
2. Resolve paths: task.md, boundary.md, templates/cis_template.md, specs/sds.md, specs/cas.md
3. Verify files exist
4. Parse specs_dir and language settings
5. Verify SDS and CAS exist

**Validation**:
- [ ] config.yaml valid
- [ ] task.md and boundary.md exist
- [ ] cis_template.md accessible
- [ ] specs_dir resolved
- [ ] sds.md and cas.md exist

**Auto-continue**

---

### Step 2: Load Boundary, Template and Base Specs

**Actions**:
1. Read boundary.md
2. Parse MUST/MUST_NOT rules
3. Read cis_template.md
4. Identify guidance ID format rules
5. Read specs/sds.md (abstract design foundation)
6. Read specs/cas.md (programming architecture foundation)

**Validation**:
- [ ] boundary.md contains Scope section
- [ ] Template structure complete
- [ ] Guidance ID format rules defined
- [ ] SDS design components identified
- [ ] CAS architectural constraints identified

**Auto-continue**

---

### Step 3: Analyze Implementation Guidance Requirements

**Actions**:
1. If --file: read existing CIS
2. If --prompt: parse user goal
3. Map SDS design components to CAS architectural constraints
4. Identify implementation guidance needed: approaches, mappings, patterns
5. Extract components: title, description, implementation approach, design-to-architecture mapping
6. Assign temporary guidance IDs
7. Compare with existing CIS (if applicable)
8. Determine modifications
9. Ensure guidance bridges SDS and CAS (not abstract, not detailed)

**Validation**:
- [ ] At least one implementation guidance identified
- [ ] Guidance clearly links SDS design to CAS architecture
- [ ] Guidance ID format correct
- [ ] User goal understood
- [ ] No detailed execution flow or algorithms

**Auto-continue**

---

### Step 4: Generate CIS Document

**Actions**:
1. Load cis_template.md
2. Organize implementation guidance by module/category
3. Assign IDs: IG-<MODULE>-<NNN>
4. **CRITICAL**: Read language from `specs.language` in config.yaml and generate all content in that language
5. Fill sections: Introduction, Implementation Guidance Overview, Guidance Structure using the determined language
6. For each guidance: title, description, implementation approach, design-to-architecture mapping
7. Write to specs/cis.md
8. Verify output language matches config setting

**Validation**:
- [ ] Matches template structure
- [ ] All guidance items have IDs
- [ ] IDs unique
- [ ] Path and language match config
- [ ] All MUST rules pass
- [ ] All guidance bridges SDS and CAS
- [ ] No detailed execution flow or algorithms

**Auto-continue**

---

### Step 5: Update Boundary Actual Scope

**Actions**:
1. Read boundary.md
2. Navigate to Actual Scope
3. Add all guidance IDs with descriptions
4. Update count and categories
5. Document deviations
6. Save boundary.md

**Validation**:
- [ ] Actual Scope updated
- [ ] All guidance IDs listed
- [ ] Deviations documented
- [ ] boundary.md saved

**Auto-continue**

---

### Step 6: Generate Validation Report

**Purpose**: Generate validation report for generated CIS document using validation_template.md.

**Actions**:

1. **Read Validation Template**:
   - Load `templates/validation_template.md`
   - Extract expected validation structure

2. **Collect Validation Results from Previous Steps**:
   - Step 1-5 validation results (CIS generation, SDS+CAS integration, boundary compliance)
   - Template compliance checks
   - Language and path validations

3. **Generate Validation Report**:
   - Fill validation_template.md sections with collected results
   - Use Section 6 (Detailed Validation) for CIS-specific details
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
=== Stage Completion: generate-cis-spec ===

Task ID: <task-id>
Status: SUCCESS

Outputs:
- specs/cis.md
- task/boundary.md (Actual Scope updated)

Implementation Guidance: <count>
Boundary Compliance: PASSED
SDS+CAS Integration: PASSED
```

**Wait for confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

| Type | Config Path                                            | Resolved Path                 | Description             |
| ---- | ------------------------------------------------------ | ----------------------------- | ----------------------- |
| spec | `{specs.path}/cis.md`                                 | `specs/cis.md`                | CIS document            |
| task | `task/{task_id}/boundary.md`                         | `task/boundary.md`            | Actual Scope updated    |
| report | `{project.task.path}/{project.task.filename.report}` | `tasks/{task-id}/validation_report.md` | Validation report |

**Report Template**: `{project.task.filename.report}` with `report_name="validation"`

### 5.2 Trace ID Summary

- **Created**: IG-* (implementation guidance IDs)

---

## 6. VALIDATION

### 6.1 Success Criteria

- [ ] CIS exists, parseable, matches template
- [ ] Guidance IDs correct (IG-MODULE-NNN) and unique
- [ ] Path and language match config
- [ ] All MUST rules pass
- [ ] boundary.md Actual Scope updated
- [ ] At least one implementation guidance included
- [ ] User goal reflected in CIS
- [ ] All guidance bridges SDS and CAS
- [ ] No detailed execution flow or algorithms
- [ ] Validation report generated and follows validation_template.md structure

### 6.2 Quality Gates

| Gate                      | Check Method                   | Pass Condition               |
| ------------------------- | ------------------------------ | ---------------------------- |
| Guidance ID uniqueness    | Validate IDs                   | No duplicates                |
| Template compliance       | Compare with cis_template.md   | All sections present         |
| Boundary compliance       | Check MUST/MUST_NOT            | 100% MUST pass               |
| SDS+CAS integration       | Verify links to both specs     | All guidance references both |
| Conceptual implementation | Review for detailed algorithms | No detailed code/flow        |

---

## 7. ERROR HANDLING

| Error Condition             | Action              |
| --------------------------- | ------------------- |
| Config/template missing     | Abort               |
| SDS or CAS not found        | Abort               |
| Guidance extraction         | Show error, wait    |
| Guidance ID violation       | Show invalid, wait  |
| CIS write failed            | Show error, wait    |
| Validation failed           | Show failures, wait |
| Missing SDS+CAS integration | Show unlinked, wait |

**Rollback**:
- CIS fails: Delete partial specs/cis.md
- boundary.md fails: Keep CIS, manual update
- Validation fails: Display report, wait
- Missing SDS+CAS links: Show unlinked guidance, wait

---

## 8. NOTES

- Handles new CIS generation and existing CIS adjustment
- Paths from config.yaml, no hardcoding
- **Language Enforcement**: Output language MUST match `specs.language` in config.yaml (any language code is supported)
- Path: specs.path
- Auto-continue after steps, confirm after completion
- Guidance ID format: IG-<MODULE>-<NNN>
- Comply with boundary.md Scope, update Actual Scope
- CIS defines implementation guidance (HOW TO APPROACH), based on SDS (WHAT) and CAS (ARCHITECTURE)
- CIS requires both SDS and CAS as inputs
- Each guidance: title, description, implementation approach, design-to-architecture mapping
- Do not define execution flow, algorithms, or implementation details

**Specification Responsibility Separation:**
- **SDS** = Abstract design concepts (architecture, components, principles, interfaces)
- **CAS** = Programming architecture constraints (language-specific patterns, frameworks)
- **CIS** = Implementation guidance (HOW to implement SDS within CAS framework)
- **CSS** = Code structure definitions (files, packages, classes, functions)

---

## 9. RELATED FILES

| File Type | Path                                             | Description          |
| --------- | ------------------------------------------------ | -------------------- |
| Config    | skills/contract-coding/config.yaml               | Configuration        |
| Rules     | skills/contract-coding/rules/base.md             | Base rules           |
| Rules     | skills/contract-coding/rules/spec.md             | Spec rules           |
| Template  | skills/contract-coding/templates/cis_template.md | CIS template         |
| Input     | task/{task_id}/task.md                           | Task definition      |
| Input     | task/{task_id}/boundary.md                       | Boundary rules       |
| Input     | specs/sds.md                                     | Abstract design base |
| Input     | specs/cas.md                                     | Architecture base    |
| Output    | specs/cis.md                                     | Generated CIS        |
