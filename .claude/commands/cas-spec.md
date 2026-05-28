---
id: "cas-spec"
name: "CAS Spec"
version: "2.1"
category: "direct"
aliases: ["cas", "generate-cas"]
est_execution_time: 60
depends_on:
  - "config.yaml"
stages:
  - build-context
  - generate-cas-spec
rules:
  - base
  - spec
---

# Generate CAS Specification Command

## 1. DESCRIPTION

Generate or update Coding Architecture Specification (CAS) document defining structural architecture constraints for implementation artifacts.

**Core features**:
- build-context → generate-cas-spec (2 stages)
- Extract architectural constraints from prompt or file
- Assign unique Trace IDs to all constraints
- Maintain traceability to SRS requirements and SDS design items

---

## 2. STAGE FLOW

### 2.1 Stages and Rules from Command File Meta

```yaml
stages:
  - build-context       # produce task.md, boundary.md
  - generate-cas-spec   # produce specs/cas.md
rules:
  - base, spec
```

### 2.2 Execution Sequence

1. **build-context**: Build task.md and boundary.md from prompt
2. **generate-cas-spec**: Extract constraints, assign Trace IDs, generate CAS document

**Dependencies**: generate-cas-spec requires task.md, boundary.md, STS document

**Rules applied**: base.md, spec.md from `skills/contract-coding/rules/`

---

## 3. SYNTAX

```bash
/cas-spec [arguments]
```

**Prompt mode**: `generate CAS specification`, `create coding architecture document`

---

## 4. PARAMETERS

| Parameter   | Type   | Default | Description                                 |
| ----------- | ------ | ------- | ------------------------------------------- |
| `--prompt`  | string | -       | User prompt/goal description                |
| `--file`    | string | -       | Existing CAS file to analyze/adjust         |
| `--task-id` | string | auto    | Task identifier (auto-generated if omitted) |

---

## 5. PRECONDITIONS

### 5.1 Required Files

- [ ] `.claude/skills/contract-coding/config.yaml`
- [ ] `stages/build-context.md`, `stages/generate-cas-spec.md`
- [ ] `templates/cas_template.md`
- [ ] `rules/base.md`, `rules/spec.md`

### 5.2 Required Permissions

- [ ] Project directory read/write
- [ ] File creation in specs_dir and task_dir

### 5.3 Configuration

See config.yaml structure (paths: specs_dir, task_dir, boundary_dir; language: specs)

---

## 6. CONTRACT

### 6.1 MUST

- Execute stages in order: build-context → generate-cas-spec
- Apply all rule files from command file meta
- Resolve all file paths from config.yaml (no hardcoding)
- Assign unique Trace IDs to all architectural constraints
- Maintain traceability to SRS/SDS items
- Execute stages in defined order

### 6.2 MUST_NOT

- Skip build-context or generate-cas-spec
- Continue on stage failure
- Modify upstream generated files (task.md, boundary.md)
- Define business logic or implementation details
- Hardcode file paths

### 6.3 Scope

**Included**: Execute build-context, generate-cas-spec, extract constraints, assign Trace IDs, maintain traceability

**Excluded**: Generate code, execute tests, create SRS/SDS documents

---

## 7. OUTPUTS

### 7.1 Files Created

| Stage             | Output Path                            |
| ----------------- | -------------------------------------- |
| build-context     | `task/task.md`, `boundary/boundary.md` |
| generate-cas-spec | `specs/cas.md`                         |

### 7.2 Console Output

**Success**:
```
=== Command Result: cas-spec ===
Status: SUCCESS
Stages: build-context, generate-cas-spec
Outputs: task.md, boundary.md, specs/cas.md
Trace IDs: CAS-AC-<N>, CAS-DC-<N>, CAS-TC-<N>, CAS-IC-<N>, CAS-INT-<N>
Boundary Compliance: 100%
Duration: 45s
```

**Error**:
```
=== Command Error: cas-spec ===
Status: ERROR, Stage: generate-cas-spec, Error Code: ERR_XXX
Message: <error description>
Completed: 1/2 stages
```

---

## 8. ERROR HANDLING

| Error Code | Condition                     | Action                            |
| ---------- | ----------------------------- | --------------------------------- |
| `ERR_001`  | config.yaml not found         | Display error and abort           |
| `ERR_002`  | Stage file not found          | Display error and abort           |
| `ERR_003`  | build-context failed          | Display error and abort           |
| `ERR_004`  | Template not found            | Display error and abort           |
| `ERR_005`  | Rules not found               | Display error and abort           |
| `ERR_006`  | Constraints extraction failed | Display error, wait for handling  |
| `ERR_007`  | Trace ID format violation     | Show invalid IDs, wait for fix    |
| `ERR_008`  | CAS write failed              | Display error, wait for handling  |
| `ERR_009`  | Validation failed             | Show failed items, wait for fix   |
| `ERR_010`  | SRS/SDS traceability broken   | Show unlinked items, wait for fix |

**Error recovery**: Pause on error and wait for user handling

---

## 9. VALIDATION

### 9.1 Success Criteria

- [ ] All stages from command file meta executed successfully
- [ ] Output files exist (task.md, boundary.md, cas.md)
- [ ] File paths match config.yaml
- [ ] All rule validations pass
- [ ] All architectural constraints have Trace IDs
- [ ] Traceability to SRS/SDS established

### 9.2 Quality Gates

| Gate                 | Check Method                   | Pass Condition           |
| -------------------- | ------------------------------ | ------------------------ |
| Stage sequence       | Compare with command file meta | Matches exactly          |
| Output files         | Check file existence           | All required files exist |
| Rule validation      | Verify rules applied           | All rules loaded         |
| Trace ID uniqueness  | Check for duplicates           | No duplicates            |
| Boundary compliance  | Compare with boundary.md       | 100% pass                |
| SRS/SDS traceability | Verify trace links             | 100% traceability        |

---

## 10. NOTES

- Stages and rules defined in command file meta (stages, rules fields)
- All commands execute build-context first
- Rule files location: `skills/contract-coding/rules/`
- File paths resolved from config.yaml (no hardcoding)
- Document language from `specs.language`
- Document path from `specs.path`
- Depends on upstream STS document
- Trace ID format: `CAS-<TYPE>-<ID>` (CAS-AC-001, CAS-DC-001, etc.)
- Types: AC (Architecture Constraints), DC (Design Constraints), TC (Technology Constraints), IC (Integration Constraints), INT (Interface Architecture)
