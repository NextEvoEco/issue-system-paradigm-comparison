---
id: "generate-impact-report"
version: "2.3"
est_token_cost: 8000
depends_on:
  - "config.yaml"
  - "templates/impact_template.md"
---

# Generate Impact Report Stage

## 1. PURPOSE

Analyze specifications and source code based on user goal, produce impact analysis report with traceability chain and gap identification. This is the default analysis mode when `/analysis --mode impact` is executed.

---

## 2. INPUTS

### 2.1 Syntax

```bash
/stage generate-impact-report --task-id <task-id>
```

**Triggered by**: `/analysis --mode impact`

### 2.2 Parameters

| Parameter   | Type   | Required | Default | Description     |
| ----------- | ------ | -------- | ------- | --------------- |
| `--task-id` | string | Yes      | -       | Task identifier |

### 2.3 Preconditions

- config.yaml exists and parseable
- task.md exists and parseable (if not, uses current task context)
- Required specs/source files exist

### 2.4 Configuration

Config: `skills/contract-coding/config.yaml`

```yaml
specs:
  path: "specs"
  language: "en"  # Supported: en, zh-TW, zh-CN, ja, ko, es, fr, de, pt, ru, ar, hi, it, nl, pl, tr, vi, th, id

project:
  mode:
    type: "fullstack"
    single:
      source:
        path: "src"
        language: "typescript"
      tests:
        path: "tests"
        language: "vitest"
  
  task:
    path: "tasks/{task-id}"
    filename:
      task: "task.md"
      boundary: "boundary.md"
      report: "{report_name}_report.md"
    id_format: "{git_hash8}"
```

**Language Configuration**: Report language is determined by `specs.language` in config.yaml (any language code is supported).

**Report Path Configuration**: Report file is generated at `{project.task.path}/{project.task.filename.report}` with `report_name="impact"`, resolving to `tasks/{task-id}/impact_report.md`. This is a one-time task output, stored in task directory, not in specs directory.

---

## 3. CONTRACT

### 3.1 MUST

- Output matches impact_template.md structure EXACTLY
- Report language MUST match specs.language from config.yaml
- Include: Interpretation, Scope, Anchor Index Chain (AIC), Complete Tracking Chain (CTC)
- Extract all Trace IDs from existing documents
- Build traceability relationships between all spec types
- Identify gaps: COMPLETE, PARTIAL, PENDING, BROKEN
- Resolve file paths from config.yaml
- Validate template structure BEFORE generating report
- Validate language consistency AFTER generating report
- Wait for user confirmation after completion

### 3.2 MUST_NOT

- Skip any steps
- Generate new Trace IDs (only extract existing)
- Modify existing spec or code files
- Require confirmation after steps (only after stage completion)
- Hardcode file paths
- Analyze files outside project scope
- Skip tracking chain validation
- Skip template structure validation
- Hardcode language values (always read from config)
- Generate report in different language than config specifies

### 3.3 Scope

**Included**:
- Extract Trace IDs from specs (SRS, SDS, STS, CAS, CIS, CSS) and code
- Build Anchor Index Chain (AIC)
- Build Complete Tracking Chain (CTC) with status
- Identify gaps and broken links
- Generate analysis report
- Validate template structure compliance
- Validate language consistency

**Excluded**:
- Generate new specs or code
- Modify existing files
- Run tests or execute code
- Language translation (language is determined by config)

### 3.4 Boundary Reference

> Comply with rules/base.md, rules/spec.md, rules/test_code.md, rules/source_code.md, rules/refactor.md

---

## 4. STEPS

### Step 1: Pre-flight Check

**Actions**:
1. Read config.yaml
2. Read task.md
3. Resolve paths: specs, source, tests directories
4. Verify required files exist

**Validation**:
- [ ] config.yaml valid and parseable
- [ ] task.md exists and parseable
- [ ] impact_template.md accessible
- [ ] Required directories exist

**Auto-continue**

---

### Step 2: Load Boundary and Template

**Actions**:
1. Read boundary rules: base.md, spec.md, test_code.md, source_code.md, refactor.md
2. Read templates/impact_template.md

**Validation**:
- [ ] All rule files exist
- [ ] Template file exists

**Auto-continue**

---

### Step 2.5: Template Structure Validation

**Actions**:
1. Extract template structure from impact_template.md
2. Count and validate major sections (must be exactly 4)
3. Count and validate subsections:
   - Section 3: 8 anchor index tables (SRS, SDS, STS, CAS, CIS, CSS, Test Code, Source Code)
   - Section 4: 2 subsections (Tracking Chain, Chain Gap Analysis)
4. Document expected structure in task context

**Validation**:
- [ ] Template has exactly 4 major sections
- [ ] Section 3 has exactly 8 anchor index subsections
- [ ] Section 4 has exactly 2 subsections
- [ ] Template structure is valid

