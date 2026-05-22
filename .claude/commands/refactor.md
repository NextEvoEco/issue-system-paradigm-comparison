---
id: "refactor"
name: "Refactor"
version: "2.1"
category: "execution"
aliases: ["refactor-code", "code-refactor", "improve-code"]
est_execution_time: 480
depends_on:
  - "config.yaml"
stages:
  - build-context
  - generate-sds-spec
  - generate-cas-spec
  - generate-cis-spec
  - generate-css-spec
  - refactor-code
rules:
  - base
  - spec
  - refactor
---

# Refactor Command

## 1. DESCRIPTION

Execute build-context and refactoring pipeline to analyze existing specifications and source code, identify refactoring opportunities, adjust specifications and source code with architectural changes allowed.

**Core features**:
- build-context → [4 spec regeneration stages] → refactor-code (6 stages total)
- Regenerate specifications (SDS, CAS, CIS, CSS) to reflect refactored design
- Apply architectural improvements and design patterns
- Ensure refactored code passes existing tests

---

## 2. STAGE FLOW

### 2.1 Stages from config.yaml

```yaml
command_stages.refactor.stages:
  - build-context          # produce task.md, boundary.md
  - generate-sds-spec      # regenerate specs/sds.md
  - generate-cas-spec      # regenerate specs/cas.md
  - generate-cis-spec      # regenerate specs/cis.md
  - generate-css-spec      # regenerate specs/css.md
  - refactor-code          # refactor src/*.*
command_stages.refactor.rules:
  - base, spec, refactor
```

### 2.2 Execution Sequence

1. **build-context**: Build task.md and boundary.md from prompt
2. **generate-sds-spec**: Regenerate SDS with refactored design
3. **generate-cas-spec**: Regenerate CAS with refactored assurance
4. **generate-cis-spec**: Regenerate CIS with refactored implementation
5. **generate-css-spec**: Regenerate CSS with refactored style
6. **refactor-code**: Refactor source code with architectural improvements

**Dependencies**: Each stage requires outputs from all previous stages

**Rules applied**: base.md, spec.md, refactor.md from `skills/contract-coding/rules/`

---

## 3. SYNTAX

```bash
/refactor [--target=<target>] [options]
```

**Prompt mode**: `refactor source code`, `improve code architecture`, `apply design patterns`

---

## 4. PARAMETERS

| Parameter  | Type   | Default | Description                                |
| ---------- | ------ | ------- | ------------------------------------------ |
| `--target` | enum   | full    | Execution target (full, frontend, backend) |
| `--file`   | string | -       | Existing source file to refactor           |
| `--prompt` | string | -       | User prompt/goal description               |

### 4.1 Target Parameter

**Values**:
- `full` (default): Execute based on config mode
- `frontend`: Process only frontend (must be compatible with mode)
- `backend`: Process only backend (must be compatible with mode)

**Validation Rules**:
```yaml
# MUST EXECUTE: Target Parameter Validation

mode = config.project.mode.type  # fullstack | frontend | backend | separated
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
```

**Examples**:
```bash
/refactor                           # Use config mode
/refactor --target=frontend        # Only frontend refactoring
/refactor --target=backend         # Only backend refactoring
/refactor --target=frontend --file=src/app.tsx  # Refactor specific file
```

---

## 5. PRECONDITIONS

### 5.1 Required Files

- [ ] `.claude/skills/contract-coding/config.yaml`
- [ ] `stages/build-context.md`, 4 spec generation stages, `stages/refactor-code.md`
- [ ] Existing `specs/{sds,sds,cas,cis,css}.md` and `src/` directory
- [ ] `tests/` directory

### 5.2 Required Permissions

- [ ] Project directory and src/ read/write
- [ ] Specs directory read/write
- [ ] File creation and modification

### 5.3 Configuration

See config.yaml structure (paths: source_dir, specs_dir, tests_dir; language: source)

---

## 6. CONTRACT

### 6.1 MUST

- Execute all 6 stages in exact order defined in config.yaml
- Execute build-context first (no exceptions)
- Regenerate all 4 specifications (SDS, CAS, CIS, CSS) even if files exist
- Use outputs from previous stages as inputs for next stage
- Ensure refactored source code passes all existing tests
- Allow architectural changes within refactor rules
- Execute stages in defined order
- Pause on error and wait for user resolution

