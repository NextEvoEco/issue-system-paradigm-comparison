---
id: "cis-spec"
name: "CIS Spec"
version: "1.0"
category: "direct"
aliases: ["cis", "generate-cis", "conceptual-implementation"]
est_execution_time: 120
depends_on:
  - "config.yaml"
---

# Generate CIS Specification Command

## 1. DESCRIPTION

Execute build-context and generate-cis-spec stages to produce or update Conceptual Implementation Specification (CIS) based on user prompt or file.

**Core features**:
- build-context → generate-cis-spec (2 stages)
- Extract conceptual decisions from prompt or file
- Assign unique decision IDs (DC-*)
- Support multiple languages (en, zh-TW, zh-CN)
- Define declarative decision structures (not execution flow)

---

## 2. STAGE FLOW

### 2.1 Stages from config.yaml

```yaml
command_stages.cis-spec.stages:
  - build-context       # produce task.md, boundary.md
  - generate-cis-spec   # produce specs/cis.md
command_stages.cis-spec.rules:
  - base, spec
```

### 2.2 Execution Sequence

1. **build-context**: Build task.md and boundary.md from prompt
2. **generate-cis-spec**: Extract decisions, assign decision IDs, generate CIS document

**Dependencies**: generate-cis-spec requires task.md, boundary.md, CAS document

**Rules applied**: base.md, spec.md from `skills/contract-coding/rules/`

---

## 3. SYNTAX

```bash
/cis-spec [arguments]
```

**Examples**:
```bash
/cis-spec --prompt "Define authentication conceptual model"
/cis-spec --file "existing_cis.md" --prompt "Add error handling"
/cis-spec --language zh-TW
```

---

## 4. PARAMETERS

| Parameter    | Type   | Default | Description                     |
| ------------ | ------ | ------- | ------------------------------- |
| `--prompt`   | string | -       | User goal/description           |
| `--file`     | string | -       | Existing CIS to analyze/update  |
| `--language` | enum   | `en`    | CIS language (en, zh-TW, zh-CN) |
| `--output`   | string | auto    | Output dir (overrides config)   |

**Note**: If both `--prompt` and `--file` provided, analyze file and apply modifications from prompt.

---

## 5. PRECONDITIONS

### 5.1 Required Files

- [ ] `.claude/skills/contract-coding/config.yaml`
- [ ] `stages/build-context.md`, `stages/generate-cis-spec.md`
- [ ] `templates/cis_template.md`
- [ ] `rules/base.md`, `rules/spec.md`

### 5.2 Required Permissions

- [ ] Project directory read/write
- [ ] File creation in specs_dir and task_dir

### 5.3 Configuration

See config.yaml structure (paths: specs_dir, task_dir, boundary_dir; language: specs)

---

## 6. CONTRACT

### 6.1 MUST

- Execute stages in order: build-context → generate-cis-spec
- Apply all rule files from config.yaml
- Resolve all file paths from config.yaml (no hardcoding)
- Assign unique decision IDs to all conceptual decisions
- Update boundary.md Actual Scope after generation
- Ensure all decisions are declarative, not procedural
- Execute stages in defined order

### 6.2 MUST_NOT

- Skip build-context or generate-cis-spec
- Continue on stage failure
- Modify upstream generated files (task.md, boundary.md structure)
- Define execution flow, algorithms, or implementation details
- Hardcode file paths

### 6.3 Scope

**Included**: Execute build-context, generate-cis-spec, extract decisions, assign decision IDs, maintain traceability

**Excluded**: Generate code, execute tests, define execution flow, specify implementation details

---

## 7. OUTPUTS

### 7.1 Files Created

| Stage             | Output Path                                      |
| ----------------- | ------------------------------------------------ |
| build-context     | `task/task.md`, `boundary/boundary.md`           |
| generate-cis-spec | `specs/cis.md`, `boundary/boundary.md` (updated) |

### 7.2 Console Output

**Success**:
```
=== Command Result: cis-spec ===
Status: SUCCESS
Stages: build-context, generate-cis-spec
Outputs: task.md, boundary.md, specs/cis.md
Decision IDs: DC-*
Compliance: <passed>/<total>
Duration: 115s
```

**Error**:
```
=== Command Error: cis-spec ===
Status: ERROR, Stage: <stage-id>, Error Code: ERR_XXX
Message: <error description>
Completed: <N>/2 stages
```

---

## 8. ERROR HANDLING

| Error Code | Condition                    | Action                           |
| ---------- | ---------------------------- | -------------------------------- |
| `ERR_001`  | config.yaml not found        | Display error and abort          |
| `ERR_002`  | Stage/rule/template missing  | Display missing file and abort   |
| `ERR_003`  | build-context failed         | Display error and abort          |
| `ERR_004`  | generate-cis-spec failed     | Display error, wait for handling |
| `ERR_005`  | Decision ID format violation | Show invalid IDs, wait for fix   |
| `ERR_006`  | Boundary rule violation      | Show violation, wait for fix     |
| `ERR_007`  | Language/config mismatch     | Show diff, wait for confirmation |
| `ERR_008`  | Procedural content detected  | Show violations, wait for fix    |

**Error recovery**: Pause on error and wait for user handling

---

## 9. VALIDATION

### 9.1 Success Criteria

- [ ] All stages from config.yaml executed successfully
- [ ] Output files exist (task.md, boundary.md, cis.md)
- [ ] File paths match config.yaml
- [ ] All rule validations pass
- [ ] All decision IDs unique and correctly formatted
- [ ] All decisions are declarative (not procedural)
- [ ] boundary.md Actual Scope updated

### 9.2 Quality Gates

| Gate                | Check Method                   | Pass Condition           |
| ------------------- | ------------------------------ | ------------------------ |
| Stage sequence      | Compare with config.yaml       | Matches exactly          |
| Output files        | Check file existence           | All required files exist |
| Rule validation     | Verify rules applied           | All rules loaded         |
| Decision ID format  | Validate against pattern       | All IDs valid and unique |
| Boundary compliance | Compare with boundary.md       | 100% pass                |
| Declarative nature  | Review for procedural keywords | No flow or algorithms    |

---

## 10. NOTES

- Stages and rules defined in `config.yaml` under `command_stages.cis-spec`
- All commands execute build-context first
- Rule files location: `skills/contract-coding/rules/`
- File paths resolved from config.yaml (no hardcoding)
- Document language from `project.language.specs`
- Document path from `project.paths.specs_dir`
- Depends on upstream CAS document
- Decision ID format: `DC-<MODULE>-<NNN>` (DC-AUTH-001, DC-DATA-002)
- CIS defines conceptual decisions (WHAT), not implementation (HOW)
- Each decision includes: title, description, rationale, tradeoffs, alternatives, impact
