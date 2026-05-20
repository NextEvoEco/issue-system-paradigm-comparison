---
id: "srs-spec"
name: "SRS Spec"
version: "1.0"
category: "direct"
aliases: ["srs", "generate-srs", "software-requirements"]
est_execution_time: 120
depends_on:
  - "config.yaml"
---

# Generate SRS Specification Command

## 1. DESCRIPTION

Execute build-context and generate-srs-spec stages to produce or update Software Requirements Specification (SRS) based on user prompt or file.

**Core features**:
- build-context → generate-srs-spec (2 stages)
- Extract requirements from prompt or file
- Assign unique Trace IDs (FR-*, NFR-*, CON-*)
- Support multiple languages (en, zh-TW, zh-CN)

---

## 2. STAGE FLOW

### 2.1 Stages from config.yaml

```yaml
command_stages.srs-spec.stages:
  - build-context       # produce task.md, boundary.md
  - generate-srs-spec   # produce specs/srs.md
command_stages.srs-spec.rules:
  - base, spec
```

### 2.2 Execution Sequence

1. **build-context**: Build task.md and boundary.md from prompt
2. **generate-srs-spec**: Extract requirements, assign Trace IDs, generate SRS document

**Dependencies**: generate-srs-spec requires task.md and boundary.md from build-context

**Rules applied**: base.md, spec.md from `skills/contract-coding/rules/`

---

## 3. SYNTAX

```bash
/srs-spec [arguments]
```

**Examples**:
```bash
/srs-spec --prompt "Add user authentication with OAuth2"
/srs-spec --file "existing_srs.md" --prompt "Add API rate limiting"
/srs-spec --language zh-TW
```

---

## 4. PARAMETERS

| Parameter    | Type   | Default | Description                     |
| ------------ | ------ | ------- | ------------------------------- |
| `--prompt`   | string | -       | User goal/description           |
| `--file`     | string | -       | Existing SRS to analyze/update  |
| `--language` | enum   | `en`    | SRS language (en, zh-TW, zh-CN) |
| `--output`   | string | auto    | Output dir (overrides config)   |

**Note**: If both `--prompt` and `--file` provided, analyze file and apply modifications from prompt.

---

## 5. PRECONDITIONS

### 5.1 Required Files

- [ ] `.claude/skills/contract-coding/config.yaml`
- [ ] `stages/build-context.md`, `stages/generate-srs-spec.md`
- [ ] `templates/srs_template.md`
- [ ] `rules/base.md`, `rules/spec.md`

### 5.2 Required Permissions

- [ ] Project directory read/write
- [ ] File creation in specs_dir and task_dir

### 5.3 Configuration

See config.yaml structure (paths: specs_dir, task_dir, boundary_dir; language: specs)

---

## 6. CONTRACT

### 6.1 MUST

- Execute stages in order: build-context → generate-srs-spec
- Apply all rule files from config.yaml
- Resolve all file paths from config.yaml (no hardcoding)
- Assign unique Trace IDs to all requirements
- Update boundary.md Actual Scope after generation

### 6.2 MUST_NOT

- Skip build-context or generate-srs-spec
- Continue on stage failure
- Modify upstream generated files (task.md, boundary.md structure)
- Generate other spec types (SDS, STS, etc.)
- Hardcode file paths

### 6.3 Scope

**Included**: Execute build-context, generate-srs-spec, extract requirements, assign Trace IDs, maintain traceability

**Excluded**: Generate other spec types, generate code, execute tests

---

## 7. OUTPUTS

### 7.1 Files Created

| Stage             | Output Path                                      |
| ----------------- | ------------------------------------------------ |
| build-context     | `task/task.md`, `boundary/boundary.md`           |
| generate-srs-spec | `specs/srs.md`, `boundary/boundary.md` (updated) |

### 7.2 Console Output

**Success**:
```
=== Command Result: srs-spec ===
Status: SUCCESS
Stages: build-context, generate-srs-spec
Outputs: task.md, boundary.md, specs/srs.md
Trace IDs: FR-*, NFR-*, CON-*
Compliance: <passed>/<total>
Duration: 115s
```

**Error**:
```
=== Command Error: srs-spec ===
Status: ERROR, Stage: <stage-id>, Error Code: ERR_XXX
Message: <error description>
Completed: <N>/2 stages
```

---

## 8. ERROR HANDLING

| Error Code | Condition                   | Action                           |
| ---------- | --------------------------- | -------------------------------- |
| `ERR_001`  | config.yaml not found       | Display error and abort          |
| `ERR_002`  | Stage/rule/template missing | Display missing file and abort   |
| `ERR_003`  | build-context failed        | Display error and abort          |
| `ERR_004`  | generate-srs-spec failed    | Display error, wait for handling |
| `ERR_005`  | Trace ID format violation   | Show invalid IDs, wait for fix   |
| `ERR_006`  | Boundary rule violation     | Show violation, wait for fix     |
| `ERR_007`  | Language/config mismatch    | Show diff, wait for confirmation |

**Error recovery**: Pause on error and wait for user handling

---

## 9. VALIDATION

### 9.1 Success Criteria

- [ ] All stages from config.yaml executed successfully
- [ ] Output files exist (task.md, boundary.md, srs.md)
- [ ] File paths match config.yaml
- [ ] All rule validations pass
- [ ] All Trace IDs unique and correctly formatted
- [ ] boundary.md Actual Scope updated

### 9.2 Quality Gates

| Gate                | Check Method             | Pass Condition           |
| ------------------- | ------------------------ | ------------------------ |
| Stage sequence      | Compare with config.yaml | Matches exactly          |
| Output files        | Check file existence     | All required files exist |
| Rule validation     | Verify rules applied     | All rules loaded         |
| Trace ID format     | Validate against pattern | All IDs valid and unique |
| Boundary compliance | Compare with boundary.md | 100% pass                |

---

## 10. NOTES

- Stages and rules defined in `config.yaml` under `command_stages.srs-spec`
- All commands execute build-context first
- Rule files location: `skills/contract-coding/rules/`
- File paths resolved from config.yaml (no hardcoding)
- Document language from `project.language.specs`
- Document path from `project.paths.specs_dir`
- Trace ID format: `<TYPE>-<MODULE>-<NNN>` (FR-AUTH-001, NFR-PERF-001, CON-SEC-001)
- Types: FR (Functional Requirements), NFR (Non-Functional Requirements), CON (Constraints)
- Supports new SRS generation and existing SRS updates (via `--file` + `--prompt`)
