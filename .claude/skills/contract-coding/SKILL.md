# Contract Coding Skill

Contract-driven development pipeline. Generate specification documents and production code from task descriptions, controlled by stage contracts, boundary rules, and traceability.

---

## 1. ACTIVATION

Activate when these commands are invoked:

**Main Pipelines**:
- `/contract-coding` — Full pipeline (specs → tests → source → run tests)
- `/spec-pipeline` — Generate 6 specification documents (SRS → SDS → STS → CAS → CIS → CSS)
- `/code-pipeline` — Generate test code and source code, then run tests

**Analysis**:
- `/analysis` — Perform impact analysis or quality analysis

**Individual Specs**:
- `/srs-spec` — Generate SRS document
- `/sds-spec` — Generate SDS document
- `/sts-spec` — Generate STS document
- `/cas-spec` — Generate CAS document
- `/cis-spec` — Generate CIS document
- `/css-spec` — Generate CSS document

**Code & Tests**:
- `/test-code` — Generate test code only
- `/source-code` — Generate source code only
- `/test` — Run tests and fix issues
- `/refactor` — Refactor existing code

---

## 2. CONFIGURATION

**MUST read `config.yaml` before any execution.**

Config location: `{skill_root}/config.yaml`

**Skill Root Discovery Order**:
1. Current directory: `.claude/skills/contract-coding-skill/`
2. Parent directory scan for `config.yaml`
3. Use explicit path if provided

**Required Config Settings**:
- `project.paths.specs_dir`: Specification output directory (default: `specs/`)
- `project.paths.source_dir`: Source code output directory (default: `src/`)
- `project.paths.tests_dir`: Test code output directory (default: `tests/`)
- `project.language.specs`: Document language (en, zh-TW, zh-CN)
- `project.language.source`: Programming language (typescript, javascript, python, go)
- `project.language.test`: Test framework (auto, jest, pytest, go-test, junit)
- `task.id.default_format`: Task ID format (default: "YYYYMMDD-{NN}")
- `quality.thresholds`: Coverage and pass rate thresholds

**Command Stages**: Read pipeline definition from command file frontmatter `stages`
**Rule Files**: Read applicable rules from command file frontmatter `rules`

---

## 3. PIPELINE EXECUTION

### Full Pipeline (contract-coding)

**Stages**: `build-context → generate-srs-spec → generate-sds-spec → generate-sts-spec → generate-cas-spec → generate-cis-spec → generate-css-spec → generate-test-code → generate-source-code → run-tests`

**Flow**:
1. `build-context`: Generate task.md and boundary.md
2. **Spec Generation** (6 stages): SRS → SDS → STS → CAS → CIS → CSS
3. **Code Generation** (2 stages): Test code → Source code (TDD order)
4. **Test Execution**: Run tests

### Spec Pipeline

**Stages**: `build-context → generate-srs-spec → generate-sds-spec → generate-sts-spec → generate-cas-spec → generate-cis-spec → generate-css-spec`

**Output**: 6 specification documents in `specs/` directory

### Code Pipeline

**Stages**: `build-context → generate-test-code → generate-source-code → run-tests`

**Flow**: Test code → Source code → Test execution (TDD order)

### Analysis Pipeline

**Impact Analysis** (`/analysis --mode impact`):
- `build-context → generate-impact-report`
- Output: `specs/impact_report-{task_id}.md`

**Quality Analysis** (`/analysis --mode quality`):
- `build-context → generate-quality-report`
- Output: `specs/quality_report-{task_id}.md`

### Refactor Pipeline

**Stages**: `build-context → generate-sds-spec → generate-cas-spec → generate-cis-spec → generate-css-spec → refactor-code`

**Flow**: Regenerate design specs, then refactor source code

---

## 4. STAGE EXECUTION PROTOCOL

### Stage Discovery

Each stage is defined in `{skill_root}/stages/{stage-name}.md`

**Stage File Resolution** (when skill at `.claude/skills/contract-coding-skill/`):
- Stage files: `.claude/skills/contract-coding-skill/stages/{stage-name}.md`
- Templates: `.claude/skills/contract-coding-skill/templates/{template-name}.md`
- Rules: `.claude/skills/contract-coding-skill/rules/{rule-name}.md`
- Commands: `.claude/skills/contract-coding-skill/commands/{command-name}.md`

### Stage Execution Steps

**EVERY stage MUST**:

1. **Read Config**: Load `config.yaml` from skill root
2. **Read Command File**: Load command definition from `commands/{command}.md`
3. **Read Stages**: Load stage list from command frontmatter `stages`
4. **Load Rules**: Load applicable rule files per command frontmatter `rules`
5. **Ensure Context**: Verify `task.md` exists, generate if missing
6. **Read Boundary**: Load `task/{task_id}/boundary.md` for scope constraints
7. **Execute Instructions**: Follow stage file instructions exactly
8. **Generate Output**: Produce output per template in `templates/`
9. **Update Boundary**: Update boundary.md Actual Scope with generated Trace IDs
10. **Clear Context**: Remove unnecessary files to minimize token usage

