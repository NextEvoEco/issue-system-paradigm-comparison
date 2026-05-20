---
id: "analysis"
name: "Analysis"
version: "1.1"
category: "execution"
aliases: ["analyze", "impact-analysis", "traceability", "quality-analysis"]
est_execution_time: 180
depends_on:
  - "config.yaml"
---

# Analysis Command

## 1. DESCRIPTION

Execute analysis pipeline to analyze specifications and source code, supporting two modes: impact analysis (default) and quality analysis.

**Core features**:
- Single stage execution: generate-impact-report or generate-quality-report
- Two analysis modes: impact (default) or quality
- Impact mode: Extract Trace IDs, build traceability chains, identify gaps
- Quality mode: Calculate coverage metrics, test pass rates, traceability completeness
- Support spec-only, code-only, or full-stack analysis
- No build-context stage required (uses current task context)

---

## 2. STAGE FLOW

### 2.1 Stages from config.yaml

```yaml
command_stages.analysis.stages:
  - generate-impact-report  # executes generate-impact-report or generate-quality-report based on --mode
command_stages.analysis.rules:
  - base, spec, test_code, source_code, refactor
command_stages.analysis.parameters:
  mode:
    type: "enum"
    values: ["impact", "quality"]
    default: "impact"
    description: "Report generation mode"
```

### 2.2 Execution Sequence

**Impact Mode** (`/analysis` or `/analysis --mode impact`):
1. **generate-impact-report**: Extract Trace IDs, build chains, identify gaps, generate impact report

**Quality Mode** (`/analysis --mode quality`):
1. **generate-quality-report**: Calculate coverage metrics, test pass rates, traceability completeness, generate quality report

**No build-context**: Uses current task context directly, no pre-context stage required

**Rules applied**: All rules from `skills/contract-coding/rules/` (base.md, spec.md, test_code.md, source_code.md, refactor.md, quality.md for quality mode)

---

## 3. SYNTAX

```bash
/analysis --mode <mode> [arguments]
```

**Modes**:
- `--mode impact` (default): Generate impact analysis report with traceability chains and gap identification
- `--mode quality`: Generate quality report with coverage metrics, test pass rates, and recommendations

**Prompt mode**: `analyze specifications`, `check traceability`, `impact analysis`, `quality check`

---

## 4. PARAMETERS

| Parameter    | Type   | Default | Description                                    |
| ------------ | ------ | ------- | ---------------------------------------------- |
| `--mode`     | enum   | impact  | Analysis mode (impact, quality)                |
| `--goal`     | string | auto    | Analysis objective (impact, gap, traceability) |
| `--scope`    | enum   | full    | Analysis scope (specs, code, full)             |
| `--files`    | string | all     | Specific files to analyze                      |
| `--language` | enum   | `en`    | Report document language                       |

**Note**: Quality mode (`--mode quality`) does not support additional parameters. Analysis scope is always full project when using quality mode.

---

## 5. PRECONDITIONS

### 5.1 Required Files

- [ ] `.claude/skills/contract-coding/config.yaml`
- [ ] `stages/generate-impact-report.md` (for impact mode)
- [ ] `stages/generate-quality-report.md` (for quality mode)
- [ ] `rules/{base,spec,test_code,source_code,refactor,quality}.md`

### 5.2 Required Permissions

- [ ] Project directory read/write
- [ ] Specification and source code file read

### 5.3 Configuration

See config.yaml structure under `command_stages.analysis` (paths: specs_dir, source_dir, tests_dir)

---

## 6. CONTRACT

### 6.1 MUST

- Execute single stage based on --mode parameter
- Apply all rule files from config.yaml
- Resolve all file paths from config.yaml (no hardcoding)
- Extract existing Trace IDs (not generate new ones)
- Build complete traceability chains (impact mode) or calculate quality metrics (quality mode)
- Wait for confirmation after stage completion

### 6.2 MUST_NOT

- Skip generate-impact-report or generate-quality-report
- Skip rule file validation
- Continue on stage failure
- Modify existing specification or code files
- Generate new Trace IDs
- Hardcode file paths
- Execute build-context stage (not required for analysis)

### 6.3 Scope

