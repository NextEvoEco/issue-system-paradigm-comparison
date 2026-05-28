---
id: "refactor-code"
version: "2.3"
est_token_cost: 18000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/spec.md"
  - "rules/refactor.md"
  - "templates/validation_template.md"
  - "task/{task_id}/task.md"
  - "task/{task_id}/boundary.md"
  - "stages/build-context.md"
  - "stages/generate-sds-spec.md"
  - "stages/generate-cas-spec.md"
  - "stages/generate-cis-spec.md"
  - "stages/generate-css-spec.md"
---

# Refactor Code Stage

## 1. PURPOSE

Stage 6 of 6 refactor pipeline. Analyze specs and source code, refactor with architectural changes allowed within boundary rules.

**Pipeline Context**:
```
Stage 1: build-context → task.md, boundary.md
Stage 2: generate-sds-spec → specs/sds.md (refactored design)
Stage 3: generate-cas-spec → specs/cas.md (refactored assurance)
Stage 4: generate-cis-spec → specs/cis.md (refactored implementation)
Stage 5: generate-css-spec → specs/css.md (refactored style)
Stage 6: refactor-code → src/*.* (refactored source)
```

**Prerequisites**: Stages 1-5 complete, specs regenerated, task/boundary exist

---

## 2. INPUTS

### 2.1 Syntax

```bash
/stage refactor-code --task-id <task-id> [--target=<target>] [--file <path>] [--prompt <text>]
```

### 2.2 Parameters

| Parameter   | Type   | Required | Default | Description                                |
| ----------- | ------ | -------- | ------- | ------------------------------------------ |
| `--task-id` | string | Yes      | -       | Task identifier                            |
| `--target`  | enum   | No       | full    | Execution target (full, frontend, backend) |
| `--file`    | string | No       | -       | Existing source file to refactor           |
| `--prompt`  | string | No       | -       | User prompt/goal description               |

### 2.3 Preconditions

- config.yaml parseable, paths configured
- task.md, boundary.md exist (from Stage 1)
- Stages 1-5 completed
- Specs regenerated: sds.md (Stage 2), cas.md (Stage 3), cis.md (Stage 4), css.md (Stage 5)
- Source and test code exist, tests pass

### 2.4 Configuration

**From config.yaml**:
- `project.mode.single.source.path`: Source path for fullstack/frontend/backend (default: "src")
- `project.mode.frontend.source.path`: Frontend source path for separated mode
- `project.mode.backend.source.path`: Backend source path for separated mode
- `specs.path`: Specs path (default: "specs")
- `project.mode.single.tests.path`: Tests path for fullstack/frontend/backend (default: "tests")
- `project.mode.frontend.tests.path`: Frontend tests path for separated mode
- `project.mode.backend.tests.path`: Backend tests path for separated mode
- `project.mode.single.source.language`: Language for fullstack/frontend/backend (typescript, javascript, python, go)
- `project.mode.frontend.source.language`: Frontend language for separated mode
- `project.mode.backend.source.language`: Backend language for separated mode

Resolution: `{project.mode.single.source.path}/*.*` → `src/*.*` (for fullstack/frontend/backend modes)

---

## 3. CONTRACT

### 3.1 Rules

Comply with `rules/base.md` (BD, CN, TR, AR), `rules/spec.md`, and `rules/refactor.md`.

### 3.2 Scope

**Included**:
- Refactor source with architectural changes allowed
- Update specs to reflect changes
- Assign Trace IDs
- Ensure boundary compliance
- Update boundary.md Actual Scope
- Maintain test coverage

**Excluded**: New features, test logic modification, scope expansion

> Allows architectural changes (unlike generate-source-code). Code MUST pass tests. Comply with boundary.md Scope and update Actual Scope.

---

## 4. STEPS

### Step 1: Pre-flight Check

**Actions**:
1. Read config.yaml
2. Resolve paths: task.md, boundary.md, source_dir, specs_dir, tests_dir
3. Verify files exist
4. Parse source_dir and source language
5. Verify source and test code exist
6. Validate target parameter

