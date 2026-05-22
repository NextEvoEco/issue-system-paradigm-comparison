---
id: "test-code"
name: "Test Code"
version: "2.1"
category: "execution"
aliases: ["test", "generate-tests", "test-code"]
est_execution_time: 180
depends_on:
  - "config.yaml"
stages:
  - build-context
  - generate-test-code
rules:
  - base
  - test_code
---

# Test Code Command

## 1. DESCRIPTION

Execute complete test pipeline: build-context → generate-test-code → verify-test-code → run-tests.

Generates tests at three levels (unit, integration, e2e) with mock implementations, verifies executability, runs test suite, and auto-fixes errors.

**See**: `stages/generate-test-code.md` for detailed mock strategy and implementation.

---

## 2. STAGE FLOW

### 2.1 Stages from config.yaml

```yaml
command_stages.test-code.stages:
  - build-context         # produce task.md, boundary.md
  - generate-test-code    # generate tests/
  - verify-test-code      # validate syntax and structure
  - run-tests             # execute suite, fix errors, report
command_stages.test-code.rules:
  - base, test_code
```

### 2.2 Execution Sequence

1. **build-context**: Build task.md and boundary.md
2. **generate-test-code**: Generate unit/integration/e2e tests
3. **verify-test-code**: Validate syntax, imports, structure
4. **run-tests**: Execute suite, auto-fix errors, report results

**Dependencies**: Each stage requires outputs from previous stages; requires STS, CIS specs

**Rules applied**: base.md, test_code.md from `skills/contract-coding/rules/`

**Auto-fix**: Enabled by default, max 3 retries

---

## 3. SYNTAX

```bash
/test-code [--target=<target>] [options]
```

**Prompt mode**: `generate test code`, `test code generation`, `produce tests`

**File mode**: `/test-code --file <file-path>`

---

## 4. PARAMETERS

| Parameter       | Type   | Default | Description                                |
| --------------- | ------ | ------- | ------------------------------------------ |
| `--target`      | enum   | full    | Execution target (full, frontend, backend) |
| `--file`        | string | -       | Existing test file to modify               |
| `--prompt`      | string | -       | User prompt/goal description               |
| `--framework`   | enum   | auto    | Test framework                             |
| `--no-verify`   | flag   | false   | Skip verification stage                    |
| `--no-run`      | flag   | false   | Skip test execution                        |
| `--no-fix`      | flag   | false   | Disable auto-fix                           |
| `--max-retries` | number | 3       | Max retry attempts                         |
| `--coverage`    | flag   | false   | Generate coverage report                   |
| `--verbose`     | flag   | false   | Detailed output                            |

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

**Trace ID**:
- Trace IDs are generated automatically based on project configuration
- Format variables: {prefix}, {level}, {sequence}, {feature}, {target}

**Examples**:
```bash
/test-code                           # Use config mode
/test-code --target=frontend        # Only frontend tests
/test-code --target=backend         # Only backend tests
/test-code --target=frontend --coverage  # Frontend tests with coverage
```

---

## 5. PRECONDITIONS

### 5.1 Required Files

- [ ] `.claude/skills/contract-coding/config.yaml`
- [ ] `stages/build-context.md`, `generate-test-code.md`
- [ ] `rules/base.md`, `test_code.md`
- [ ] `specs/sts.md`, `specs/cis.md`

### 5.2 Required Permissions

- [ ] Project directory read/write
- [ ] tests/ directory creation and modification

### 5.3 Configuration

See config.yaml structure (paths: specs_dir, tests_dir; language: test; auto_fix, max_retries, timeout)

---

## 6. CONTRACT

### 6.1 MUST

- Execute all 4 stages in order
- Apply all rule files from config.yaml
- Verify test code is executable
- Run test suite (unless --no-run)
- Auto-fix errors when enabled
- Respect max_retries limit
- Never modify production code

### 6.2 MUST_NOT

- Skip build-context or generate-test-code
- Modify production code (even when fixing)
- Exceed max_retries
- Modify test framework config
- Hardcode file paths

### 6.3 Scope

**Included**: All 4 stages, verification, test execution, auto-fix, coverage reporting