**Included**: Execute generate-impact-report or generate-quality-report based on mode, extract Trace IDs, build chains (impact) or calculate metrics (quality)

**Excluded**: Generate new specs/code, modify existing files, run tests (unless --run-tests flag specified in quality mode)

---

## 7. OUTPUTS

### 7.1 Files Created

| Stage                   | Output Path                         |
| ----------------------- | ----------------------------------- |
| generate-impact-report  | `specs/impact_report-{task_id}.md`  |
| generate-quality-report | `specs/quality_report-{task_id}.md` |

### 7.2 Console Output

**Success (Impact Mode)**:
```
=== Command Result: analysis ===
Status: SUCCESS
Mode: impact
Stage: generate-impact-report
Outputs: impact_report-{task_id}.md
Analysis: Total Trace IDs: <N>, Complete: <N>, Partial: <N>, Broken: <N>
Duration: 120s
```

**Success (Quality Mode)**:
```
=== Command Result: analysis ===
Status: SUCCESS
Mode: quality
Stage: generate-quality-report
Outputs: quality_report-{task_id}.md
Metrics: Source Coverage: <N>%, Test Coverage: <N>%, Pass Rate: <N>%, Traceability: <N>%
Duration: 180s
```

**Error**:
```
=== Command Error: analysis ===
Status: ERROR, Mode: <mode>, Stage: <stage-id>, Error Code: ERR_XXX
Message: <error description>
Completed: 0/1 stages
```

---

## 8. ERROR HANDLING

| Error Code | Condition                      | Action                           |
| ---------- | ------------------------------ | -------------------------------- |
| `ERR_001`  | config.yaml not found          | Display error and abort          |
| `ERR_002`  | Stage file not found           | Display error and abort          |
| `ERR_003`  | Invalid mode parameter         | Display error and abort          |
| `ERR_004`  | Rule file not found            | Display error and abort          |
| `ERR_005`  | Template file not found        | Display error and abort          |
| `ERR_006`  | generate-impact-report failed  | Display error, wait for handling |
| `ERR_007`  | generate-quality-report failed | Display error, wait for handling |
| `ERR_008`  | Trace ID extraction failed     | Show error, wait for handling    |
| `ERR_009`  | Tracking chain build failed    | Show error, wait for handling    |
| `ERR_010`  | Quality calculation failed     | Show error, wait for handling    |

**Error recovery**: Pause on error and wait for user handling

---

## 9. VALIDATION

### 9.1 Success Criteria

- [ ] All stages from config.yaml executed successfully (1 stage)
- [ ] Output file exists (impact_report.md OR quality_report.md based on mode)
- [ ] File paths match config.yaml
- [ ] All rule validations pass
- [ ] Trace IDs correctly extracted and formatted
- [ ] Tracking chains complete (impact mode) OR quality metrics calculated (quality mode)

### 9.2 Quality Gates

| Gate                | Check Method               | Pass Condition                          |
| ------------------- | -------------------------- | --------------------------------------- |
| Stage sequence      | Compare with config.yaml   | Matches exactly                         |
| Output files        | Check file existence       | All required files exist                |
| Rule validation     | Verify rules applied       | All rules loaded                        |
| Trace ID format     | Validate against rules     | All IDs valid                           |
| Chain completeness  | Verify requirements traced | All requirements in chain (impact mode) |
| Metric completeness | Verify calculations        | All metrics calculated (quality mode)   |
| Boundary compliance | Compare with boundary.md   | 100% pass                               |

---

## 10. NOTES

- Stages and rules defined in `config.yaml` under `command_stages.analysis`
- Analysis command does NOT execute build-context stage (uses current task context directly)
- Rule files location: `skills/contract-coding/rules/`
- File paths resolved from config.yaml (no hardcoding)
- Two modes available:
  - **Impact mode** (default): Traceability analysis, gap identification, chain validation
  - **Quality mode**: Coverage metrics, test pass rates, traceability completeness, recommendations
- Scopes: specs-only, code-only, or full-stack
- Impact output includes Anchor Index Chain (AIC) and Complete Tracking Chain (CTC)
- Quality output includes coverage percentages, pass rates, and prioritized recommendations
- Quality mode language: Section titles in English, content language follows config.language.specs
