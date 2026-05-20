---
id: "code-pipeline"
name: "Code Pipeline"
version: "1.0"
category: "pipeline"
aliases: ["code", "generate-code", "run-code-pipeline"]
est_execution_time: 600
depends_on:
  - "config.yaml"
stages:
  - build-context
  - generate-test-code
  - generate-source-code
  - run-tests
rules:
  - base
  - test_code
  - source_code
---

# Code Pipeline

## 1. DESCRIPTION

Execute test-first code generation pipeline: produce test code, source code, run tests, and generate test report from specification documents (SRS, SDS, STS, CAS, CIS, CSS).

**Core features**:
- Build context → generate test code → generate source code → run tests
- Test-first approach: tests generated before implementation
- Comprehensive test report with execution results and coverage

---

## 2. STAGE FLOW

**Stages from Command Frontmatter**:
```
build-context → generate-test-code → generate-source-code → run-tests
```

**Dependencies**:
- generate-test-code: requires STS, CIS
- generate-source-code: requires tests + SDS, CAS, CSS
- run-tests: requires test code + source code

**Rules applied**: base.md, test_code.md, source_code.md (from `skills/contract-coding/rules/`)

---

## 3. SYNTAX

```bash
/code-pipeline [arguments]
```

**Prompt mode**: `generate code pipeline`, `code pipeline`, `produce code and tests`
**Spec input**: `/code-pipeline --spec-dir <directory>`

---

## 4. PARAMETERS

| Parameter          | Type   | Default | Description                                       |
| ------------------ | ------ | ------- | ------------------------------------------------- |
| `--spec-dir`       | string | auto    | Spec directory (default: `specs_dir` from config) |
| `--test-framework` | enum   | auto    | Test framework (jest, pytest, go-test, auto)      |

---

## 5. PRECONDITIONS

**Required files**:
- Config: `.claude/skills/contract-coding/config.yaml`
- Stages: `stages/{build-context,generate-test-code,generate-source-code,run-tests}.md`
- Rules: `rules/{base,test_code,source_code}.md`
- Specs: `specs/{srs,sds,sts,cas,cis,css}.md`

**Required permissions**:
- Project directory read/write
- Create src/, tests/, task/, boundary/ directories
- Execute test commands

**Config**: `.claude/skills/contract-coding/config.yaml`

---

## 6. CONTRACT

**MUST**:
- Execute stages in order: build-context → generate-test-code → generate-source-code → run-tests
- Test-first: test code before source code
- Apply all rules from config.yaml
- Resolve all file paths from config.yaml (no hardcoding)
- Generate test report after execution

**MUST_NOT**:
- Skip build-context or any execution stage
- Continue on failed stage
- Modify specification documents
- Generate source code before test code

**Scope**:
- Included: generate test code, source code, run tests, generate report
- Excluded: modify specs, refactor code (use refactor command)

---

## 7. OUTPUTS

**Files created**:
- `task/task.md` - Task definition and execution summary
- `boundary/boundary.md` - Boundary conditions
- `tests/**/*.test.{ext}` - Test files (ext based on language)
- `src/**/*.{ext}` - Source code files
- `test_report-{task_id}.md` - Test execution report

**Success output**:
```
=== Command Result: code-pipeline ===
Status: SUCCESS
Stages: build-context, generate-test-code, generate-source-code, run-tests
Outputs: task.md, boundary.md, tests/ (15 files), src/ (20 files), test_report-*.md
Test Results: 85 tests, 82 passed, 3 failed, 87% coverage
Duration: 542s
```

**Error output**:
```
=== Command Error: code-pipeline ===
Status: ERROR
Stage: generate-source-code
Error Code: ERR_SRC_001
Message: Test code not found or invalid
Completed: 2/4 stages
```

---

## 8. ERROR HANDLING

| Error Code   | Condition                | Action            |
| ------------ | ------------------------ | ----------------- |
| `ERR_001`    | config.yaml not found    | Display and abort |
| `ERR_002`    | Stage file not found     | Display and abort |
| `ERR_003`    | build-context failed     | Display and abort |
| `ERR_TEST_*` | Test generation failed   | Display and abort |
| `ERR_SRC_*`  | Source generation failed | Display and abort |
| `ERR_RUN_*`  | Test execution failed    | Display and abort |
| `ERR_006`    | Stage execution failed   | Wait for handling |

**Error recovery**: Pause on error and wait for user handling

---

## 9. VALIDATION

**Success criteria**:
- [ ] All 4 stages executed successfully
- [ ] All output files exist and parseable
- [ ] Test code generated before source code
- [ ] All rule validations pass
- [ ] Test execution documented in report

**Quality gates**:
| Gate             | Check                | Pass                      |
| ---------------- | -------------------- | ------------------------- |
| Config exists    | Check config.yaml    | Valid YAML                |
| Stage sequence   | Compare with config  | Exact match               |
| Spec documents   | Check specs/         | All 6 specs exist         |
| Output files     | Check outputs        | Files exist and parseable |
| Test-first order | Compare timestamps   | Tests before source       |
| Rule compliance  | Verify rules applied | All rules satisfied       |

---

## 10. NOTES

- Stages defined in `config.yaml` under `command_stages.code-pipeline.stages`
- All commands execute build-context first
- Config: `.claude/skills/contract-coding/config.yaml`
- File paths resolved from config.yaml, no hardcoding
- Rule path: `skills/contract-coding/rules/`
- Test report format: `test_report-{task_id}.md`
- Supported languages: typescript, javascript, python, go
- Test framework auto-detection: typescript/javascript → jest, python → pytest, go → go test
- Specs required: SRS, SDS, STS, CAS, CIS, CSS
- For code modification after generation, use `refactor` command