**MUST EXECUTE: Target Parameter Validation**:
```yaml
mode = config.project.mode.type
target = parameters.target OR "full"

# Valid combinations
valid_combinations = {
  fullstack:  ["full", "frontend", "backend"],
  frontend:  ["full", "frontend"],
  backend:   ["full", "backend"],
  separated: ["full", "frontend", "backend"]
}

IF target NOT IN valid_combinations[mode]:
  IF mode == "frontend" AND target == "backend":
    ERROR "target='backend' is incompatible with mode='frontend'.
           frontend projects have no backend component.
           Allowed target values: full, frontend"

  IF mode == "backend" AND target == "frontend":
    ERROR "target='frontend' is incompatible with mode='backend'.
           backend projects have no frontend component.
           Allowed target values: full, backend"

# Resolve scope
IF target == "full":
  IF mode == "fullstack" OR mode == "separated":
    scope = ["frontend", "backend"]
  ELSE IF mode == "frontend":
    scope = ["frontend"]
  ELSE IF mode == "backend":
    scope = ["backend"]
ELSE:
  scope = [target]
```

**Validation**: Config valid, paths resolved, language determined, source and tests exist, target validated

**Auto-continue**

---

### Step 2: Load Boundary and Specifications

**Actions**:
1. Read boundary.md
2. Parse MUST/MUST_NOT rules
3. Read specs (SRS, STS reference; SDS, CAS, CIS, CSS regenerated from Stages 2-5)
4. Read source and test code
5. Identify Trace IDs
6. Verify specs contain refactored elements from Stages 2-5

**Validation**: Boundary loaded, specs exist (SDS/CAS/CIS/CSS regenerated), code parseable, Trace IDs identified

**Auto-continue**

---

### Step 3: Analyze Refactoring Needs

**Actions**:
1. Scan source_dir
2. Parse code structure and architecture
3. Map to Trace IDs from specs
4. Identify opportunities: duplication, architecture, patterns, performance, maintainability, security
5. If --file: analyze specific file
6. If --prompt: identify user goals
7. Assess architectural change feasibility
8. Determine scope and impact
9. Verify within boundary rules

**Validation**: Code analyzed, mapped to Trace IDs, opportunities identified, goal understood, impact assessed

**Auto-continue**

---

### Step 4: Refactor Source Code

**Actions**:
1. Load language template
2. Design refactored architecture
3. For each module:
   - Refactor structure, apply patterns, improve maintainability, optimize performance
   - Include Trace ID in docs
   - Follow CSS guidelines
4. Architectural changes allowed: module restructuring, interface redesign, dependency reorganization, pattern implementation
5. Organize by module
6. Write to source_dir
7. Verify: structure improved, tests pass, no boundary violations, external interface preserved (unless intended)

**Validation**: Language matches, Trace IDs referenced, architecture improved, MUST rules pass, tests pass

**Auto-continue**

---

### Step 5: Update Specifications

**Actions**:
1. Analyze refactored code
2. Update SDS: architecture, module relationships, patterns
3. Update CIS: implementation details, interfaces
4. Update CSS: style adherence
5. Update CAS: assurance measures, validation criteria
6. Include Trace ID references
7. Write to specs/

**Validation**: SDS/CIS/CSS/CAS updated, Trace IDs referenced, format consistent

**Auto-continue**

---

### Step 6: Update Boundary Actual Scope

**Actions**:
1. Read boundary.md
2. Navigate to Actual Scope
3. Add Trace IDs with descriptions
4. Document files refactored
5. Document architectural changes
6. Update metrics
7. Document deviations
8. Document spec updates
9. Save boundary.md

**Validation**: Actual Scope updated, Trace IDs listed, changes documented, metrics updated

**Auto-continue**

---

### Step 7: Generate Validation Report

**Purpose**: Generate validation report for refactored code using validation_template.md.

**Actions**:

1. **Read Validation Template**:
   - Load `templates/validation_template.md`
   - Extract expected validation structure

2. **Collect Validation Results from Previous Steps**:
   - Step 1-6 validation results (refactoring, spec updates, test compliance, boundary compliance)
   - Architecture improvement validations
   - Specification consistency checks

3. **Generate Validation Report**:
   - Fill validation_template.md sections with collected results
   - Use Section 6 (Detailed Validation) for refactoring-specific details
   - Write to `{project.task.path}/{project.task.filename.report}` with `report_name="validation"`
   - Resolves to: `tasks/{task-id}/validation_report.md`

**Validation**:
- [ ] Validation template structure followed
- [ ] Previous steps' validation results collected and documented
- [ ] Validation report generated in task directory

**Auto-continue**

---

### Step 8: Stage Completion

**Output**:
```
=== Stage Completion: refactor-code ===

Task ID: <task-id>
Status: SUCCESS

Outputs:
- src/*.* (refactored source)
- specs/sds.md, specs/cis.md, specs/css.md, specs/cas.md (updated)
- task/boundary.md (Actual Scope updated)

Modules: <count>
Architectural Changes: <count>
Trace IDs: REFACTOR-*, ARCH-*
Boundary Compliance: PASSED
Tests: PASSED
```

