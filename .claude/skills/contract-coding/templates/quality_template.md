---
id: `{{task.id}}`
timestamp: `{{task.timestamp}}`
author: {{task.author}}
---

# Quality Report

## 1. Executive Summary

{{summary}}

**Overall Quality Score**: {{overall_score}}/100

**Metric Status**:
- Source Code Coverage: {{source_coverage_status}}
- Test Code Coverage: {{test_coverage_status}}
- Test Pass Rate: {{test_pass_rate_status}}
- Traceability Completeness: {{traceability_status}}

**Key Findings**:
{{key_findings}}

---

## 2. Items Below 100% Compliance

### 2.1 Non-Compliance Summary

| Category                | Total Items | Below 100% | Critical | High | Medium | Low |
| ----------------------- | ----------- | ---------- | -------- | ---- | ------ | --- |
| Source Coverage         | {{source_below_total}} | {{source_below_count}} | {{source_critical}} | {{source_high}} | {{source_medium}} | {{source_low}} |
| Test Coverage           | {{test_below_total}} | {{test_below_count}} | {{test_critical}} | {{test_high}} | {{test_medium}} | {{test_low}} |
| Test Pass Rate          | {{pass_below_total}} | {{pass_below_count}} | {{pass_critical}} | {{pass_high}} | {{pass_medium}} | {{pass_low}} |
| Traceability            | {{trace_below_total}} | {{trace_below_count}} | {{trace_critical}} | {{trace_high}} | {{trace_medium}} | {{trace_low}} |
| **Total Issues**        | **{{total_below}}** | **{{total_below_count}}** | **{{total_critical}}** | **{{total_high}}** | **{{total_medium}}** | **{{total_low}}** |

### 2.2 Detailed Non-Compliance Items

{{below_100_items}}

---

## 3. Source Code Coverage Analysis

### 3.1 Coverage by Specification Type

| Specification Type  | Total Items    | Implemented          | Coverage                 | Status                |
| ------------------- | -------------- | -------------------- | ------------------------ | --------------------- |
| SDS Design Elements | {{sds_total}}  | {{sds_implemented}}  | {{sds_coverage}}%        | {{sds_status}}        |
| CAS Constraints     | {{cas_total}}  | {{cas_implemented}}  | {{cas_coverage}}%        | {{cas_status}}        |
| CIS Decisions       | {{cis_total}}  | {{cis_implemented}}  | {{cis_coverage}}%        | {{cis_status}}        |
| CSS Elements        | {{css_total}}  | {{css_implemented}}  | {{css_coverage}}%        | {{css_status}}        |
| **Overall**         | {{spec_total}} | {{spec_implemented}} | **{{source_coverage}}%** | **{{source_status}}** |

### 3.2 Missing Implementations

{{missing_implementations}}

### 3.3 Orphan Code

{{orphan_code}}

---

## 4. Test Code Coverage Analysis

### 4.1 Coverage by Test Level

| Test Level                     | Total Test Cases      | Implemented                 | Coverage                  | Status                 |
| ------------------------------ | --------------------- | --------------------------- | ------------------------- | ---------------------- |
| Unit Tests (TEST-UNIT-*)       | {{unit_total}}        | {{unit_implemented}}        | {{unit_coverage}}%        | {{unit_status}}        |
| Integration Tests (TEST-INT-*) | {{integration_total}} | {{integration_implemented}} | {{integration_coverage}}% | {{integration_status}} |
| E2E Tests (TEST-E2E-*)         | {{e2e_total}}         | {{e2e_implemented}}         | {{e2e_coverage}}%         | {{e2e_status}}         |
| **Overall**                    | {{test_total}}        | {{test_implemented}}        | **{{test_coverage}}%**    | **{{test_status}}**    |

### 4.2 Missing Tests

{{missing_tests}}

### 4.3 Orphan Tests

{{orphan_tests}}

---

## 5. Test Execution Results

### 5.1 Pass Rate by Test Level

| Test Level        | Executed                 | Passed                 | Failed                 | Pass Rate                  | Status                      |
| ----------------- | ------------------------ | ---------------------- | ---------------------- | -------------------------- | --------------------------- |
| Unit Tests        | {{unit_executed}}        | {{unit_passed}}        | {{unit_failed}}        | {{unit_pass_rate}}%        | {{unit_pass_status}}        |
| Integration Tests | {{integration_executed}} | {{integration_passed}} | {{integration_failed}} | {{integration_pass_rate}}% | {{integration_pass_status}} |
| E2E Tests         | {{e2e_executed}}         | {{e2e_passed}}         | {{e2e_failed}}         | {{e2e_pass_rate}}%         | {{e2e_pass_status}}         |
| **Overall**       | {{total_executed}}       | {{total_passed}}       | {{total_failed}}       | **{{test_pass_rate}}%**    | **{{test_pass_status}}**    |

### 5.2 Failed Tests

{{failed_tests}}

### 5.3 Test Execution Time

{{test_execution_time}}

---

## 6. Traceability Analysis

### 6.1 Chain Completeness

| Chain Type               | Total Chains     | Complete            | Partial            | Pending            | Broken            | Completeness                   | Status                  |
| ------------------------ | ---------------- | ------------------- | ------------------ | ------------------ | ----------------- | ------------------------------ | ----------------------- |
| Requirement Traceability | {{total_chains}} | {{complete_chains}} | {{partial_chains}} | {{pending_chains}} | {{broken_chains}} | {{traceability_completeness}}% | {{traceability_status}} |

### 6.2 Broken Chains

{{broken_chains}}

### 6.3 Missing Trace Links

{{missing_trace_links}}

---

## 7. Recommendations

### 7.1 Priority Improvements

{{priority_improvements}}

### 7.2 Risk Assessment

{{risk_assessment}}

### 7.3 Effort Estimation

{{effort_estimation}}

---

## Appendix

### Generated Information

**Task ID**: {{task.id}}
**Timestamp**: {{task.timestamp}}
**Author**: {{task.author}}
**Language**: {{language}}
**Configuration**: {{config_file}}

### Thresholds Applied

**Source Coverage**:
- Pass: ≥ {{source_pass_threshold}}%
- Warning: ≥ {{source_warning_threshold}}%

**Test Coverage**:
- Pass: ≥ {{test_pass_threshold}}%
- Warning: ≥ {{test_warning_threshold}}%

**Test Pass Rate**:
- Pass: ≥ {{pass_rate_pass_threshold}}%
- Warning: ≥ {{pass_rate_warning_threshold}}%

**Traceability**:
- Pass: ≥ {{traceability_pass_threshold}}%
- Warning: ≥ {{traceability_warning_threshold}}%

---

**Report Generated**: {{generation_timestamp}}
**Report Version**: 1.0
