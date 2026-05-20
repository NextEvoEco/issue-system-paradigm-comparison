---
id: "sts-spec"
name: "STS Spec"
version: "1.0"
category: "direct"
aliases: ["sts", "generate-sts", "software-test"]
est_execution_time: 180
depends_on:
  - "config.yaml"
---

# Generate STS Specification Command

## 1. DESCRIPTION

Execute build-context and generate-sts-spec stages to produce or update Software Test Specification (STS) based on user prompt or file.

**Core features**:
- build-context → generate-sts-spec (2 stages)
- Extract test scenarios for three test types: Unit, Integration, E2E
- Assign unique test Trace IDs (STS-TC-UNIT-*, STS-TC-INT-*, STS-TC-E2E-*)
- Maintain traceability to SDS design items
- Support multiple languages (en, zh-TW, zh-CN)

**Test Types Covered**:
- **Unit Tests**: Verify individual functions and methods in isolation
- **Integration Tests**: Verify component interactions and data flow
- **End-to-End Tests**: Verify complete user workflows through UI

---

## 2. STAGE FLOW

### 2.1 Stages from config.yaml

```yaml
command_stages.sts-spec.stages:
  - build-context       # produce task.md, boundary.md
  - generate-sts-spec   # produce specs/sts.md
command_stages.sts-spec.rules:
  - base, spec
```

### 2.2 Execution Sequence

1. **build-context**: Build task.md and boundary.md from prompt
2. **generate-sts-spec**: Extract test scenarios, assign test Trace IDs, generate STS document

**Dependencies**: generate-sts-spec requires task.md, boundary.md, and SDS document

**Rules applied**: base.md, spec.md from `skills/contract-coding/rules/`

---

## 3. SYNTAX

```bash
/sts-spec [arguments]
```

**Examples**:
```bash
/sts-spec --prompt "Add integration tests for user authentication"
/sts-spec --file "existing_sts.md" --prompt "Add performance tests"
/sts-spec --language zh-TW
```

---

## 4. PARAMETERS

| Parameter    | Type   | Default | Description                     |
| ------------ | ------ | ------- | ------------------------------- |
| `--prompt`   | string | -       | User goal/description           |
| `--file`     | string | -       | Existing STS to analyze/update  |
| `--language` | enum   | `en`    | STS language (en, zh-TW, zh-CN) |
| `--output`   | string | auto    | Output dir (overrides config)   |

**Note**: If both `--prompt` and `--file` provided, analyze file and apply modifications from prompt.

---

## 5. PRECONDITIONS

### 5.1 Required Files

- [ ] `.claude/skills/contract-coding/config.yaml`
- [ ] `stages/build-context.md`, `stages/generate-sts-spec.md`
- [ ] `templates/sts_template.md`
- [ ] `rules/base.md`, `rules/spec.md`
- [ ] `specs/sds.md` (upstream SDS document)

### 5.2 Required Permissions

- [ ] Project directory read/write
- [ ] File creation in specs_dir and task_dir

### 5.3 Configuration

See config.yaml structure (paths: specs_dir, task_dir, boundary_dir; language: specs)

---

## 6. CONTRACT

### 6.1 MUST

- Execute stages in order: build-context → generate-sts-spec
- Apply all rule files from config.yaml
- Resolve all file paths from config.yaml (no hardcoding)
- Assign unique test Trace IDs to all test items
- Update boundary.md Actual Scope after generation
- Maintain traceability to SDS design items
- Execute stages in defined order

### 6.2 MUST_NOT

- Skip build-context or generate-sts-spec
- Continue on stage failure
- Modify upstream generated files (task.md, boundary.md structure, sds.md)
- Generate other spec types or test code
- Hardcode file paths

### 6.3 Scope

**Included**: Execute build-context, generate-sts-spec, extract test scenarios, assign test Trace IDs, maintain SDS traceability

**Excluded**: Generate other spec types, generate test code, execute tests, modify upstream SDS

---

## 7. OUTPUTS

### 7.1 Files Created

| Stage             | Output Path                                      |
| ----------------- | ------------------------------------------------ |
| build-context     | `task/task.md`, `boundary/boundary.md`           |
| generate-sts-spec | `specs/sts.md`, `boundary/boundary.md` (updated) |

### 7.2 Console Output

**Success**:
```
=== Command Result: sts-spec ===
Status: SUCCESS
Stages: build-context, generate-sts-spec
Outputs: task.md, boundary.md, specs/sts.md
Trace IDs: STS-TC-UNIT-<count>, STS-TC-INT-<count>, STS-TC-E2E-<count>
Compliance: <passed>/<total>
Duration: 175s
```

**Error**:
```
=== Command Error: sts-spec ===
Status: ERROR, Stage: <stage-id>, Error Code: ERR_XXX
Message: <error description>
Completed: <N>/2 stages
```

---

## 8. ERROR HANDLING

| Error Code | Condition                   | Action                            |
| ---------- | --------------------------- | --------------------------------- |
| `ERR_001`  | config.yaml not found       | Display error and abort           |
| `ERR_002`  | Stage/rule/template missing | Display missing file and abort    |
| `ERR_003`  | build-context failed        | Display error and abort           |
| `ERR_004`  | SDS not found               | Display error and abort           |
| `ERR_005`  | generate-sts-spec failed    | Display error, wait for handling  |
| `ERR_006`  | Trace ID format violation   | Show invalid IDs, wait for fix    |
| `ERR_007`  | Boundary rule violation     | Show violation, wait for fix      |
| `ERR_008`  | SDS traceability broken     | Show unlinked items, wait for fix |
| `ERR_009`  | Language/config mismatch    | Show diff, wait for confirmation  |

**Error recovery**: Pause on error and wait for user handling

---

## 9. VALIDATION

### 9.1 Success Criteria

- [ ] All stages from config.yaml executed successfully
- [ ] Output files exist (task.md, boundary.md, sts.md)
- [ ] File paths match config.yaml
- [ ] All rule validations pass
- [ ] All test Trace IDs unique and correctly formatted
- [ ] boundary.md Actual Scope updated
- [ ] All test items trace to SDS design items

### 9.2 Quality Gates

| Gate                 | Check Method             | Pass Condition           |
| -------------------- | ------------------------ | ------------------------ |
| Stage sequence       | Compare with config.yaml | Matches exactly          |
| Output files         | Check file existence     | All required files exist |
| Rule validation      | Verify rules applied     | All rules loaded         |
| Test Trace ID format | Validate against pattern | All IDs valid and unique |
| Boundary compliance  | Compare with boundary.md | 100% pass                |
| SDS traceability     | Verify STS to SDS links  | 100% traceability        |

---

## 10. NOTES

- Stages and rules defined in `config.yaml` under `command_stages.sts-spec`
- All commands execute build-context first
- Rule files location: `skills/contract-coding/rules/`
- File paths resolved from config.yaml (no hardcoding)
- Document language from `project.language.specs`
- Document path from `project.paths.specs_dir`
- Requires upstream SDS document for traceability
- Trace ID format: `STS-TC-<LAYER>-<ID>` where LAYER is UNIT, INT, or E2E
  - Unit Test: STS-TC-UNIT-001 (tests individual functions)
  - Integration Test: STS-TC-INT-001 (tests component interactions)
  - E2E Test: STS-TC-E2E-001 (tests complete user workflows)
- Supports new STS generation and existing STS updates (via `--file` + `--prompt`)
- Does not generate test code or execute tests (separate commands available)
