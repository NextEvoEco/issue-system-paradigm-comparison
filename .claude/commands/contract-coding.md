---
id: "contract-coding"
name: "Contract Coding"
version: "1.0"
category: "pipeline"
aliases: ["contract", "full-pipeline", "generate-all", "run-full-pipeline"]
est_execution_time: 900
depends_on:
  - "config.yaml"
---

# Contract Coding

## 1. DESCRIPTION

Execute complete Contract-Driven Development pipeline: generate all specifications (SRS, SDS, STS, CAS, CIS, CSS), produce test code, generate source code, run tests, and generate test report.

**Core features**:
- build-context → [6 spec stages] → [2 code stages] → run-tests (10 stages total)
- Test-first approach: test code before source code
- Fix source code issues when tests fail (up to max-fixes limit)
- Generate comprehensive test report with coverage metrics

---

## 2. STAGE FLOW

### 2.1 Stages from config.yaml

```yaml
command_stages.contract-coding.stages:
  - build-context          # produce task.md, boundary.md
  - generate-srs-spec      # produce specs/srs.md
  - generate-sds-spec      # produce specs/sds.md
  - generate-sts-spec      # produce specs/sts.md
  - generate-cas-spec      # produce specs/cas.md
  - generate-cis-spec      # produce specs/cis.md
  - generate-css-spec      # produce specs/css.md
  - generate-test-code     # produce tests/
  - generate-source-code   # produce src/
  - run-tests              # execute tests, fix issues, generate report
command_stages.contract-coding.rules:
  - base, spec, test_code, source_code
```

### 2.2 Execution Sequence

1. **build-context**: Build task.md and boundary.md from prompt
2. **Spec generation** (6 stages): SRS → SDS → STS → CAS → CIS → CSS
3. **Code generation** (2 stages): Test code → Source code (TDD order)
4. **Test execution**: Run tests, fix source code issues, generate report

**Dependencies**: Each stage requires output from previous stage(s)

**Rules applied**: base.md, spec.md, test_code.md, source_code.md from `skills/contract-coding/rules/`

---

## 3. SYNTAX

```bash
/contract-coding [arguments]
```

**Prompt mode**: `generate contract coding`, `run full pipeline`, `produce all artifacts`

**File input**: `/contract-coding --requirement <file-path>`

**Spec input** (skip spec generation): `/contract-coding --spec-dir <directory>`

---

## 4. PARAMETERS

| Parameter          | Type   | Default | Description                                               |
| ------------------ | ------ | ------- | --------------------------------------------------------- |
| `--requirement`    | string | -       | Requirement description file path or direct input         |
| `--spec-dir`       | string | auto    | Spec directory to skip spec generation                    |
| `--language`       | enum   | `en`    | Spec document language (en, zh-TW, zh-CN)                 |
| `--code-lang`      | enum   | auto    | Programming language (typescript, javascript, python, go) |
| `--test-framework` | enum   | auto    | Test framework (jest, pytest, go-test, auto)              |
| `--max-fixes`      | number | 3       | Maximum iterations for fixing source code issues          |

---

## 5. PRECONDITIONS

### 5.1 Required Files

- [ ] `.claude/skills/contract-coding/config.yaml`
- [ ] `stages/build-context.md` and 9 generation stage files
- [ ] `rules/{base,spec,test_code,source_code}.md`

### 5.2 Required Permissions

- [ ] Project directory read/write
- [ ] specs/, src/, tests/, task/, boundary/ directory creation
- [ ] Execute test commands

### 5.3 Configuration

See config.yaml structure (paths: specs_dir, source_dir, tests_dir; language: specs, source, test)

---

## 6. CONTRACT

### 6.1 MUST

- Execute all 10 stages in order defined in config.yaml
- Apply all rule files from config.yaml
- Resolve all file paths from config.yaml (no hardcoding)
- Generate test code before source code (test-first)
- Execute tests after source code generation
- Fix source code issues when tests fail (up to max-fixes)
- Generate test report after test execution

### 6.2 MUST_NOT

- Skip any stage (unless --spec-dir provided for spec stages)
- Continue on stage failure
- Modify upstream generated files
- Hardcode file paths
- Generate source code before test code
- Skip fixing test failures

### 6.3 Scope

**Included**: Execute all 10 stages, generate all artifacts, fix source code issues, generate test report

