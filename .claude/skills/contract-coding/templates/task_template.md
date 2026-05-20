---
id: `task-id`
created: `timestamp`
author: `author`
---

# Task Execution Record

## 1. COMMAND INFO

### 1.1 Command

**Command ID**: `<command-id>`

**Command Name**: `<display-name>`

### 1.2 Execution Stage

**Flow**: `build-context` → `<execution-stage-definition>`

**Stage(s)** (from config.yaml):
- build-context
- `<stage-id-1>`
- `<stage-id-2>`
- ...

### 1.3 Execution Rules

**Rule File(s)** (from config.yaml):
- `<rule-file-1>`
- `<rule-file-2>`
- ...

**Rule Files List**:

| Rule File       | Full Path                                       |
| --------------- | ----------------------------------------------- |
| `<rule-file-1>` | `skills/contract-coding/rules/<rule-file-1>.md` |
| `<rule-file-2>` | `skills/contract-coding/rules/<rule-file-2>.md` |
| ...             | ...                                             |

---

## 2. REQUEST

### 2.1 Prompt

```
<prompt/goal/objective>
```

### 2.2 Parameters

| Parameter | Value |
| --------- | ----- |
| `--<>`    | `<>`  |

---

## 3. CONFIGURATION

### 3.1 Config File Location

`skills/contract-coding/config.yaml`

### 3.2 Config Values

```yaml
project:
  paths:
    specs_dir: "<value>"
    source_dir: "<value>"
    tests_dir: "<value>"

  language:
    specs: "<value>"
    source: "<value>"
    test: "<value>"

command_stages:
  <command-id>:
    stages:
      - build-context
      - <stage-id-1>
      - <stage-id-2>
    rules:
      - <rule-id-1>
      - <rule-id-2>

<other_config_values>
```

---

## 4. OUTPUT STRUCTURE

### 4.1 Task Files

| File         | Path                                            | Description      |
| ------------ | ----------------------------------------------- | ---------------- |
| task.md      | `task/{task-id}/task.md`                        | This file        |
| boundary.md  | `task/{task-id}/boundary.md`                    | Boundary rules   |
| Rule file(s) | `skills/contract-coding/rules/<rule-file-1>.md` | Execution rule 1 |
| Rule file(s) | `skills/contract-coding/rules/<rule-file-2>.md` | Execution rule 2 |
| ...          | ...                                             | ...              |

### 4.2 Expected Outputs

| Type | Path                     | Description            |
| ---- | ------------------------ | ---------------------- |
| spec | `specs/<spec-name>.md`   | Specification document |
| code | `src/UserAuth.ts`        | Source code (example)  |
| test | `tests/UserAuth.test.ts` | Test code (example)    |