**Wait for confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

```
src/*.* (refactored source)
specs/sds.md (updated design)
specs/cis.md (updated implementation)
specs/css.md (updated style)
specs/cas.md (updated assurance)
task/boundary.md (Actual Scope updated)
tasks/{task-id}/validation_report.md (validation report)
```

**Report Path**: `{project.task.path}/{project.task.filename.report}` with `report_name="validation"`

### 5.2 Trace IDs

- **Modified**: REFACTOR-*, ARCH-*
- **Inherited**: FR-*, NFR-*, SDS-*, STS-*, CAS-*, DC-*, PK/CL/FN/FL-*

---

## 6. VALIDATION

### 6.1 Success Criteria

- [ ] Source refactored, parseable, matches language
- [ ] Architectural improvements implemented
- [ ] Modules reference Trace IDs
- [ ] Path matches config
- [ ] MUST rules pass, no MUST_NOT violations
- [ ] boundary.md updated
- [ ] Specs updated to reflect changes
- [ ] All tests pass
- [ ] User goal reflected
- [ ] External behavior preserved (unless intended)
- [ ] Validation report generated and follows validation_template.md structure
- [ ] Validation report contains refactoring validation results

### 6.2 Quality Gates

| Gate                 | Check Method          | Pass Condition               |
| -------------------- | --------------------- | ---------------------------- |
| Trace ID coverage    | Verify vs specs       | All spec elements maintained |
| Test compliance      | Run tests             | All pass                     |
| Boundary compliance  | Check MUST/MUST_NOT   | 100% MUST pass               |
| Framework compliance | Validate syntax       | No syntax errors             |
| Scope compliance     | Verify scope          | No expansion                 |
| Style compliance     | Check vs CSS          | Matches CSS                  |
| Architecture quality | Assess improvements   | Meets refactor goals         |
| Specification sync   | Compare specs vs code | Specs reflect code           |

---

## 7. ERROR HANDLING

| Error Condition            | Action                    |
| -------------------------- | ------------------------- |
| Upstream stages incomplete | Abort, require Stages 1-5 |
| Config/specs/tests missing | Abort                     |
| Specs not regenerated      | Abort, return to Stage 2  |
| Language detection fail    | Show error, wait          |
| Refactoring fail           | Show error, wait          |
| Source write fail          | Show error, wait          |
| Validation fail            | Show failures, wait       |
| Tests fail                 | Show failing, wait        |
| Boundary violation         | Abort, revert             |
| Scope expansion            | Abort, revert             |

**Rollback**:
- Upstream incomplete: Do not proceed
- Refactoring fails: Revert source
- Spec update fails: Keep code, manual update
- boundary.md fails: Keep code/specs, manual update
- Validation fails: Display report, wait
- Boundary violation: Always abort and revert

---

## 8. NOTES

- Stage 6 of 6 refactor pipeline, MUST NOT execute in isolation
- Requires outputs from Stages 1-5, specs must be regenerated
- Allows architectural changes (unlike generate-source-code)
- Paths from config.yaml: source_dir, language.source
- Auto-continue after steps, confirm at completion
- Trace ID formats: REFACTOR-<MODULE>-<NNN>, ARCH-<MODULE>-<NNN>
- Comply with boundary.md Scope, update Actual Scope
- Supported languages: typescript, javascript, python, go
- Code MUST pass tests, MUST NOT expand scope
- Specs must be updated to reflect refactored implementation
- External behavior preserved unless architectural change intended

---

## 9. RELATED FILES

| Type   | Path                                                   | Description                    |
| ------ | ------------------------------------------------------ | ------------------------------ |
| Config | skills/contract-coding/config.yaml                     | Configuration                  |
| Rules  | skills/contract-coding/rules/base.md                   | Base rules                     |
| Rules  | skills/contract-coding/rules/spec.md                   | Spec rules                     |
| Rules  | skills/contract-coding/rules/refactor.md               | Refactor rules                 |
| Input  | task/{task_id}/task.md                                 | Task definition                |
| Input  | task/{task_id}/boundary.md                             | Boundary rules                 |
| Input  | specs/srs.md, specs/sts.md                             | Requirements, Tests            |
| Input  | specs/sds.md, specs/cas.md, specs/cis.md, specs/css.md | Regenerated specs (Stages 2-5) |
| Input  | tests/*.test.*                                         | Test code                      |
| Output | src/*.*                                                | Refactored source              |
| Output | specs/sds.md, specs/cis.md, specs/css.md, specs/cas.md | Updated specs                  |
