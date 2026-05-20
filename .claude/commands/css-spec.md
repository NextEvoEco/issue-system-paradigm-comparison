---
id: "css-spec"
name: "CSS Spec"
version: "1.0"
category: "direct"
aliases: ["css", "generate-css", "coding-structure"]
est_execution_time: 120
depends_on:
  - "config.yaml"
---

# Generate CSS Specification Command

## 1. DESCRIPTION

Execute build-context and generate-css-spec stages to produce or update Coding Structure Specification (CSS) based on user prompt or file.

**Core features**:
- build-context → generate-css-spec (2 stages)
- Extract structural elements from prompt or file
- Assign unique structural element IDs (PK-*, CL-*, FN-*, FL-*)
- Support multiple languages (en, zh-TW, zh-CN)
- Define structural responsibility structures (not behaviors or logic)

---

## 2. STAGE FLOW

### 2.1 Stages from config.yaml

```yaml
command_stages.css-spec.stages:
  - build-context       # produce task.md, boundary.md
  - generate-css-spec   # produce specs/css.md
command_stages.css-spec.rules:
  - base, spec
```

### 2.2 Execution Sequence

1. **build-context**: Build task.md and boundary.md from prompt
2. **generate-css-spec**: Extract structural elements, assign IDs, generate CSS document

**Dependencies**: generate-css-spec requires task.md, boundary.md, SDS and CAS documents

**Rules applied**: base.md, spec.md from `skills/contract-coding/rules/`

---

## 3. SYNTAX

```bash
/css-spec [arguments]
```

**Examples**:
```bash
/css-spec --prompt "Define module structure for user management"
/css-spec --file "existing_css.md" --prompt "Add API package structure"
/css-spec --language zh-TW
```

---

## 4. PARAMETERS

| Parameter    | Type   | Default | Description                     |
| ------------ | ------ | ------- | ------------------------------- |
| `--prompt`   | string | -       | User goal/description           |
| `--file`     | string | -       | Existing CSS to analyze/update  |
| `--language` | enum   | `en`    | CSS language (en, zh-TW, zh-CN) |
| `--output`   | string | auto    | Output dir (overrides config)   |

**Note**: If both `--prompt` and `--file` provided, analyze file and apply modifications from prompt.

---

## 5. PRECONDITIONS

### 5.1 Required Files

- [ ] `.claude/skills/contract-coding/config.yaml`
- [ ] `stages/build-context.md`, `stages/generate-css-spec.md`
- [ ] `templates/css_template.md`
- [ ] `rules/base.md`, `rules/spec.md`

### 5.2 Required Permissions

- [ ] Project directory read/write
- [ ] File creation in specs_dir and task_dir

### 5.3 Configuration

See config.yaml structure (paths: specs_dir, task_dir, boundary_dir; language: specs)

---

## 6. CONTRACT

### 6.1 MUST

- Execute stages in order: build-context → generate-css-spec
- Apply all rule files from config.yaml
- Resolve all file paths from config.yaml (no hardcoding)
- Assign unique structural element IDs to all elements
- Update boundary.md Actual Scope after generation
- Ensure all structural elements define responsibilities, not behaviors
- Execute stages in defined order

### 6.2 MUST_NOT

- Skip build-context or generate-css-spec
- Continue on stage failure
- Modify upstream generated files (task.md, boundary.md structure)
- Define behaviors, logic, algorithms, or implementation details
- Hardcode file paths

### 6.3 Scope

**Included**: Execute build-context, generate-css-spec, extract structural elements, assign IDs, maintain traceability

**Excluded**: Generate code, execute tests, define behaviors, specify logic or algorithms

---

## 7. OUTPUTS

### 7.1 Files Created

| Stage             | Output Path                                      |
| ----------------- | ------------------------------------------------ |
| build-context     | `task/task.md`, `boundary/boundary.md`           |
| generate-css-spec | `specs/css.md`, `boundary/boundary.md` (updated) |

### 7.2 Console Output

**Success**:
```
=== Command Result: css-spec ===
Status: SUCCESS
Stages: build-context, generate-css-spec
Outputs: task.md, boundary.md, specs/css.md
Structural Element IDs: PK-*, CL-*, FN-*, FL-*
Compliance: <passed>/<total>
Duration: 115s
```

**Error**:
```
=== Command Error: css-spec ===
Status: ERROR, Stage: <stage-id>, Error Code: ERR_XXX
Message: <error description>
Completed: <N>/2 stages
```

---

## 8. ERROR HANDLING

| Error Code | Condition                              | Action                           |
| ---------- | -------------------------------------- | -------------------------------- |
| `ERR_001`  | config.yaml not found                  | Display error and abort          |
| `ERR_002`  | Stage/rule/template missing            | Display missing file and abort   |
| `ERR_003`  | build-context failed                   | Display error and abort          |
| `ERR_004`  | generate-css-spec failed               | Display error, wait for handling |
| `ERR_005`  | Structural element ID format violation | Show invalid IDs, wait for fix   |
| `ERR_006`  | Boundary rule violation                | Show violation, wait for fix     |
| `ERR_007`  | Language/config mismatch               | Show diff, wait for confirmation |
| `ERR_008`  | Behavioral content detected            | Show violations, wait for fix    |

**Error recovery**: Pause on error and wait for user handling

---

## 9. VALIDATION

### 9.1 Success Criteria

- [ ] All stages from config.yaml executed successfully
- [ ] Output files exist (task.md, boundary.md, css.md)
- [ ] File paths match config.yaml
- [ ] All rule validations pass
- [ ] All structural element IDs unique and correctly formatted
- [ ] All structural elements define responsibilities (not behaviors)
- [ ] boundary.md Actual Scope updated

### 9.2 Quality Gates

| Gate                   | Check Method                   | Pass Condition           |
| ---------------------- | ------------------------------ | ------------------------ |
| Stage sequence         | Compare with config.yaml       | Matches exactly          |
| Output files           | Check file existence           | All required files exist |
| Rule validation        | Verify rules applied           | All rules loaded         |
| Structural element IDs | Validate against pattern       | All IDs valid and unique |
| Boundary compliance    | Compare with boundary.md       | 100% pass                |
| Responsibility-only    | Review for behavioral keywords | No behaviors or logic    |

---

## 10. NOTES

- Stages and rules defined in `config.yaml` under `command_stages.css-spec`
- All commands execute build-context first
- Rule files location: `skills/contract-coding/rules/`
- File paths resolved from config.yaml (no hardcoding)
- Document language from `project.language.specs`
- Document path from `project.paths.specs_dir`
- Depends on upstream SDS and CAS documents
- Structural element ID formats:
  - Packages: `PK-<MODULE>-<NNN>` (e.g., PK-AUTH-001)
  - Classes: `CL-<MODULE>-<NNN>` (e.g., CL-DATA-002)
  - Functions: `FN-<MODULE>-<NNN>` (e.g., FN-API-003)
  - Files: `FL-<MODULE>-<NNN>` (e.g., FL-UTIL-004)
- CSS defines structural responsibilities (WHAT structures exist), not behaviors or implementation (HOW they work)
- Each structural element includes: title, description, responsibilities (for packages/classes/functions)
