---
id: "sds-spec"
name: "SDS Spec"
version: "1.0"
category: "direct"
aliases: ["sds", "generate-sds", "design-spec"]
est_execution_time: 120
depends_on:
  - "config.yaml"
---

# Generate SDS Specification Command

## 1. DESCRIPTION

Generate Software Design Specification (SDS) based on user prompt or specified file, executing build-context and SDS generation stages.

**Core features**:
- build-context → generate-sds-spec (2 stages)
- Define system architecture, components, interfaces, and design decisions
- Maintain traceability to SRS requirements
- Support new SDS generation and existing SDS adjustment

---

## 2. STAGE FLOW

### 2.1 Stages from config.yaml

```yaml
command_stages.sds-spec.stages:
  - build-context       # produce task.md, boundary.md
  - generate-sds-spec   # produce specs/sds.md
command_stages.sds-spec.rules:
  - base, spec
```

### 2.2 Execution Sequence

1. **build-context**: Build task.md and boundary.md from prompt
2. **generate-sds-spec**: Generate SDS with SRS as input

**Dependencies**: generate-sds-spec requires task.md, boundary.md, and SRS document

**Rules applied**: base.md, spec.md from `skills/contract-coding/rules/`

---

## 3. SYNTAX

```bash
/sds-spec [arguments]
```

**Prompt mode**: `generate design specification`, `create SDS document`, `design spec for my feature`

---

## 4. PARAMETERS

| Parameter    | Type   | Default | Description                  |
| ------------ | ------ | ------- | ---------------------------- |
| `--file`     | string | -       | Existing SDS file to analyze |
| `--prompt`   | string | -       | Design goal description      |
| `--language` | enum   | config  | SDS document language        |
| `--output`   | string | auto    | Output directory             |

---

## 5. PRECONDITIONS

### 5.1 Required Files

- [ ] `.claude/skills/contract-coding/config.yaml`
- [ ] `stages/build-context.md`, `stages/generate-sds-spec.md`
- [ ] `templates/sds_template.md`
- [ ] `rules/base.md`, `rules/spec.md`
- [ ] `specs/srs.md` (upstream SRS document)

### 5.2 Required Permissions

- [ ] Project directory read/write
- [ ] File creation permission

### 5.3 Configuration

See config.yaml structure (paths: specs_dir, task_dir, boundary_dir; language: specs)

---

## 6. CONTRACT

### 6.1 MUST

- Execute stages in order: build-context → generate-sds-spec
- Apply all rule files from config.yaml
- Resolve all file paths from config.yaml (no hardcoding)
- Maintain traceability to SRS requirements
- Execute stages in defined order

### 6.2 MUST_NOT

- Skip build-context or generate-sds-spec
- Continue on stage failure
- Modify upstream generated files
- Generate SDS without SRS input
- Hardcode file paths

### 6.3 Scope

**Included**: Execute build-context, generate-sds-spec, apply rules, handle design requirements

**Excluded**: Generate SRS, generate code, execute tests

---

## 7. OUTPUTS

### 7.1 Files Created

| Stage             | Output Path                            |
| ----------------- | -------------------------------------- |
| build-context     | `task/task.md`, `boundary/boundary.md` |
| generate-sds-spec | `specs/sds.md`                         |

### 7.2 Console Output

**Success**:
```
=== Command Result: sds-spec ===
Status: SUCCESS
Stages: build-context, generate-sds-spec
Outputs: task.md, boundary.md, specs/sds.md
Trace IDs: SDS-OVW-*, SDS-DES-*, SDS-INT-*, SDS-XCUT-*, SDS-ERR-*, SDS-OPS-*
Duration: 90s
```

**Error**:
```
=== Command Error: sds-spec ===
Status: ERROR, Stage: <stage-id>, Error Code: ERR_XXX
Message: <error description>
Completed: <N>/2 stages
```

---

## 8. ERROR HANDLING

| Error Code | Condition                 | Action                            |
| ---------- | ------------------------- | --------------------------------- |
| `ERR_001`  | config.yaml not found     | Display error and abort           |
| `ERR_002`  | Stage file not found      | Display error and abort           |
| `ERR_003`  | build-context failed      | Display error and abort           |
| `ERR_004`  | Rule file not found       | Display error and abort           |
| `ERR_005`  | SRS not found             | Display error and abort           |
| `ERR_006`  | SDS template not found    | Display error and abort           |
| `ERR_007`  | Stage execution failed    | Display error, wait for handling  |
| `ERR_008`  | Rule application failed   | Display error, wait for handling  |
| `ERR_009`  | Trace ID format violation | Show invalid IDs, wait for fix    |
| `ERR_010`  | SRS traceability broken   | Show unlinked items, wait for fix |

**Error recovery**: Pause on error and wait for user handling

---

## 9. VALIDATION

### 9.1 Success Criteria

- [ ] All stages from config.yaml executed successfully
- [ ] Output files exist (task.md, boundary.md, sds.md)
- [ ] File paths match config.yaml
- [ ] All rule validations pass
- [ ] SDS maintains traceability to SRS

### 9.2 Quality Gates

| Gate                | Check Method             | Pass Condition           |
| ------------------- | ------------------------ | ------------------------ |
| Stage sequence      | Compare with config.yaml | Matches exactly          |
| Output files        | Check file existence     | All required files exist |
| Rule validation     | Verify rules applied     | All rules loaded         |
| SDS output          | Parse specs/sds.md       | No syntax errors         |
| Boundary compliance | Compare with boundary.md | 100% pass                |
| SRS traceability    | Verify SDS to SRS links  | 100% traceability        |

---

## 10. NOTES

- Stages and rules defined in `config.yaml` under `command_stages.sds-spec`
- All commands execute build-context first
- Rule files location: `skills/contract-coding/rules/`
- File paths resolved from config.yaml (no hardcoding)
- Document language from `project.language.specs`
- Document path from `project.paths.specs_dir`
- Requires upstream SRS document for traceability
- Trace ID types: SDS-OVW (Overview), SDS-DES (Design Components), SDS-INT (Interfaces), SDS-XCUT (Cross-Cutting), SDS-ERR (Error Handling), SDS-OPS (Operations)
- Supports new SDS generation and existing SDS adjustment