**CRITICAL**: MUST follow stage file instructions exactly. Do NOT improvise steps.

---

## 5. GLOBAL RULES

### MUST

- Read `config.yaml` before any execution
- Follow stage file instructions in `stages/` directory exactly
- Load and apply rules from `rules/` directory for current stage type
- Generate task.md and boundary.md for every stage execution
- Produce all output in language specified by `project.language.specs`
- Preserve technical terms in English regardless of document language
- Include Trace IDs in every generated artifact
- Write output to paths defined in config — never invent paths
- Execute stages in order defined in config.yaml
- Resolve all file paths from config (no hardcoding)

### MUST NOT

- Generate content outside task BOUNDARY
- Infer requirements, behavior, or scope not stated in task.md
- Modify artifacts outside resolved execution boundary
- Access files outside VISIBLE_SCOPE
- Skip task.md or boundary.md generation
- Hardcode any file path
- Mix structural refactoring with logic changes in single execution
- Expand scope beyond explicitly declared boundaries
- Skip any stage unless explicitly configured
- Continue on stage failure
- Modify upstream generated files

---

## 6. SCOPE RULES

### VISIBLE_SCOPE

- Only files listed in task.md's VISIBLE_SCOPE may be read
- If no VISIBLE_SCOPE list, scan `{specs_dir}/` directory
- All path resolution is relative to project root, not skill root

### EXECUTION BOUNDARY

- Resolved from task.md + boundary.md
- Only artifacts within boundary may be created or modified
- If boundary cannot resolve to deterministic scope → STOP
- If boundary resolves to empty target set → STOP

### ARTIFACT ISOLATION

- Each stage produces exactly one artifact type
- MUST NOT create/modify artifacts of different type
- Output paths defined in config.yaml

---

## 7. TRACEABILITY RULES

- Every generated spec item or code artifact MUST carry Trace ID
- Trace IDs from input artifacts MUST appear in output artifacts
- No orphan outputs — every output must trace back to upstream item
- Trace IDs MUST be embedded within artifact itself
- Trace ID format defined in rules

**Trace ID Formats**:
- Requirements: `FR-*`, `NFR-*`, `CON-*`
- Design: `SDS-OVW-*`, `SDS-DES-*`, `SDS-FLW-*`, `SDS-INT-*`, `SDS-XCUT-*`, `SDS-ERR-*`, `SDS-OPS-*`
- Tests: `STS-STR-*`, `STS-TS-*`, `STS-TC-*`, `STS-TD-*`, `STS-TE-*`
- Architecture: `CAS-AC-*`, `CAS-DC-*`, `CAS-TC-*`, `CAS-IC-*`, `CAS-INT-*`
- Implementation: `DC-*`
- Structure: `PK-*`, `CL-*`, `FN-*`, `FL-*`
- Code: `CODE-*`, `IMPL-*`
- Tests: `TEST-UNIT-*`, `TEST-INT-*`, `TEST-E2E-*`

---

## 8. RULE SETS

Behavioral rules defined in `{skill_root}/rules/`:

| Rule File        | Applies To                      | Application                           |
| ---------------- | ------------------------------- | ------------------------------------- |
| `base.md`        | All stages                      | Base rules for all operations         |
| `spec.md`        | All spec stages                 | Spec generation rules                 |
| `test_code.md`   | generate-test-code              | Test code generation rules            |
| `source_code.md` | generate-source-code            | Source code generation rules          |
| `refactor.md`    | refactor-code                   | Refactoring rules                     |
| `quality.md`     | generate-quality-report         | Quality analysis rules                |

**Rule Resolution**: From command frontmatter `rules`
- `analysis`: [base, spec, test_code, source_code, refactor]
- `spec-pipeline`: [base, spec]
- `code-pipeline`: [base, test_code, source_code]
- `contract-coding`: [base, spec, test_code, source_code]
- `refactor`: [base, spec, refactor]

**MUST** load applicable rule files before executing stage.

---

## 9. ERROR POLICY

### Critical Errors (STOP execution)

- Missing `config.yaml` → STOP, cannot proceed
- Invalid `config.yaml` → STOP, report YAML syntax errors
- Missing skill root → STOP, cannot locate skill files
- Missing required stage files → STOP, report which stage file missing
- Missing required templates → STOP, report which template missing
- Missing required input spec → STOP, report which spec missing
- No boundary declaration → STOP, cannot determine execution scope
- Ambiguous boundary → STOP, cannot resolve to deterministic scope

### Warning Errors (Continue with logging)

- Quality thresholds not configured → Use defaults, warn in logs
- Optional stage files missing → Log warning, continue if stage not required
- Path resolution issues → Log warning, use best-effort resolution

### Recovery Actions

- Config errors: Provide specific error with line number
- File not found: List expected locations and checked paths
- Permission errors: Suggest checking file/directory permissions
- Resource limits: Suggest breaking into smaller tasks

---

## 10. PATH CONVENTIONS

### Skill-Internal Paths (relative to skill root)

