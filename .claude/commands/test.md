---
id: "test"
name: "Run Tests"
version: "1.0"
category: "execution"
aliases: ["run-tests", "execute-tests"]
est_execution_time: 180
depends_on:
  - "config.yaml"
stages:
  - build-context
  - run-tests
rules:
  - base
  - source_code
  - test_code
---

# Run Tests Command

## 1. DESCRIPTION

Execute build-context and run-tests stage to execute test suite, fix source code failures iteratively, and generate test execution report.

**Core features**:
- build-context → run-tests (2 stages)
- Execute all tests and analyze failures
- Iteratively fix source code (not test code) until 100% pass rate
- Generate test execution report with full traceability to STS Test Case IDs

---

## 2. STAGE FLOW

### 2.1 Stages from config.yaml

```yaml
command_stages.test.stages:
  - build-context    # produce task.md, boundary.md
  - run-tests       # execute tests, fix source, generate report
command_stages.test.rules:
  - base, source_code, test_code
```

### 2.2 Execution Sequence

1. **build-context**: Build task.md and boundary.md from prompt
2. **run-tests**: Execute test suite with specified execution mode, fix source code iteratively, generate report

**Dependencies**: run-tests requires task.md, boundary.md, all 6 specs (SRS, SDS, STS, CAS, CIS, CSS), source code, and test code

**Rules applied**: base.md, source_code.md, test_code.md from `skills/contract-coding/rules/`

**Critical**: Only modify source code when fixing failures, never test code

**Execution Mode Handling**:
- **mock**: All tests use mocked dependencies (fast, isolated)
- **real**: Integration and E2E tests use real services, requires `test.real_e2e` configuration
- **hybrid**: Unit/integration use mocks, E2E uses real services, requires `test.real_e2e` configuration

**Service Management** (for real/hybrid modes):
- Automatically start services if `test.real_e2e.services.auto_start` is true
- Perform health checks before running tests
- Cleanup services after tests if `test.real_e2e.services.shutdown_after` is true

---

## 3. SYNTAX

```bash
/test [--target=<target>] [--test-level=<level>] [--execution-mode=<mode>] [options]
```

**Prompt mode**: `run tests`, `execute tests`, `test the code`

---

## 4. PARAMETERS

| Parameter          | Type   | Default     | Description                                |
| ------------------ | ------ | ----------- | ------------------------------------------ |
| `--target`         | enum   | full        | Execution target (full, frontend, backend) |
| `--test-level`     | enum   | full        | Test level (full, unit, integration, e2e)  |
| `--execution-mode` | enum   | from_config | Test execution mode (mock, real, hybrid)   |
| `--task-id`        | string | auto        | Task identifier                            |
| `--fix-only`       | bool   | false       | Only fix existing failures                 |
| `--continue`       | bool   | false       | Continue from previous run                 |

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

### 4.2 Test-Level Parameter

**Values**:
- `full` (default): Execute all test levels enabled in config
- `unit`: Execute only unit tests (requires config.test_levels.unit != false)
- `integration`: Execute only integration tests (requires config.test_levels.integration != false)
- `e2e`: Execute only e2e tests (requires config.test_levels.e2e != false)

**Validation Rules**:
```yaml
# MUST EXECUTE: Test-Level Parameter Validation

test_level = parameters.test-level OR "full"
config_levels = config.test.levels

# Validate value
IF test_level NOT IN ["full", "unit", "integration", "e2e"]:
  ERROR "Invalid test-level parameter: '{test_level}'.
         Allowed values: full, unit, integration, e2e"

# Check config enabled status
IF test_level != "full":
  IF config_levels[test_level] == false:
    WARNING "test-level='{test_level}' but this test level is disabled in config.
             No tests will be executed.
             Please enable it in config.yaml or use a different test-level parameter."
```

**Trace ID**:
- Trace IDs are generated automatically based on project configuration
- Format variables: {prefix}, {level}, {sequence}, {feature}, {target}

### 4.3 Execution-Mode Parameter

**Values**:
- `from_config` (default): Use execution_mode from config.yaml
- `mock`: Use mocks for all tests (fast, no external dependencies)
- `real`: Use real services for integration and E2E tests (slower, requires services running)
- `hybrid`: Use mocks for unit/integration, real for E2E

