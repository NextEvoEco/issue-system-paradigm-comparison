---
id: "generate-source-code"
version: "2.3"
est_token_cost: 15000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/source_code.md"
  - "templates/validation_template.md"
  - "task/{task_id}/task.md"
  - "task/{task_id}/boundary.md"
---

# Generate Source Code Stage

## 1. PURPOSE

Analyze specifications and test code, generate/modify source code based on user goal.

---

## 2. INPUTS

### 2.1 Syntax

```bash
/stage generate-source-code --task-id <task-id> [--file <path>] [--prompt <text>]
```

### 2.2 Parameters

| Parameter   | Type   | Required | Default | Description                    |
| ----------- | ------ | -------- | ------- | ------------------------------ |
| `--task-id` | string | Yes      | -       | Task identifier                |
| `--file`    | string | No       | -       | Existing source file to modify |
| `--prompt`  | string | No       | -       | User prompt/goal description   |

### 2.3 Preconditions

- config.yaml parseable
- task.md and boundary.md exist
- build-context complete
- Specs exist (SRS, SDS, STS, CAS, CIS, CSS)
- Test code exists

### 2.4 Configuration

**From config.yaml**:

**Project Type**:
```yaml
project:
  mode:
    type: "fullstack"  # fullstack | frontend | backend | separated
```

**Target Parameter**:
```yaml
target: "full"  # full | frontend | backend
```

**Paths**:
- `project.mode.single.source.path`: Source output (for fullstack/frontend/backend modes)
- `project.mode.frontend.source.path`: Frontend source (for separated mode)
- `project.mode.backend.source.path`: Backend source (for separated mode)
- `specs.path`: Specs path (default: "specs")
- `project.mode.single.tests.path`: Tests path (for fullstack/frontend/backend modes)
- `project.mode.frontend.tests.path`: Frontend tests (for separated mode)
- `project.mode.backend.tests.path`: Backend tests (for separated mode)

**Path Resolution by Mode**:
```yaml
IF mode IN ["fullstack", "frontend", "backend"]:
  source_dir = config.project.mode.single.source.path
  source_language = config.project.mode.single.source.language
  tests_dir = config.project.mode.single.tests.path
  tests_language = config.project.mode.single.tests.language

IF mode == "separated":
  IF target == "frontend" OR target == "full":
    frontend_source_dir = config.project.mode.frontend.source.path
    frontend_language = config.project.mode.frontend.source.language
    frontend_tests_dir = config.project.mode.frontend.tests.path
    frontend_tests_language = config.project.mode.frontend.tests.language
  IF target == "backend" OR target == "full":
    backend_source_dir = config.project.mode.backend.source.path
    backend_language = config.project.mode.backend.source.language
    backend_tests_dir = config.project.mode.backend.tests.path
    backend_tests_language = config.project.mode.backend.tests.language
```

---

## 3. CONTRACT

### 3.1 Rules

Comply with `rules/base.md` (BD, CN, TR, AR) and `rules/source_code.md` (TI).

### 3.2 Scope

**Included**:
- Generate/modify source code based on specifications
- Assign Trace IDs to modules
- Ensure compliance with boundary rules
- Update boundary.md Actual Scope

**Excluded**: Test generation, test execution, spec modification

> Source code MUST pass all tests. Comply with boundary.md Scope and update Actual Scope.

---

## 4. STEPS

### Step 1: Pre-flight Check

**Actions**:
1. Read config.yaml for project type, paths, language
2. Resolve paths: task.md, boundary.md, source_dir, specs_dir, tests_dir
3. Verify files exist
4. Parse source_dir and source language
5. Verify test code exists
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

**Validation**: Config valid, paths resolved, language determined, tests exist, target validated

**Auto-continue**

---

### Step 2: Load Boundary and Specifications

**Actions**:
1. Read boundary.md
2. Parse MUST/MUST_NOT rules
3. Read specs (SRS, SDS, STS, CAS, CIS, CSS)
4. Read test code
5. Identify Trace IDs

**Validation**: Boundary loaded, specs exist, tests parseable, Trace IDs identified

**Auto-continue**

---

### Step 3: Analyze Existing Source Code

**Actions**:
1. Scan source_dir for existing files
2. Parse existing code structure
3. Map to Trace IDs from specs
4. Identify gaps: missing implementations, misalignment with SDS/CIS, test failures, scope violations
5. If --file: analyze specific file
6. If --prompt: identify user goals
7. Determine modifications

**Validation**: Source analyzed, mapped to Trace IDs, gaps documented, goal understood

**Auto-continue**

---

### Step 4: Generate Source Code

**Actions**:
1. Load language template
2. For each Trace ID element:
   - Generate code matching SDS architecture
   - Include Trace ID in docs
   - Implement per SRS/SDS/CIS
   - Follow CSS style
   - Ensure STS test coverage
3. Generate new modules for gaps
4. Update existing code for modifications
5. Organize by module
6. Write to source_dir
7. Verify: SDS structure, CIS compliance, CSS style, tests pass, no boundary violations

