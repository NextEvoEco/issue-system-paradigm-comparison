---
id: "generate-cis-spec"
version: "1.0"
est_token_cost: 10000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/spec.md"
  - "templates/cis_template.md"
  - "task/{task_id}/task.md"
  - "task/{task_id}/boundary.md"
---

# Generate CIS Spec Stage

## 1. PURPOSE

Analyze and adjust Conceptual Implementation Specification (CIS) based on user goal or existing file.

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
- build-context stage complete
- Upstream specs available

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

Resolution: `{project.paths.specs_dir}/cis.md` → `specs/cis.md`

---

## 3. CONTRACT

### 3.1 Rules

Comply with:
- `rules/base.md` - Base rules (BD, CN, TR, AR)
- `rules/spec.md` - Specification rules

### 3.2 Scope

**Included**:
- Extract/structure conceptual decisions from prompt or file
- Analyze existing CIS, identify gaps
- Assign decision IDs
- Produce CIS matching template
- Update boundary.md Actual Scope
- Define declarative decisions (not execution flow)

**Excluded**: Code generation, algorithms, implementation details, execution flow

> Comply with rules/spec.md and rules/base.md. Respect boundary.md Scope and update Actual Scope. CIS describes WHAT decisions, not HOW executed.

---

## 4. STEPS

### Step 1: Pre-flight Check

**Actions**:
1. Read config.yaml
2. Resolve paths: task.md, boundary.md, templates/cis_template.md
3. Verify files exist
4. Parse specs_dir and language settings
5. Verify upstream specs exist

**Validation**:
- [ ] config.yaml valid
- [ ] task.md and boundary.md exist
- [ ] cis_template.md accessible
- [ ] specs_dir resolved
- [ ] Upstream specs available

**Auto-continue**

---

### Step 2: Load Boundary and Template

**Actions**:
1. Read boundary.md
2. Parse MUST/MUST_NOT rules
3. Read cis_template.md
4. Identify decision ID format rules
5. Load upstream specs (optional)

**Validation**:
- [ ] boundary.md contains Scope section
- [ ] Template structure complete
- [ ] Decision ID format rules defined

**Auto-continue**

---

### Step 3: Analyze Input Requirements

**Actions**:
1. If --file: read existing CIS
2. If --prompt: parse user goal
3. Identify conceptual decisions needed
4. Extract components: title, description, rationale, tradeoffs, alternatives, impact
5. Assign temporary IDs
6. Compare with existing CIS (if applicable)
7. Determine modifications
8. Ensure declarative, not procedural

**Validation**:
- [ ] At least one decision identified
- [ ] Decisions clear and declarative
- [ ] Decision ID format correct
- [ ] User goal understood
- [ ] No execution flow or algorithms

**Auto-continue**

---

### Step 4: Generate CIS Document

**Actions**:
1. Load cis_template.md
2. Organize decisions by category
3. Assign IDs: DC-<MODULE>-<NNN>
4. **CRITICAL**: Read language from `project.language.specs` in config.yaml and generate all content in that language
5. Fill sections: Introduction, Conceptual Model Overview, Decision Structure using the determined language
6. For each decision: title, description, rationale, tradeoffs, alternatives, impact
7. Write to specs/cis.md
8. Verify output language matches config setting

**Validation**:
- [ ] Matches template structure
- [ ] All decisions have IDs
- [ ] IDs unique
- [ ] Path and language match config
- [ ] All MUST rules pass
- [ ] All declarative, not procedural
- [ ] No execution flow or algorithms

**Auto-continue**

---

### Step 5: Update Boundary Actual Scope

**Actions**:
1. Read boundary.md
2. Navigate to Actual Scope
3. Add all decision IDs with descriptions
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

### Step 6: Stage Completion

**Output**:
```
=== Stage Completion: generate-cis-spec ===

Task ID: <task-id>
Status: SUCCESS

Outputs:
- specs/cis.md
- task/boundary.md (Actual Scope updated)

Decisions: <count>
Boundary Compliance: PASSED
Declarative Nature: PASSED
```

**Wait for confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

| Type | Config Path                        | Resolved Path      | Description          |
| ---- | ---------------------------------- | ------------------ | -------------------- |
| spec | `{project.paths.specs_dir}/cis.md` | `specs/cis.md`     | CIS document         |
| task | `task/{task_id}/boundary.md`       | `task/boundary.md` | Actual Scope updated |

### 5.2 Trace ID Summary

- **Created**: DC-* (decision IDs)

---

## 6. VALIDATION

### 6.1 Success Criteria

- [ ] CIS exists, parseable, matches template
- [ ] Decision IDs correct (DC-MODULE-NNN) and unique
- [ ] Path and language match config
- [ ] All MUST rules pass
- [ ] boundary.md Actual Scope updated
- [ ] At least one decision included
- [ ] User goal reflected in CIS
- [ ] All declarative (not procedural)
- [ ] No execution flow or algorithms

### 6.2 Quality Gates

| Gate                   | Check Method                   | Pass Condition       |
| ---------------------- | ------------------------------ | -------------------- |
| Decision ID uniqueness | Validate IDs                   | No duplicates        |
| Template compliance    | Compare with cis_template.md   | All sections present |
| Boundary compliance    | Check MUST/MUST_NOT            | 100% MUST pass       |
| Declarative nature     | Review for procedural keywords | No flow/algorithms   |

---

## 7. ERROR HANDLING

| Error Condition             | Action                |
| --------------------------- | --------------------- |
| Config/template missing     | Abort                 |
| Decisions extraction        | Show error, wait      |
| Decision ID violation       | Show invalid, wait    |
| CIS write failed            | Show error, wait      |
| Validation failed           | Show failures, wait   |
| Procedural content detected | Show violations, wait |

**Rollback**:
- CIS fails: Delete partial specs/cis.md
- boundary.md fails: Keep CIS, manual update
- Validation fails: Display report, wait
- Procedural content: Highlight sections, request rewrite

---

## 8. NOTES

- Handles new CIS generation and existing CIS adjustment
- Paths from config.yaml, no hardcoding
- **Language Enforcement**: Output language MUST match `project.language.specs` in config.yaml (any language code is supported)
- Path: project.paths.specs_dir
- Auto-continue after steps, confirm after completion
- Decision ID format: DC-<MODULE>-<NNN>
- Comply with boundary.md Scope, update Actual Scope
- CIS defines conceptual decisions (WHAT), not implementation (HOW)
- Each decision: title, description, rationale, tradeoffs, alternatives, impact
- Do not define execution flow, algorithms, or implementation details

---

## 9. RELATED FILES

| File Type | Path                                             | Description     |
| --------- | ------------------------------------------------ | --------------- |
| Config    | skills/contract-coding/config.yaml               | Configuration   |
| Rules     | skills/contract-coding/rules/base.md             | Base rules      |
| Rules     | skills/contract-coding/rules/spec.md             | Spec rules      |
| Template  | skills/contract-coding/templates/cis_template.md | CIS template    |
| Input     | task/{task_id}/task.md                           | Task definition |
| Input     | task/{task_id}/boundary.md                       | Boundary rules  |
| Output    | specs/cis.md                                     | Generated CIS   |
