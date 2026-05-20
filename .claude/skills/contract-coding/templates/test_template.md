---
id: {{meta.id}}
document: {{meta.title}}
version: {{version.version}}
status: {{version.status}}
author: {{version.author}}
created: {{version.date}}
updated: {{version.date}}
---

# Test Execution Report

> This document records the results of test execution against the Software Test Specification (STS).
>
> It provides traceability between test results and STS Test Case IDs.

---

## Change History

| Version             | Date             | Author             | Description     |
| ------------------- | ---------------- | ------------------ | --------------- |
| {{version.version}} | {{version.date}} | {{version.author}} | {{description}} |

---

## 1. Executive Summary

### 1.1 Test Execution Overview

**Test Execution Date:** {{test_date}}  
**Test Runner:** {{test_runner}}  
**Execution Mode:** {{execution_mode}}  
**Overall Status:** {{overall_status}}

### 1.2 Result Summary

| Test Layer  | Total                 | Passed                 | Failed                 | Pass Rate                  |
| ----------- | --------------------- | ---------------------- | ---------------------- | -------------------------- |
| Unit        | {{unit_total}}        | {{unit_passed}}        | {{unit_failed}}        | {{unit_pass_rate}}%        |
| Integration | {{integration_total}} | {{integration_passed}} | {{integration_failed}} | {{integration_pass_rate}}% |
| E2E         | {{e2e_total}}         | {{e2e_passed}}         | {{e2e_failed}}         | {{e2e_pass_rate}}%         |
| **Total**   | **{{total_count}}**   | **{{total_passed}}**   | **{{total_failed}}**   | **{{overall_pass_rate}}%** |

### 1.3 Code Coverage

| Metric            | Coverage               | Threshold               | Status              |
| ----------------- | ---------------------- | ----------------------- | ------------------- |
| Line Coverage     | {{line_coverage}}%     | {{line_threshold}}%     | {{line_status}}     |
| Branch Coverage   | {{branch_coverage}}%   | {{branch_threshold}}%   | {{branch_status}}   |
| Function Coverage | {{function_coverage}}% | {{function_threshold}}% | {{function_status}} |

---

## 2. Unit Test Results

### 2.1 Unit Test Execution

**Test Framework:** {{unit_framework}}  
**Test Directory:** {{unit_test_dir}}  
**Test Count:** {{unit_total}}  
**Duration:** {{unit_duration}}

### 2.2 Unit Test Cases

#### {{test_case.id}}

**Test File:** {{test_file}}  
**Test Name:** {{test_name}}  
**STS Reference:** {{sts_reference}}  
**Result:** {{result}}  
**Duration:** {{duration}}ms

**Error Message (if failed):**
```
{{error_message}}
```

---

## 3. Integration Test Results

### 3.1 Integration Test Execution

**Test Framework:** {{integration_framework}}  
**Test Directory:** {{integration_test_dir}}  
**Test Count:** {{integration_total}}  
**Duration:** {{integration_duration}}

### 3.2 Integration Test Cases

#### {{test_case.id}}

**Test File:** {{test_file}}  
**Test Name:** {{test_name}}  
**STS Reference:** {{sts_reference}}  
**Result:** {{result}}  
**Duration:** {{duration}}ms

**Error Message (if failed):**
```
{{error_message}}
```

---

## 4. E2E Test Results

### 4.1 E2E Test Execution

**Test Framework:** {{e2e_framework}}  
**Test Directory:** {{e2e_test_dir}}  
**Test Count:** {{e2e_total}}  
**Duration:** {{e2e_duration}}

### 4.2 E2E Test Cases

#### {{test_case.id}}

**Test File:** {{test_file}}  
**Test Name:** {{test_name}}  
**STS Reference:** {{sts_reference}}  
**Result:** {{result}}  
**Duration:** {{duration}}ms

**Error Message (if failed):**
```
{{error_message}}
```

---

## 5. Failure Analysis

### 5.1 Failed Tests Summary

| STS Reference     | Test Name     | Failure Reason     | Retry Count     |
| ----------------- | ------------- | ------------------ | --------------- |
| {{sts_reference}} | {{test_name}} | {{failure_reason}} | {{retry_count}} |

### 5.2 Failure Patterns

{{failure_patterns}}

### 5.3 Recommendations

{{recommendations}}

---

## 6. Traceability

### 6.1 STS Coverage

**STS Document Reference:** {{sts_reference}}
**Total Test Cases in STS:** {{sts_total}}
**Traced Test Cases:** {{traced_count}}
**Coverage Rate:** {{coverage_rate}}%

---

## 7. Test Environment

### 7.1 System Configuration

**OS:** {{os}}  
**Node.js / Python Version:** {{runtime_version}}  
**Database:** {{database}}  
**External Services:** {{external_services}}

### 7.2 Test Execution Environment

**Environment Variables:**
```
{{environment_variables}}
```

**Dependencies:**
```
{{dependencies}}
```

---

## 8. Appendix: Detailed Test Logs

### 8.1 Unit Test Log

```
{{unit_test_log}}
```

### 8.2 Integration Test Log

```
{{integration_test_log}}
```

### 8.3 E2E Test Log

```
{{e2e_test_log}}
```

---

## 9. Sign-off

**Prepared by:** {{prepared_by}}  
**Date:** {{sign_off_date}}  
**Status:** {{sign_off_status}}

**Approval (if required):**
- [ ] QA Lead
- [ ] Project Manager
- [ ] Technical Lead

---

## 10. Notes

{{notes}}