**Excluded**: Code refactoring (use refactor command), deploy code, manual testing

---

## 7. OUTPUTS

### 7.1 Files Created

| Type              | Output Path                          |
| ----------------- | ------------------------------------ |
| Task document     | `task/task.md`                       |
| Boundary document | `boundary/boundary.md`               |
| Spec documents    | `specs/{srs,sds,sts,cas,cis,css}.md` |
| Test files        | `tests/**/*.test.{ext}`              |
| Source files      | `src/**/*.{ext}`                     |
| Test report       | `task/test_report-{task_id}.md`      |

### 7.2 Console Output

**Success**:
```
=== Command Result: contract-coding ===
Status: SUCCESS
Stages: build-context + 9 execution stages
Outputs: task.md, boundary.md, 6 specs, tests/, src/, test_report-*.md
Test Results: 85 tests, 82 passed, 87% coverage, 2 fix iterations
Duration: 847s
```

**Error**:
```
=== Command Error: contract-coding ===
Status: ERROR, Stage: <stage-id>, Error Code: ERR_XXX
Message: <error description>
Completed: <N>/10 stages
```

---

## 8. ERROR HANDLING

| Error Code     | Condition                                 | Action                                           |
| -------------- | ----------------------------------------- | ------------------------------------------------ |
| `ERR_001`      | config.yaml not found                     | Display error and abort                          |
| `ERR_002~003`  | Stage file missing / build-context failed | Display error and abort                          |
| `ERR_SRS_001`  | SRS generation failed                     | Display error, wait for handling                 |
| `ERR_SDS_001`  | SDS generation failed (depends SRS)       | Display error, abort                             |
| `ERR_STS_001`  | STS generation failed (depends SDS)       | Display error, abort                             |
| `ERR_CAS_001`  | CAS generation failed (depends STS)       | Display error, abort                             |
| `ERR_CIS_001`  | CIS generation failed (depends CAS)       | Display error, abort                             |
| `ERR_CSS_001`  | CSS generation failed (depends CIS)       | Display error, abort                             |
| `ERR_TEST_001` | Test code generation failed               | Display error, abort                             |
| `ERR_SRC_001`  | Source code generation failed             | Display error, abort                             |
| `ERR_RUN_001`  | Test execution failed                     | Fix source code (up to max-fixes), abort if fail |
| `ERR_006~011`  | Other errors                              | Display error, wait or abort as appropriate      |

**Error recovery**: Pause on error and wait for user handling

---

## 9. VALIDATION

### 9.1 Success Criteria

- [ ] All 10 stages from config.yaml executed successfully
- [ ] All output files exist (task.md, boundary.md, 6 specs, tests/, src/, test report)
- [ ] File paths match config.yaml
- [ ] All rule validations pass
- [ ] Test code generated before source code
- [ ] All tests pass or documented in test report
- [ ] Test report contains execution results and coverage

### 9.2 Quality Gates

| Gate                 | Check Method             | Pass Condition               |
| -------------------- | ------------------------ | ---------------------------- |
| Stage sequence       | Compare with config.yaml | Matches exactly              |
| Output files         | Check file existence     | All required files exist     |
| Rule validation      | Verify rules applied     | All 4 rules loaded           |
| Test-first order     | Check timestamps         | Tests before source          |
| Test execution       | Review test report       | All tests pass or documented |
| Boundary compliance  | Compare with boundary.md | 100% pass                    |
| Trace ID consistency | Verify all artifacts     | Trace IDs correctly linked   |

---

## 10. NOTES

- Stages and rules defined in `config.yaml` under `command_stages.contract-coding`
- All commands execute build-context first
- Rule files location: `skills/contract-coding/rules/`
- File paths resolved from config.yaml (no hardcoding)
- Spec documents: SRS (requirements), SDS (design), STS (test strategy), CAS (compliance), CIS (implementation), CSS (style)
- Supported languages: en, zh-TW, zh-CN (specs); typescript, javascript, python, go (code)
- Test framework auto-detection: typescript/javascript → jest, python → pytest, go → go test
- Test report: `test_report-{task_id}.md`
- Source code fixing: up to `--max-fixes` iterations (default: 3)
- If --spec-dir provided, skip spec generation and proceed to code generation
- For partial pipelines, use spec-pipeline or code-pipeline commands
