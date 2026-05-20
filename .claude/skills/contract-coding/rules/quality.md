# Quality Rules

## Rule Set Information

**Title**: Quality Analysis Rules
**Version**: 1.0
**Extends**: rules/base.md

## Purpose

Define quality-specific rules for quality report generation, ensuring accuracy, completeness, and consistency of coverage calculations and traceability analysis.

## Rules

### QUAL-COV-C01: Coverage Calculation Correctness

**MUST**: Coverage calculations MUST be mathematically correct using the specified formulas.

**Requirements**:
- Source Code Coverage = (Implemented Spec Items / Total Spec Items) × 100%
- Test Code Coverage = (Implemented Test Cases / Total Test Cases) × 100%
- Test Pass Rate = (Passed Tests / Total Executed Tests) × 100%
- Traceability Completeness = (Complete Chains / Total Chains) × 100%

**Validation**:
- Verify numerator and denominator are correct
- Ensure percentage is calculated correctly
- Round to 2 decimal places if needed

**Violations**:
- Calculation errors
- Incorrect formula application
- Missing or incorrect denominators

---

### QUAL-COV-C02: Coverage Completeness

**MUST**: Coverage MUST include all spec artifacts defined in the project scope.

**Requirements**:
- Include all SDS design elements (SDS-DES-*)
- Include all CAS constraints (CAS-AC-*, CAS-DC-*, CAS-TC-*, CAS-IC-*, CAS-INT-*)
- Include all CIS decisions (DC-*)
- Include all CSS elements (PK-*, CL-*, FN-*, FL-*)
- Include all STS test cases (STS-TC-*)

**Validation**:
- All spec types are scanned
- No spec artifacts are excluded
- Trace IDs are correctly counted

**Violations**:
- Missing spec types
- Incomplete Trace ID extraction
- Selective artifact inclusion

---

### QUAL-TR-C01: Trace ID Extraction Completeness

**MUST**: Trace ID extraction MUST be complete and accurate across all specification and code files.

**Requirements**:
- Extract all Trace IDs from specification documents
- Extract all Trace IDs from source code files
- Extract all Trace IDs from test code files
- Maintain format consistency
- Validate Trace ID patterns

**Validation**:
- All files in scope are scanned
- Trace ID format is validated
- No duplicate or missing IDs
- Cross-reference verification

**Violations**:
- Incomplete file scanning
- Invalid Trace ID format
- Missing Trace IDs
- Duplicate Trace IDs

---

### QUAL-REP-C01: Report Template Structure Compliance

**MUST**: Quality report MUST match the template structure EXACTLY.

**Requirements**:
- Report must have exactly 6 major sections (English titles)
- Section 1: Executive Summary
- Section 2: Source Code Coverage Analysis
- Section 3: Test Code Coverage Analysis
- Section 4: Test Execution Results
- Section 5: Traceability Analysis
- Section 6: Recommendations

**Validation**:
- Section count matches template (6 sections)
- Section titles are in English
- No extra sections added
- No sections removed

**Violations**:
- Incorrect section count
- Missing sections
- Extra sections
- Non-English section titles

---

### QUAL-REP-C02: Report Language Consistency

**MUST**: Report content language MUST match `config.project.language.specs` setting.

**Requirements**:
- All content (except section titles) uses the language specified in config
- Language consistency across all sections
- No language mixing within sections
- Language codes: en, zh-TW, zh-CN

**Validation**:
- Read language from config.yaml
- Verify report content language matches
- Check for language consistency
- Validate language codes are supported

**Violations**:
- Language mismatch with config
- Language mixing within sections
- Unsupported language codes
- Hardcoded language values

---

## Quality Metrics

### Coverage Thresholds

Apply thresholds from `config.quality.thresholds`:

**Source Code Coverage**:
- PASS: ≥ pass threshold (default 80%)
- WARNING: ≥ warning threshold (default 60%) and < pass threshold
- FAIL: < warning threshold

**Test Code Coverage**:
- PASS: ≥ pass threshold (default 90%)
- WARNING: ≥ warning threshold (default 70%) and < pass threshold
- FAIL: < warning threshold

**Test Pass Rate**:
- PASS: ≥ pass threshold (default 95%)
- WARNING: ≥ warning threshold (default 85%) and < pass threshold
- FAIL: < warning threshold

**Traceability Completeness**:
- PASS: ≥ pass threshold (default 95%)
- WARNING: ≥ warning threshold (default 80%) and < pass threshold
- FAIL: < warning threshold

---

## Enforcement

### Rule Application

These rules are applied during:
- Quality report generation stage
- Coverage calculation validation
- Report structure validation
- Language consistency validation

### Rule Violation Handling

**Violation Types**:
- **Critical**: Calculation errors, missing spec artifacts → Fail report generation
- **Warning**: Language inconsistencies, template deviations → Warn and continue
- **Info**: Threshold configuration issues → Log and continue

---

## Dependencies

**Extends**: rules/base.md
**Related Rules**:
- rules/spec.md (for Trace ID format validation)
- rules/test_code.md (for test coverage validation)
- rules/source_code.md (for source coverage validation)

---

## Version History

**1.0** (2026-05-14): Initial version for quality analysis mode implementation