**Validation Rules**:
```yaml
# MUST EXECUTE: Execution-Mode Parameter Validation

execution_mode = parameters.execution-mode OR config.test.execution_mode OR "mock"

IF execution_mode NOT IN ["mock", "real", "hybrid"]:
  ERROR "Invalid execution-mode parameter: '{execution_mode}'.
         Allowed values: mock, real, hybrid, from_config"

# Hybrid mode validation
IF execution_mode == "hybrid":
  IF config.test.real_e2e NOT EXISTS:
    ERROR "execution-mode='hybrid' requires real_e2e configuration in config.yaml"

# Real mode validation
IF execution_mode == "real":
  IF config.test.real_e2e NOT EXISTS:
    ERROR "execution-mode='real' requires real_e2e configuration in config.yaml"
```

**Examples**:
```bash
/test                                # defaults: target=full, level=full, mode=from_config
/test --target=frontend             # Only frontend tests
/test --target=backend --test-level=unit  # Only backend unit tests
/test --test-level=e2e              # Only e2e tests (if enabled in config)
/test --target=frontend --test-level=integration  # Frontend integration tests
/test --execution-mode=real         # Use real services for integration/E2E tests
/test --execution-mode=hybrid       # Use mocks for unit/integration, real for E2E
/test --test-level=e2e --execution-mode=real  # Only E2E tests with real services
```

---

## 5. PRECONDITIONS

### 5.1 Required Files

- [ ] `.claude/skills/contract-coding/config.yaml`
- [ ] `stages/build-context.md`, `stages/run-test.md`
- [ ] All 6 spec documents (SRS, SDS, STS, CAS, CIS, CSS)
- [ ] Source code files in configured source directory
- [ ] Test code files in configured tests directory
- [ ] For real/hybrid modes: `test.real_e2e` configuration in config.yaml

### 5.2 Required Permissions

- [ ] Project directory read/write
- [ ] Source code modification permission
- [ ] File creation permission (for test report)

### 5.3 Configuration

See config.yaml structure (paths: specs_dir, source_dir, tests_dir, task_dir, boundary_dir; language: specs, source, test)

**For Real/Hybrid Execution Modes**:
- `test.real_e2e.frontend`: Frontend E2E settings (framework, base_url, browser, etc.)
- `test.real_e2e.backend`: Backend service settings (base_url, health_check_path, etc.)
- `test.real_e2e.services`: Service management (auto_start, shutdown_after, docker_compose)
- `test.real_e2e.database`: Database configuration for E2E tests (optional)
- `test.real_e2e.authentication`: API authentication configuration (optional)

---

## 6. CONTRACT

### 6.1 MUST

- Execute build-context first and verify task.md and boundary.md are created
- Execute run-tests only after build-context completes successfully
- Only modify source code when fixing failures (never test code)
- Validate all source modifications against all 6 specification documents
- Validate all source modifications against all applicable rules
- Track all modified source files in boundary.md Actual Scope
- Generate test report following test_template.md structure
- Continue iterations until 100% pass rate is achieved
- Resolve all file paths from config.yaml (no hardcoding)
- For real/hybrid execution modes: respect real_e2e service management settings
- For real/hybrid execution modes: ensure services are running before tests
- For real/hybrid execution modes: cleanup services after tests if shutdown_after is enabled

### 6.2 MUST_NOT

- Skip build-context or proceed without task.md and boundary.md
- Skip run-tests stage
- Modify test code under any circumstances
- Modify test framework configuration or test setup files
- Modify specification documents
- Continue execution when stage fails
- Generate new source code or test code
- Hardcode file paths

### 6.3 Test Code Modification Rules

**Important**: Test code is immutable
- Fix source code to match test expectations, not the reverse
- Test setup errors: fix source code initialization
- Test logic errors: fix source code implementation
- Test code files in `{project.mode.single.tests.path}` MUST NEVER be modified (or frontend/backend.tests.path for separated mode)

### 6.4 Scope

**Included**: Execute build-context, run-tests (execute tests, fix source code failures, generate test report), handle iteration loop, track modifications

**Excluded**: Generate new source/test code, modify specifications, modify test code

---

## 7. OUTPUTS

### 7.1 Files Created

| Stage         | Output Path                            |
| ------------- | -------------------------------------- |
| build-context | `task/task.md`, `boundary/boundary.md` |
| run-tests     | `task/test_report-{task_id}.md`        |

### 7.2 Files Modified

| Type     | Path                   | Description                |
| -------- | ---------------------- | -------------------------- |
| source   | `src/*`                | Modified source code files |
| boundary | `boundary/boundary.md` | Updated Actual Scope       |

### 7.3 Console Output

**Success**:
```
=== Command Result: test ===
Status: SUCCESS
Stages: build-context, run-tests
Outputs: task.md, boundary.md, test_report-{task_id}.md
Test Execution: Total <total>, Passed <passed>, Failed 0, Pass Rate 100%
Modified Source Files: <count>
Duration: <duration>s
Execution Mode: <execution_mode>
Service Status: <service_status>
```