**Auto-continue**

---

### Step 3: Interpret User Goal and Language

**Actions**:
1. Read user prompt from task.md
2. **CRITICAL**: Read language setting from config.yaml → specs.language
3. Store language value as variable (do NOT hardcode)
4. Identify scope: specs only, code only, or full
5. Extract objective: impact/gap/traceability analysis
6. Document interpretation for Section 1

**Validation**:
- [ ] Goal understood
- [ ] Scope defined
- [ ] Language variable set from config.yaml (not hardcoded)
- [ ] Language value is non-empty string

**Auto-continue**

---

### Step 4: Extract Trace IDs and Build Anchor Index

**Actions**:
1. Scan spec documents (srs.md, sds.md, sts.md, cas.md, cis.md, css.md)
2. Scan test and source files for Trace ID references
3. Build Anchor Index tables for each spec type (exactly 8 tables)
4. Populate Section 3 of report with all 8 anchor indexes

**Validation**:
- [ ] All Trace IDs extracted
- [ ] Format validated
- [ ] All 8 tables present (SRS, SDS, STS, CAS, CIS, CSS, Test Code, Source Code)
- [ ] Tables match template structure

**Auto-continue**

---

### Step 5: Build Complete Tracking Chain

**Actions**:
1. Trace each SRS requirement through chain: SRS → SDS → STS → CAS → CIS → CSS → Code
2. Determine status: COMPLETE, PARTIAL, PENDING, BROKEN
3. Identify gaps
4. Populate Section 4 with both subsections

**Validation**:
- [ ] All requirements traced
- [ ] Status correct
- [ ] Gaps identified
- [ ] Section 4.1 table present
- [ ] Section 4.2 gap analysis present

**Auto-continue**

---

### Step 6: Generate Analysis Report

**Actions**:
1. Generate report content using language variable from Step 3
2. **CRITICAL**: Ensure all content matches the language specified in config.yaml
3. Fill all sections following template structure EXACTLY:
   - Section 1: Interpretation
   - Section 2: Scope Definition
   - Section 3: Anchor Index Chain (all 8 subsections)
   - Section 4: Complete Tracking Chain (both subsections)
4. **DO NOT** add extra sections beyond template
5. Write to `{project.task.path}/{project.task.filename.report}` with report_name="impact"
   (resolves to: tasks/{task-id}/impact_report.md)

**Validation**:
- [ ] Matches template structure exactly (4 major sections)
- [ ] All sections complete
- [ ] Language matches config.yaml (verify content language)
- [ ] Filename uses project.task.filename.report template
- [ ] File path uses project.task.path (task directory, not specs directory)
- [ ] No extra sections added

**Auto-continue**

---

### Step 6.5: Post-Generation Validation

**Actions**:
1. Read generated report file
2. **Language Validation**:
   - Check report header and title match language from config
   - Sample content verification (first paragraph of each section)
   - Confirm no language mixing
3. **Structure Validation**:
   - Count major sections (must be exactly 4)
   - Count Section 3 subsections (must be exactly 8)
   - Count Section 4 subsections (must be exactly 2)
   - Verify section titles match template
4. **Content Validation**:
   - All Trace IDs present
   - All tables present and properly formatted
   - Tracking chain complete

**Validation**:
- [ ] Report language matches config.yaml
- [ ] Report structure matches template (4:8:2 ratio)
- [ ] Section titles match template exactly
- [ ] All required content present
- [ ] No extra sections beyond template

**Auto-continue**

---

### Step 7: Stage Completion

**Output**:
```
=== Stage Completion: generate-impact-report ===

Task ID: <task-id>
Status: SUCCESS

Mode: Impact Analysis
Outputs:
- tasks/{task-id}/impact_report.md (from project.task.path and project.task.filename.report template)

Configuration Verified:
- Language: <language-from-config>
- Filename Template: project.task.filename.report = "{report_name}_report.md" (report_name="impact")
- File Location: project.task.path = "tasks/{task-id}" (one-time task output, not in specs directory)
- Template Structure: 4 major sections, 8 AIC subsections, 2 CTC subsections

Analysis Summary:
- Total Trace IDs: <count>
- Complete Chains: <count>
- Partial Chains: <count>
- Pending Chains: <count>
- Broken Chains: <count>

Validation Results:
- Template Structure: PASS
- Language Consistency: PASS
- Boundary Compliance: <count>/<total> passed
```

**Wait for confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

| Type | Config Path                                          | Resolved Path                                |
| ---- | ---------------------------------------------------- | -------------------------------------------- |
| task | `{project.task.path}/{project.task.filename.report}` | `tasks/{task-id}/impact_report-{task_id}.md` |

**Filename Template**: `{report_name}_report.md` where `{report_name}` = "impact"
**Note**: Report is a one-time task output, stored in task directory, not specs directory

### 5.2 Trace ID Summary