### 6.2 MUST_NOT

- Skip any stage (all 6 stages mandatory)
- Reorder stages or execute out of sequence
- Jump directly to refactor-code
- Continue execution when any stage fails
- Skip specification regeneration
- Modify SRS and STS (requirements stay unchanged)
- Modify existing test code
- Expand scope beyond boundary rules
- Hardcode file paths

### 6.3 Scope

**Included**: Execute all 6 stages, analyze code, refactor with architectural changes, regenerate specs, ensure test compliance

**Excluded**: Modify SRS/STS, modify test code, create new features, expand requirements

---

## 7. OUTPUTS

### 7.1 Files Created

| Stage             | Output Path                            |
| ----------------- | -------------------------------------- |
| build-context     | `task/task.md`, `boundary/boundary.md` |
| generate-sds-spec | `specs/sds.md` (regenerated)           |
| generate-cas-spec | `specs/cas.md` (regenerated)           |
| generate-cis-spec | `specs/cis.md` (regenerated)           |
| generate-css-spec | `specs/css.md` (regenerated)           |
| refactor-code     | `src/*.*` (refactored)                 |

### 7.2 Console Output

**Success**:
```
=== Command Result: refactor ===
Status: SUCCESS
Stages: build-context + 5 execution stages
Outputs: task.md, boundary.md, 4 regenerated specs, refactored src/
Tests Status: PASS
Duration: 420s
```

**Error**:
```
=== Command Error: refactor ===
Status: ERROR, Stage: <stage-id>, Error Code: ERR_XXX
Message: <error description>
Completed: <N>/6 stages
```

---

## 8. ERROR HANDLING

| Error Code         | Condition                                    | Action                           |
| ------------------ | -------------------------------------------- | -------------------------------- |
| `ERR_001~003`      | Config/stage missing or build-context failed | Display error and abort          |
| `ERR_REFACTOR_001` | Source code not found                        | Display error and abort          |
| `ERR_REFACTOR_002` | Spec regeneration failed                     | Display error and abort          |
| `ERR_REFACTOR_003` | Refactoring analysis failed                  | Display error, wait for handling |
| `ERR_REFACTOR_004` | Source refactoring failed                    | Display error, wait for handling |
| `ERR_REFACTOR_005` | Tests failed                                 | Show failing tests, wait for fix |
| `ERR_REFACTOR_006` | Boundary violation                           | Abort and revert                 |
| `ERR_REFACTOR_007` | Architectural change failed                  | Show error, wait for handling    |

**Error recovery**: Pause on error and wait for user resolution

---

## 9. VALIDATION

### 9.1 Success Criteria

- [ ] All 6 stages executed successfully in correct order
- [ ] All 4 specifications regenerated accurately reflect refactored code
- [ ] Source code refactored and parseable
- [ ] All tests pass
- [ ] File paths match config.yaml
- [ ] All rule validations pass (base, spec, refactor)
- [ ] Trace IDs maintained across specifications

### 9.2 Quality Gates

| Gate                 | Check Method             | Pass Condition         |
| -------------------- | ------------------------ | ---------------------- |
| Stage sequence       | Compare with config.yaml | Exact match (6 stages) |
| Stage dependencies   | Verify inputs/outputs    | All satisfied          |
| Spec outputs         | Parse specs/*.md         | No syntax errors       |
| Source output        | Parse src/*.*            | No syntax errors       |
| Test compliance      | Run test suite           | All tests pass         |
| Boundary compliance  | Compare with boundary.md | 100% pass              |
| Trace ID consistency | Verify Trace IDs         | All IDs maintained     |
| Architecture quality | Assess changes           | Meets refactor goals   |

---

## 10. NOTES

- All 6 stages MUST execute in sequence (non-negotiable)
- Each stage's output becomes input for next stage
- No stage can be skipped, even if specs exist
- SRS and STS are NOT modified (requirements stable)
- Specifications (SDS, CAS, CIS, CSS) are REGENERATED in sequence
- Architectural changes allowed within refactor rules
- External behavior preserved unless architectural change intended
- Supported languages: typescript, javascript, python, go
- Rule files location: `skills/contract-coding/rules/`
- File paths resolved from config.yaml (no hardcoding)