**Error**:
```
=== Command Error: test ===
Status: ERROR, Stage: <stage-id>, Error Code: ERR_XXX
Message: <error description>
Completed: 1/2 stages
```

---

## 8. ERROR HANDLING

| Error Code | Condition                        | Action                           |
| ---------- | -------------------------------- | -------------------------------- |
| `ERR_001`  | config.yaml not found            | Display error and abort          |
| `ERR_002`  | Stage file not found             | Display error and abort          |
| `ERR_003`  | build-context failed             | Display error and abort          |
| `ERR_004`  | Specification documents missing  | Display error and abort          |
| `ERR_005`  | Source code directory missing    | Display error and abort          |
| `ERR_006`  | Test directory missing           | Display error and abort          |
| `ERR_007`  | Test framework detection failed  | Show error, ask user to specify  |
| `ERR_008`  | Test execution failed            | Show error, wait for handling    |
| `ERR_009`  | Cannot fix failing test          | Report issue, suggest manual     |
| `ERR_010`  | Specification validation failed  | Show failed requirements, ask    |
| `ERR_011`  | Rule validation failed           | Show failed rules, wait for      |
| `ERR_012`  | Test report generation failed    | Show error, wait for handling    |
| `ERR_013`  | Invalid execution-mode parameter | Display error, show valid values |
| `ERR_014`  | real_e2e config missing          | Display error, suggest config    |
| `ERR_015`  | Services failed to start         | Show error, suggest manual start |
| `ERR_016`  | Services health check failed     | Show error, check service logs   |
| `ERR_017`  | Service cleanup failed           | Warning, show manual cleanup     |

**Error recovery**: Pause on error and wait for user handling

---

## 9. VALIDATION

### 9.1 Success Criteria

- [ ] All stages from config.yaml executed successfully
- [ ] task.md and boundary.md created correctly
- [ ] All tests pass (100% pass rate)
- [ ] Only source code was modified (test code unchanged)
- [ ] All modifications comply with all 6 specifications
- [ ] All modifications comply with rules
- [ ] Test report generated and follows template
- [ ] Modified files tracked in Actual Scope
- [ ] File paths match config.yaml
- [ ] For real/hybrid modes: services managed correctly
- [ ] For real/hybrid modes: service status displayed correctly

### 9.2 Quality Gates

| Gate                     | Check Method                                        | Pass Condition                     |
| ------------------------ | --------------------------------------------------- | ---------------------------------- |
| Stage sequence           | Compare with config.yaml                            | Matches exactly                    |
| build-context complete   | Check task.md, boundary.md exist                    | Files exist and format correct     |
| Test execution           | Verify tests ran and output captured                | Tests completed                    |
| Pass rate                | Calculate passed / total                            | 100%                               |
| Source-only modification | Compare modified files with test directory          | No test files modified             |
| Specification compliance | Verify changes against all 6 specs                  | All compliant                      |
| Rule compliance          | Verify changes against base, source_code, test_code | All compliant                      |
| Report structure         | Compare report with test_template.md                | Structure matches                  |
| Actual Scope updated     | Check boundary.md Actual Scope                      | All modified files listed          |
| Service management       | For real/hybrid modes, check service lifecycle      | Services started/stopped correctly |

---

## 10. NOTES

- Stages and rules defined in `config.yaml` under `command_stages.test`
- All commands execute build-context first
- Rule files location: `skills/contract-coding/rules/`
- File paths resolved from config.yaml (no hardcoding)
- Test failures fixed by modifying source code only
- Test code is immutable during this command
- All modifications must comply with all 6 specification documents
- All modifications must comply with base, source_code, and test_code rules
- Test report provides full traceability to STS Test Case IDs
- Test execution continues until 100% pass rate is achieved
- **Execution Modes**:
  - `mock`: All tests use mocked dependencies (fastest, no external dependencies)
  - `real`: Integration and E2E tests use real services (slower, requires running services)
  - `hybrid`: Unit/integration use mocks, E2E uses real services (balanced approach)
- **Service Management** (for real/hybrid modes):
  - Services auto-start if `test.real_e2e.services.auto_start` is true
  - Services auto-stop if `test.real_e2e.services.shutdown_after` is true
  - Health checks verify services are ready before tests run
  - Service status displayed in test completion summary
- **real_e2e Configuration**:
  - Frontend: framework (playwright, cypress, selenium, etc.), base_url, browser settings
  - Backend: base_url, health_check_path, connection settings
  - Services: auto_start, shutdown_after, docker_compose integration
  - Database: optional database configuration for backend E2E tests
  - Authentication: optional API authentication settings