| Purpose    | Path                                       |
| ---------- | ------------------------------------------ |
| Config     | `{skill_root}/config.yaml`                  |
| Stages     | `{skill_root}/stages/{stage-name}.md`       |
| Templates  | `{skill_root}/templates/{template-name}.md` |
| Rules      | `{skill_root}/rules/{rule-name}.md`         |
| Commands   | `{skill_root}/commands/{command-name}.md`   |

### Project Output Paths (relative to project root)

| Purpose       | Config Key                 | Default                    | Resolved Path              |
| ------------- | -------------------------- | -------------------------- | -------------------------- |
| Spec output   | `project.paths.specs_dir`  | `specs/`                   | `specs/`                   |
| Source output | `project.paths.source_dir` | `src/`                     | `src/`                     |
| Test output   | `project.paths.tests_dir`  | `tests/`                   | `tests/`                   |
| Task document | Auto-generated             | -                          | `task/{task_id}/task.md`   |
| Boundary      | Auto-generated             | -                          | `task/{task_id}/boundary.md` |

**All paths resolved from config.yaml, never hardcoded.**

---

## 11. STAGE CONTRACTS

### build-context

**Purpose**: Generate task.md and boundary.md as single source of truth
**Output**: `task/{task_id}/task.md`, `task/{task_id}/boundary.md`
**Rules**: [base, spec]

### generate-*-spec (6 stages)

**Purpose**: Generate specification documents
**Output**: `specs/{srs,sds,sts,cas,cis,css}.md`
**Rules**: [base, spec]
**Templates**: `srs_template.md`, `sds_template.md`, `sts_template.md`, `cas_template.md`, `cis_template.md`, `css_template.md`

### generate-test-code

**Purpose**: Generate test code from specifications
**Output**: `tests/` directory with unit/integration/e2e tests
**Rules**: [base, test_code]
**Template**: `test_template.md`

### generate-source-code

**Purpose**: Generate source code from specifications
**Output**: `src/` directory with implementation
**Rules**: [base, source_code]
**Input**: Requires SDS, STS, CAS, CIS, CSS specs

### run-tests

**Purpose**: Execute tests and fix source code issues
**Output**: Test results and coverage report
**Rules**: [base, source_code, test_code]
**Behavior**: Fix source code when tests fail (up to max-fixes limit)

### refactor-code

**Purpose**: Refactor existing code with architectural improvements
**Output**: Refactored source code
**Rules**: [base, refactor]
**Scope**: Can modify structure, not logic

### generate-*-report (2 stages)

**generate-impact-report**: Traceability chain analysis
**generate-quality-report**: Coverage and quality metrics
**Rules**: [base, spec, test_code, source_code, refactor]
**Templates**: `impact_template.md`, `quality_template.md`

---

## 12. COMMAND MAPPING

Map user commands to execution stages:

| Command        | Stages                                                                 | Rules                        |
| -------------- | --------------------------------------------------------------------- | ---------------------------- |
| contract-coding | build-context + 9 generation stages                                   | base, spec, test_code, source_code |
| spec-pipeline  | build-context + 6 spec stages                                         | base, spec                   |
| code-pipeline  | build-context + generate-test-code + generate-source-code + run-tests | base, test_code, source_code |
| analysis       | build-context + generate-*-report                                    | base, spec, test_code, source_code, refactor |
| refactor       | build-context + 4 spec stages + refactor-code                          | base, spec, refactor         |
| *-spec         | build-context + generate-*-spec                                       | base, spec                   |
| test-code      | build-context + generate-test-code                                   | base, test_code              |
| source-code    | build-context + generate-source-code                                  | base, source_code            |
| test           | build-context + run-tests                                             | base, source_code, test_code |

---

## 13. EXECUTION PRIORITY

When multiple commands available, prioritize:

1. **Exact command match**: Use specified command directly
2. **Command aliases**: Check aliases in command definitions
3. **Default fallback**: Use `contract-coding` if no specific match

**No ambiguity**: Each command must map to deterministic stage sequence.

---

## 14. OUTPUT REQUIREMENTS

### File Generation

- All output files must exist after stage completion
- File paths must match config.yaml settings
- Output directories must be created if not exist
- Generate files in language specified by `project.language.specs`

### Content Requirements

- All artifacts must include Trace IDs
- All artifacts must trace to upstream inputs
- No orphan outputs allowed
- Technical terms preserved in English

### Validation

- Validate template structure before generation
- Validate language consistency after generation
- Validate Trace ID format correctness
- Verify file path compliance with config

---

## 15. TASK COMPLETION

After each stage completion:

1. **Display Summary**: Show stage name, status, outputs
2. **List Generated Files**: Full paths of created files
3. **Report Statistics**: Trace ID counts, coverage metrics
4. **Update Boundary**: Add new Trace IDs to boundary.md Actual Scope
5. **Wait for Confirmation**: Pause before next stage (unless otherwise specified)

**Final Pipeline Completion**:
- Overall status (SUCCESS/ERROR)
- Total stages completed
- All generated artifacts
- Test results (if applicable)
- Coverage metrics (if applicable)

---

**Version**: 1.0.0  
**Last Updated**: 2026-05-14  
**Compatible with**: Claude Code, Claude.ai