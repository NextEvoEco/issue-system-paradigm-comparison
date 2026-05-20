---
id: "test"
name: "Run Tests"
version: "1.0"
category: "execution"
aliases: ["run-tests", "execute-tests"]
est_execution_time: 180
depends_on:
  - "config.yaml"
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
2. **run-tests**: Execute test suite, fix source code iteratively, generate report

**Dependencies**: run-tests requires task.md, boundary.md, all 6 specs (SRS, SDS, STS, CAS, CIS, CSS), source code, and test code

**Rules applied**: base.md, source_code.md, test_code.md from `skills/contract-coding/rules/`

**Critical**: Only modify source code when fixing failures, never test code

---

## 3. SYNTAX

```bash
/test [arguments]
```

**Prompt mode**: `run tests`, `execute tests`, `test the code`

---

## 4. PARAMETERS

| Parameter    | Type   | Default | Description                |
| ------------ | ------ | ------- | -------------------------- |
| `--task-id`  | string | auto    | Task identifier            |
| `--fix-only` | bool   | false   | Only fix existing failures |
| `--continue` | bool   | false   | Continue from previous run |

---

## 5. PRECONDITIONS

### 5.1 Required Files

- [ ] `.claude/skills/contract-coding/config.yaml`
- [ ] `stages/build-context.md`, `stages/run-test.md`
- [ ] All 6 spec documents (SRS, SDS, STS, CAS, CIS, CSS)
- [ ] Source code files in configured source directory
- [ ] Test code files in configured tests directory

### 5.2 Required Permissions

- [ ] Project directory read/write
- [ ] Source code modification permission
- [ ] File creation permission (for test report)

### 5.3 Configuration

See config.yaml structure (paths: specs_dir, source_dir, tests_dir, task_dir, boundary_dir; language: specs, source, test)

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
- Test code files in `{project.paths.tests_dir}` MUST NEVER be modified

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

| Error Code | Condition                       | Action                          |
| ---------- | ------------------------------- | ------------------------------- |
| `ERR_001`  | config.yaml not found           | Display error and abort         |
| `ERR_002`  | Stage file not found            | Display error and abort         |
| `ERR_003`  | build-context failed            | Display error and abort         |
| `ERR_004`  | Specification documents missing | Display error and abort         |
| `ERR_005`  | Source code directory missing   | Display error and abort         |
| `ERR_006`  | Test directory missing          | Display error and abort         |
| `ERR_007`  | Test framework detection failed | Show error, ask user to specify |
| `ERR_008`  | Test execution failed           | Show error, wait for handling   |
| `ERR_009`  | Cannot fix failing test         | Report issue, suggest manual    |
| `ERR_010`  | Specification validation failed | Show failed requirements, ask   |
| `ERR_011`  | Rule validation failed          | Show failed rules, wait for     |
| `ERR_012`  | Test report generation failed   | Show error, wait for handling   |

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

### 9.2 Quality Gates

| Gate                     | Check Method                                        | Pass Condition                 |
| ------------------------ | --------------------------------------------------- | ------------------------------ |
| Stage sequence           | Compare with config.yaml                            | Matches exactly                |
| build-context complete   | Check task.md, boundary.md exist                    | Files exist and format correct |
| Test execution           | Verify tests ran and output captured                | Tests completed                |
| Pass rate                | Calculate passed / total                            | 100%                           |
| Source-only modification | Compare modified files with test directory          | No test files modified         |
| Specification compliance | Verify changes against all 6 specs                  | All compliant                  |
| Rule compliance          | Verify changes against base, source_code, test_code | All compliant                  |
| Report structure         | Compare report with test_template.md                | Structure matches              |
| Actual Scope updated     | Check boundary.md Actual Scope                      | All modified files listed      |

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
