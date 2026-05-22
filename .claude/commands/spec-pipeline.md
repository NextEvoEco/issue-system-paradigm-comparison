---
id: "spec-pipeline"
name: "Spec Pipeline"
version: "2.1"
category: "pipeline"
aliases: ["spec", "generate-specs", "run-spec-pipeline"]
est_execution_time: 300
depends_on:
  - "config.yaml"
stages:
  - build-context
  - generate-srs-spec
  - generate-sds-spec
  - generate-sts-spec
  - generate-cas-spec
  - generate-cis-spec
  - generate-css-spec
rules:
  - base
  - spec
---

# Spec Pipeline

## 1. DESCRIPTION

Execute complete specification document generation pipeline to sequentially produce six software specification documents (SRS, SDS, STS, CAS, CIS, CSS).

**Core features**:
- build-context → 6 spec generation stages
- Each stage's output serves as input for the next stage
- Ensure consistency and traceability across specification documents

---

## 2. STAGE FLOW

**Stages from Command Frontmatter**:
```
build-context → generate-srs-spec → generate-sds-spec → generate-sts-spec → generate-cas-spec → generate-cis-spec → generate-css-spec
```

**Dependencies**:
- `generate-sds-spec`: requires SRS
- `generate-sts-spec`: requires SDS
- `generate-cas-spec`: requires STS
- `generate-cis-spec`: requires CAS
- `generate-css-spec`: requires CIS

**Rules applied**: `base.md`, `spec.md` (from `skills/contract-coding/rules/`)

---

## 3. SYNTAX

```bash
/spec-pipeline [arguments]
```

**Prompt mode**: `generate spec pipeline`, `spec pipeline`, `produce all specs`

**File input**: `/spec-pipeline --file <file-path>`

---

## 4. PARAMETERS

| Parameter  | Type   | Default | Description                  |
| ---------- | ------ | ------- | ---------------------------- |
| `--file`   | string | -       | Requirement source file path |
| `--output` | string | auto    | Output directory             |

---

## 5. PRECONDITIONS

**Required files**:
- Config: `.claude/skills/contract-coding/config.yaml`
- Stages: `stages/{build-context,generate-*-spec}.md` (7 stage files)
- Rules: `rules/{base,spec}.md`

**Required permissions**:
- Project directory read/write
- Create specs/, task/, boundary/ directories

**Config location**: `.claude/skills/contract-coding/config.yaml`

---

## 6. CONTRACT

**MUST**:
- Execute build-context first
- Execute all stages in config.yaml order
- Ensure each stage's output serves as next stage's input
- Apply all rule files from config.yaml
- Resolve all file paths from config.yaml (no hardcoding)
- Record executed stages in task.md

**MUST_NOT**:
- Skip build-context or any spec generation stage
- Continue on stage failure
- Modify upstream generated files
- Hardcode file paths
- Execute downstream stage without upstream output

**Scope**:
- Included: execute all 7 stages, handle dependencies, apply rules
- Excluded: generate code, execute tests, refactor code

---

## 7. OUTPUTS

**Files created**:
| Type     | Path                   | Description                           |
| -------- | ---------------------- | ------------------------------------- |
| Task     | `task/task.md`         | Task definition and execution summary |
| Boundary | `boundary/boundary.md` | Boundary conditions                   |
| SRS      | `specs/srs.md`         | Software Requirements Specification   |
| SDS      | `specs/sds.md`         | Software Design Specification         |
| STS      | `specs/sts.md`         | Software Test Specification           |
| CAS      | `specs/cas.md`         | Contract Assurance Specification      |
| CIS      | `specs/cis.md`         | Contract Implementation Specification |
| CSS      | `specs/css.md`         | Contract Style Specification          |

**Success**:
```
=== Command Result: spec-pipeline ===
Status: SUCCESS
Stages: build-context, generate-srs-spec, generate-sds-spec, generate-sts-spec, generate-cas-spec, generate-cis-spec, generate-css-spec
Outputs: task.md, boundary.md, 6 spec documents
Duration: 285s
```

**Error**:
```
=== Command Error: spec-pipeline ===
Status: ERROR, Stage: generate-sds-spec, Error Code: ERR_SDS_001
Message: SRS document not found or invalid
Completed: 2/7 stages
```

---

## 8. ERROR HANDLING

| Error Code    | Condition              | Action                     |
| ------------- | ---------------------- | -------------------------- |
| `ERR_001`     | config.yaml not found  | Display and abort          |
| `ERR_002`     | Stage file not found   | Display and abort          |
| `ERR_003`     | build-context failed   | Display and abort          |
| `ERR_SRS_001` | SRS generation failed  | Display, wait for handling |
| `ERR_SDS_001` | SDS generation failed  | Display and abort          |
| `ERR_STS_001` | STS generation failed  | Display and abort          |
| `ERR_CAS_001` | CAS generation failed  | Display and abort          |
| `ERR_CIS_001` | CIS generation failed  | Display and abort          |
| `ERR_CSS_001` | CSS generation failed  | Display and abort          |
| `ERR_006`     | Stage execution failed | Wait for handling          |

**Error recovery**: Pause on error and wait for user handling

---

## 9. VALIDATION

**Success criteria**:
- [ ] All 7 stages executed successfully
- [ ] All output files exist and parseable
- [ ] File paths match config.yaml
- [ ] All rule validations pass
- [ ] Dependencies correctly established
- [ ] Trace ID system correctly implemented

**Quality gates**:
| Gate                 | Check                    | Pass                      |
| -------------------- | ------------------------ | ------------------------- |
| Config exists        | Check config.yaml        | Valid YAML                |
| Stage sequence       | Compare with config      | Exact match               |
| Stage files exist    | Check stages/            | All required files exist  |
| Rule files exist     | Check rules/             | base.md and spec.md exist |
| Output files         | Check all outputs        | Files exist and parseable |
| Boundary compliance  | Compare with boundary.md | All rules pass            |
| Trace ID consistency | Verify all documents     | IDs reference upstream    |
| Language consistency | Check all specs          | Language matches config   |

---

## 10. NOTES

- Stages defined in `config.yaml` under `command_stages.spec-pipeline.stages`
- All commands execute build-context first
- Stage sequence read from config.yaml at runtime
- Config: `.claude/skills/contract-coding/config.yaml`
- File paths resolved from config.yaml, no hardcoding
- Rule path: `skills/contract-coding/rules/`
- Sequential specs: SRS (requirements) → SDS (design) → STS (testing) → CAS (compliance) → CIS (implementation) → CSS (style)
- Each spec includes Trace ID system for traceability