- **Extracted**: All Trace IDs from existing specs and code (no new IDs)

### 5.3 Language Configuration

- **Source**: `config.yaml` → `specs.language`
- **Application**: All report content MUST use this language
- **Validation**: Post-generation verification confirms consistency

---

## 6. VALIDATION

### 6.1 Success Criteria

- [ ] Report exists and parseable
- [ ] Report structure matches template EXACTLY (4 major sections)
- [ ] Section 3 has exactly 8 anchor index tables
- [ ] Section 4 has exactly 2 subsections
- [ ] Report language matches config.yaml exactly
- [ ] Trace ID format correct
- [ ] File path matches project.task.path/project.task.filename.report template (stored in task directory, not specs directory)
- [ ] Boundary rules pass
- [ ] AIC includes all spec types
- [ ] CTC includes all requirements
- [ ] Status correct, gaps identified
- [ ] No extra sections beyond template

### 6.2 Quality Gates

| Gate                     | Check Method                                                                                   | Pass Condition                                    |
| ------------------------ | ---------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| Template structure       | Count major sections from template and report                                                  | Both have exactly 4 sections                      |
| AIC completeness         | Count Section 3 subsections                                                                    | Exactly 8 tables present                          |
| CTC completeness         | Count Section 4 subsections                                                                    | Exactly 2 subsections present                     |
| Language consistency     | Read config, sample report content                                                             | Content matches config language                   |
| Language source          | Verify language variable origin                                                                | From config.yaml, not hardcoded                   |
| Trace ID format          | Validate against rules                                                                         | All valid                                         |
| Path compliance          | Verify file is in project.task.path and filename follows project.task.filename.report template | File in task directory, filename matches template |
| Boundary compliance      | Check all rules                                                                                | 100% pass                                         |
| Chain completeness       | Verify all requirements traced                                                                 | All traced                                        |
| Cross-reference validity | Verify bidirectional references                                                                | References valid                                  |
| Section title match      | Compare report vs template section titles                                                      | Exact match                                       |

### 6.3 Language Validation Process

1. **Read Configuration**: Extract `specs.language` value (any language code)
2. **Generate Content**: Use language variable for all content generation in that language
3. **Post-Generation Verification**:
   - Sample report header and section titles
   - Verify language matches config
   - Check for language mixing (should be consistent)
4. **Error on Mismatch**: If report language doesn't match config, fail validation

---

## 7. ERROR HANDLING

| Error Condition            | Action                      |
| -------------------------- | --------------------------- |
| config.yaml missing        | Abort                       |
| config.yaml invalid        | Abort                       |
| task.md missing            | Abort                       |
| Template missing           | Abort                       |
| Template structure invalid | Abort with structure error  |
| Language not set in config | Abort with config error     |
| Language empty in config   | Abort with config error     |
| Boundary load failed       | Abort                       |
| Spec files not found       | Report error, wait          |
| Source files not found     | Report error, wait          |
| Extraction failed          | Show error, wait            |
| Chain build failed         | Show error, wait            |
| Report structure mismatch  | Fail validation, retry      |
| Language mismatch detected | Fail validation, regenerate |
| Write failed               | Show error, wait            |
| Validation failed          | Show failures, wait         |

**Rollback**: Delete generated report file from project.task.path on validation failure (file is in task directory, not specs directory)

---

## 8. NOTES

- Analysis only: does not generate new specs or code
- File paths from config.yaml, no hardcoding
- **Language Enforcement**: Report language MUST match `specs.language` in config.yaml (any language code is supported)
- **Template structure MUST be validated before generation**
- **Language MUST be validated after generation**
- Auto-continue after steps, wait after stage completion
- Extracts existing Trace IDs, does not create new ones
- Supports spec-only or full-stack analysis
- Template structure is immutable (4:8:2 ratio)

---

## 9. Related Files

| File Type | Path                                               | Description                                                      |
| --------- | -------------------------------------------------- | ---------------------------------------------------------------- |
| Config    | skills/contract-coding/config.yaml                 | Skill configuration                                              |
| Boundary  | rules/base.md                                      | Base rules                                                       |
| Boundary  | rules/spec.md                                      | Spec rules                                                       |
| Boundary  | rules/test_code.md                                 | Test code rules                                                  |
| Boundary  | rules/source_code.md                               | Source code rules                                                |
| Boundary  | rules/refactor.md                                  | Refactor rules                                                   |
| Template  | templates/impact_template.md                       | Report template                                                  |
| Input     | task.md                                            | Task definition                                                  |
| Input     | {specs.path}/*.md                                  | Specs documents                                                  |
| Input     | {project.mode.single.source.path}/**/*             | Source files                                                     |
| Input     | {project.mode.single.tests.path}/**/*              | Test files                                                       |
| Output    | {project.task.path}/{project.task.filename.report} | Analysis report (report_name="impact", stored in task directory) |