**Excluded**: Production code generation/modification, test framework dependency installation

---

## 7. OUTPUTS

### 7.1 Files Created

| Type       | Path                          | Description              |
| ---------- | ----------------------------- | ------------------------ |
| Task       | `task/task.md`                | Execution summary        |
| Boundary   | `task/boundary.md`            | Actual scope             |
| Tests      | `tests/**/*.test.*`           | Generated tests          |
| Mocks      | `tests/mocks/*.*`             | Mock implementations     |
| Setup      | `tests/setup.*`               | Test configuration       |
| Validation | `tests/.validation-report.md` | Validation results       |
| Results    | `tests/.test-results.txt`     | Test results             |
| Coverage   | `tests/.coverage-report.md`   | Coverage (if --coverage) |

### 7.2 Console Output

**Success**:
```
=== Command Result: test-code ===
Status: SUCCESS
Stages: build-context → generate-test-code → verify-test-code → run-tests
Tests: Unit 8, Integration 5, E2E 2
Execution: 15/15 passed, Duration: 12.3s
Coverage: 87.5% statements, 82.1% branches
Duration: 180s
```

**With auto-fix**:
```
Status: SUCCESS (after auto-fix)
Timeline: Initial 12/15 → Fix 1: 14/15 → Fix 2: 15/15
Errors Fixed: 3 (mock config, async timeout, test data)
Duration: 245s, Auto-fix: 2 attempts
```

**Error**:
```
=== Command Error: test-code ===
Status: ERROR, Stage: <stage-id>, Error Code: ERR_XXX
Message: <error description>
Completed: <N>/4 stages
```

---

## 8. ERROR HANDLING

| Error Code           | Condition                | Action                                |
| -------------------- | ------------------------ | ------------------------------------- |
| `ERR_001`            | config.yaml missing      | Display and abort                     |
| `ERR_TEST_001`       | STS/CIS missing          | Display and abort                     |
| `ERR_TEST_VERIF_001` | Syntax validation failed | Auto-fix if enabled, abort if fails   |
| `ERR_TEST_VERIF_002` | Import resolution failed | Auto-fix, abort if cannot resolve     |
| `ERR_TEST_VERIF_003` | Structure invalid        | Auto-fix, abort if cannot fix         |
| `ERR_TEST_RUN_001`   | Test execution failed    | Auto-fix, retry up to max_retries     |
| `ERR_TEST_RUN_002`   | Timeout                  | Extend timeout or skip, continue      |
| `ERR_TEST_FIX_001`   | Auto-fix failed          | Increment retry, retry if under limit |
| `ERR_TEST_FIX_002`   | Max retries exceeded     | Save report, abort                    |

**Error recovery**: Pause on error and wait for user handling

---

## 9. VALIDATION

### 9.1 Success Criteria

- [ ] All 4 stages executed successfully
- [ ] All tests pass with generated mocks
- [ ] No test timeouts or crashes
- [ ] Auto-fix within max_retries
- [ ] Tests parseable with no syntax/import errors
- [ ] Production code not modified
- [ ] Trace IDs correct
- [ ] Coverage meets requirements (if specified)

### 9.2 Quality Gates

| Gate                | Check                    | Pass                        |
| ------------------- | ------------------------ | --------------------------- |
| Config exists       | Check config.yaml        | Valid YAML                  |
| Stage sequence      | Compare with config      | Exact match                 |
| Test syntax         | Validate syntax          | No parser errors            |
| Test imports        | Verify imports           | No missing/circular deps    |
| Test structure      | Validate structure       | Valid framework structure   |
| Test execution      | Run suite                | All tests pass              |
| Test integrity      | Check production code    | No modifications            |
| Boundary compliance | Compare with boundary.md | All rules pass              |
| Auto-fix effective  | Check fix rate           | Resolved within max_retries |

---

## 10. NOTES

- Detailed implementation in `stages/generate-test-code.md`
- Stages configured in `config.yaml` under `command_stages.test-code`
- Auto-fix enabled by default (max 3 retries)
- Never modifies production code
- Test levels: Unit (fast), Integration (moderate), E2E (slow)