**Validation**: Language conventions match, Trace IDs referenced, specs aligned, MUST rules pass, tests pass

**Auto-continue**

---

### Step 5: Update Boundary Actual Scope

**Actions**:
1. Read boundary.md
2. Navigate to Actual Scope
3. Add Trace IDs with descriptions
4. Document files created/modified
5. Update metrics
6. Document deviations
7. Save boundary.md

**Validation**: Actual Scope updated, Trace IDs listed, files documented, deviations recorded

**Auto-continue**

---

### Step 6: Generate Validation Report

**Purpose**: Generate validation report for generated source code using validation_template.md.

**Actions**:

1. **Read Validation Template**:
   - Load `templates/validation_template.md`
   - Extract expected validation structure

2. **Collect Validation Results from Previous Steps**:
   - Step 1-5 validation results (source generation, test compliance, boundary compliance)
   - Specification traceability validations
   - Language and framework validations

3. **Generate Validation Report**:
   - Fill validation_template.md sections with collected results
   - Use Section 6 (Detailed Validation) for source-specific details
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
=== Stage Completion: generate-source-code ===

Task ID: <task-id>
Status: SUCCESS

Outputs:
- src/*.* (source files)
- task/boundary.md (Actual Scope updated)

Modules: <count>
Trace IDs: CODE-*, IMPL-*
Boundary Compliance: PASSED
Tests: PASSED
```

**Wait for confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

```
src/*.* (source files)
task/boundary.md (Actual Scope updated)
tasks/{task-id}/validation_report.md (validation report)
```

**Report Path**: `{project.task.path}/{project.task.filename.report}` with `report_name="validation"`

### 5.2 Trace IDs

- **Created**: CODE-*, IMPL-*
- **Inherited**: FR-*, NFR-*, SDS-*, STS-*, CAS-*, DC-*, PK/CL/FN/FL-*

---

## 6. VALIDATION

### 6.1 Success Criteria

- [ ] Source exists, parseable, matches language
- [ ] Modules reference Trace IDs
- [ ] Path matches config
- [ ] MUST rules pass, no MUST_NOT violations
- [ ] boundary.md updated
- [ ] Aligns with SDS/CIS, follows CSS
- [ ] All tests pass
- [ ] User goal reflected
- [ ] Validation report generated and follows validation_template.md structure
- [ ] Validation report contains source code validation results

### 6.2 Quality Gates

| Gate                 | Check Method        | Pass Condition      |
| -------------------- | ------------------- | ------------------- |
| Trace ID coverage    | Verify vs SDS       | All SDS implemented |
| Test compliance      | Run tests           | All pass            |
| Boundary compliance  | Check MUST/MUST_NOT | 100% MUST pass      |
| Framework compliance | Validate syntax     | No syntax errors    |
| Scope compliance     | Verify scope        | No expansion        |
| Style compliance     | Check vs CSS        | Matches CSS         |

---

## 7. ERROR HANDLING

| Error Condition            | Action              |
| -------------------------- | ------------------- |
| Config/specs/tests missing | Abort               |
| Language detection fail    | Show error, wait    |
| Source generation fail     | Show error, wait    |
| Trace ID missing           | Show missing, wait  |
| Source write fail          | Show error, wait    |
| Validation fail            | Show failures, wait |
| Tests fail                 | Show failing, wait  |
| Boundary violation         | Abort, revert       |
| Scope expansion            | Abort, revert       |

**Rollback**:
- Generation fails: Delete partial files
- boundary.md fails: Keep source, manual update
- Validation fails: Display report, wait
- Tests fail: Display failures, wait
- Boundary violation: Always abort and revert

---

## 8. NOTES

- Handles new generation and existing modification
- Paths from config.yaml: source_dir, language.source
- Auto-continue after steps, confirm at completion
- Trace ID formats: CODE-<MODULE>-<NNN>, IMPL-<MODULE>-<NNN>
- Comply with boundary.md Scope, update Actual Scope
- Supported languages: typescript, javascript, python, go
- Source code MUST pass tests, MUST NOT expand scope

---

## 9. RELATED FILES

| Type   | Path                                        | Description       |
| ------ | ------------------------------------------- | ----------------- |
| Config | skills/contract-coding/config.yaml          | Configuration     |
| Rules  | skills/contract-coding/rules/base.md        | Base rules        |
| Rules  | skills/contract-coding/rules/source_code.md | Source rules (TI) |
| Input  | task/{task_id}/task.md                      | Task definition   |
| Input  | task/{task_id}/boundary.md                  | Boundary rules    |
| Input  | specs/srs.md                                | Requirements      |
| Input  | specs/sds.md                                | Design            |
| Input  | specs/sts.md                                | Tests             |
| Input  | specs/cas.md                                | Architecture      |
| Input  | specs/cis.md                                | Implementation    |
| Input  | specs/css.md                                | Structure         |
| Input  | tests/*.test.*                              | Test code         |
| Output | src/*.*                                     | Generated source  |
