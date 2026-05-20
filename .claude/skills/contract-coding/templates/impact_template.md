---
id: `{{task.id}}`
timestamp: `{{task.timestamp}}`
Author: {{task.author}}
---

# Impact Analysis Report

## 1. Interpretation

{{input_interpretation}}

---

## 2. Scope Definition

### 2.1 Visible Scope

{{scope.visible}}

---

### 2.2 Expected Scope

{{scope.expected}}

---

## 3. Anchor Index Chain（AIC）

### 3.1 SRS Anchor Index

| Anchor ID | Requirement | Module | Trace Ref |
| --------- | ----------- | ------ | --------- |
{{anchor.srs_table}}

---

### 3.2 SDS Anchor Index

| Anchor ID | Component | Trace To SRS | Design Area |
| --------- | --------- | ------------ | ----------- |
{{anchor.sds_table}}

---

### 3.3 STS Anchor Index

| Anchor ID | Test Case | Trace To SRS | Trace To SDS | Test Type |
| --------- | --------- | ------------ | ------------ | --------- |
{{anchor.sts_table}}

---

### 3.4 CAS Anchor Index

| Anchor ID | Module | Trace To SRS | Trace To SDS | Layer |
| --------- | ------ | ------------ | ------------ | ----- |
{{anchor.cas_table}}

---

### 3.5 CIS Anchor Index

| Anchor ID | Decision | Trace To SRS | Trace To SDS | Trace To CAS | Domain |
| --------- | -------- | ------------ | ------------ | ------------ | ------ |
{{anchor.cis_table}}

---

### 3.6 CSS Anchor Index

| Anchor ID | Element Type | Trace To SDS | Trace To CAS | Trace To CIS | File/Class/Func |
| --------- | ------------ | ------------ | ------------ | ------------ | --------------- |
{{anchor.css_table}}

---

### 3.7 Test Code Anchor Index

| Anchor ID | Test File | Trace To STS | Trace To CSS | Trace To SRS | Test Layer |
| --------- | --------- | ------------ | ------------ | ------------ | ---------- |
{{anchor.test_code_table}}

---

### 3.8 Source Code Anchor Index

| Anchor ID | Source File | Trace To CSS | Trace To CAS | Trace To CIS | Trace To STS | Trace To SRS |
| --------- | ----------- | ------------ | ------------ | ------------ | ------------ | ------------ |
{{anchor.source_code_table}}

---

## 4. Complete Tracking Chain（CTC）

### 4.1 Tracking Chain

| Chain ID | SRS Anchor | SDS Anchor | STS Anchor | CAS Anchor | CIS Anchor | CSS Anchor | Test Anchor | Source Anchor | Status |
| -------- | ---------- | ---------- | ---------- | ---------- | ---------- | ---------- | ----------- | ------------- | ------ |
{{tracking_chain.table}}

**Status：**
- `COMPLETE`
- `PARTIAL`
- `PENDING`
- `BROKEN`

### 4.2 Chain Gap Analysis

{{tracking_chain.gaps}}
