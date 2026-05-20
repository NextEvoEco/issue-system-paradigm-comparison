---
id: "source-code"
name: "Source Code"
version: "1.0"
category: "execution"
aliases: ["source", "generate-source", "source-code-generation"]
est_execution_time: 300
depends_on:
  - "config.yaml"
stages:
  - build-context
  - generate-source-code
rules:
  - base
  - source_code
---

# Source Code Command

## 1. DESCRIPTION

Execute build-context and source code generation stage to produce or modify source code based on specifications and test requirements.

**Core features**:
- build-context → generate-source-code (2 stages)
- Analyze existing source code and specification gaps
- Generate source code based on SDS, CAS, CIS, CSS specifications
- Ensure all generated source code passes test requirements
- Support multiple languages (typescript, javascript, python, go)

---

## 2. STAGE FLOW

### 2.1 Stages from config.yaml

```yaml
command_stages.source-code.stages:
  - build-context         # produce task.md, boundary.md
  - generate-source-code   # produce src/*
command_stages.source-code.rules:
  - base, source_code
```

### 2.2 Execution Sequence

1. **build-context**: Build task.md and boundary.md from prompt
2. **generate-source-code**: Generate or modify source code

**Dependencies**: generate-source-code requires task.md, boundary.md, specs (SDS, CAS, CIS, CSS), and test code

**Rules applied**: base.md, source_code.md from `skills/contract-coding/rules/`

---

## 3. SYNTAX

```bash
/source-code [--target=<target>] [options]
```

**Prompt mode**: `generate source code`, `adjust source code based on specs`, `implement specifications`

---

## 4. PARAMETERS

| Parameter  | Type   | Default | Description                                |
| ---------- | ------ | ------- | ------------------------------------------ |
| `--target` | enum   | full    | Execution target (full, frontend, backend) |
| `--file`   | string | -       | Existing source file to modify             |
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
/source-code                           # Use config mode
/source-code --target=frontend        # Only frontend source
/source-code --target=backend         # Only backend source
/source-code --target=frontend --file=src/app.tsx  # Modify specific file
```

---

## 5. PRECONDITIONS

### 5.1 Required Files

- [ ] `.claude/skills/contract-coding/config.yaml`
- [ ] `stages/build-context.md`, `generate-source-code.md`
- [ ] `specs/`: SRS, SDS, STS, CAS, CIS, CSS documents
- [ ] `tests/`: Test code directory

### 5.2 Required Permissions

- [ ] Project directory read/write
- [ ] Source directory creation/modification

### 5.3 Configuration

See config.yaml structure (paths: source_dir, specs_dir, tests_dir; language: source, test)

---

## 6. CONTRACT

### 6.1 MUST

- Execute stages in order: build-context → generate-source-code
- Apply all rule files from config.yaml
- Resolve all file paths from config.yaml (no hardcoding)
- Ensure generated source code passes all tests
- Update boundary.md Actual Scope after generation
- Execute stages in defined order

### 6.2 MUST_NOT

- Skip build-context or generate-source-code
- Continue on stage failure
- Modify upstream generated files (specs, tests)
- Generate source code that violates boundary rules
- Expand scope beyond declared boundary
- Hardcode file paths

### 6.3 Scope

**Included**: Execute build-context, generate-source-code, analyze code, generate/modify source code, ensure test compliance

**Excluded**: Generate test code, generate specifications, execute tests beyond validation, modify test code

---

## 7. OUTPUTS

### 7.1 Files Created

| Stage                | Output Path                            |
| -------------------- | -------------------------------------- |
| build-context        | `task/task.md`, `boundary/boundary.md` |
| generate-source-code | `src/*.*` (source code files)          |

### 7.2 Console Output

**Success**:
```
=== Command Result: source-code ===
Status: SUCCESS
Stages: build-context, generate-source-code
Outputs: task.md, boundary.md, src/*.*
Tests Status: PASS
Duration: 180s
```

**Error**:
```
=== Command Error: source-code ===
Status: ERROR, Stage: <stage-id>, Error Code: ERR_XXX
Message: <error description>
Completed: <N>/2 stages
```

---

## 8. ERROR HANDLING

| Error Code       | Condition                       | Action                           |
| ---------------- | ------------------------------- | -------------------------------- |
| `ERR_001`        | config.yaml not found           | Display error and abort          |
| `ERR_002`        | Stage file not found            | Display error and abort          |
| `ERR_003`        | build-context failed            | Display error and abort          |
| `ERR_SOURCE_001` | Specification documents missing | Display error and abort          |
| `ERR_SOURCE_002` | Test code not found             | Display error and abort          |
| `ERR_SOURCE_003` | Source generation failed        | Display error, wait for handling |
| `ERR_SOURCE_004` | Tests failed                    | Show failing tests, wait for fix |
| `ERR_SOURCE_005` | Boundary violation detected     | Abort and revert                 |

**Error recovery**: Pause on error and wait for user handling

---

## 9. VALIDATION

### 9.1 Success Criteria

- [ ] All stages from config.yaml executed successfully
- [ ] Source code files exist and are parseable
- [ ] File paths match config.yaml
- [ ] All rule validations pass (base, source_code)
- [ ] All tests pass
- [ ] boundary.md Actual Scope updated

### 9.2 Quality Gates

| Gate                | Check Method             | Pass Condition           |
| ------------------- | ------------------------ | ------------------------ |
| Stage sequence      | Compare with config.yaml | Matches exactly          |
| Output files        | Check file existence     | All required files exist |
| Source output       | Parse src/*.*            | No syntax errors         |
| Test compliance     | Run test suite           | All tests pass           |
| Boundary compliance | Compare with boundary.md | 100% pass                |
| Rule compliance     | Verify rules applied     | All rules satisfied      |

---

## 10. NOTES

- Stages and rules defined in `config.yaml` under `command_stages.source-code`
- All commands execute build-context first
- Rule files location: `skills/contract-coding/rules/`
- File paths resolved from config.yaml (no hardcoding)
- Source code language from `project.mode.single.source.language` (or frontend/backend.source.language for separated mode)
- Source code path from `project.mode.single.source.path` (default: src)
- Test path from `project.mode.single.tests.path` (default: tests)
- Specs path from `specs.path` (default: specs)
- Supported languages: typescript, javascript, python, go
- Source code must comply with boundary rules (BD, CN, TR, AR, TI)
