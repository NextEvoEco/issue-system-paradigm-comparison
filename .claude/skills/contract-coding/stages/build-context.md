---
id: "build-context"
version: "2.1"
est_token_cost: 1500
depends_on:
  - "config.yaml"
  - "templates/task_template.md"
  - "templates/boundary_template.md"
---

# Build Context Stage

## 1. PURPOSE

Generate task.md and boundary.md as single source of truth for all execution stages.

---

## 2. INPUTS

### 2.1 Syntax

```bash
/stage build-context --task-id <task-id> --command <command-id>
```

### 2.2 Parameters

| Parameter   | Type   | Required | Default         | Description                |
| ----------- | ------ | -------- | --------------- | -------------------------- |
| `--task-id` | string | Yes      | -               | Task identifier            |
| `--command` | string | Yes      | -               | Command ID being executed  |
| `--prompt`  | string | No       | `<user-prompt>` | User prompt/goal/objective |

### 2.3 Preconditions

- config.yaml exists and parseable
- Templates exist: task_template.md, boundary_template.md
- Task ID is valid and unique
- Rule files exist under skills/contract-coding/rules/
- Language setting configured in config.yaml (specs.language)

### 2.4 Configuration

Config: `skills/contract-coding/config.yaml`

```yaml
specs:
  path: "specs"
  language: "zh-TW"  # Supported: en, zh-TW, zh-CN, ja, ko, es, fr, de, pt, ru, ar, hi, it, nl, pl, tr, vi, th, id

project:
  mode:
    type: "fullstack"  # fullstack | frontend | backend | separated
    single:
      source:
        path: "src"
        language: "typescript"
      tests:
        path: "tests"
        language: "vitest"
  task:
    path: "tasks"
```

**Language Configuration**: Content language in task.md and boundary.md is determined by `specs.language` in config.yaml (any language code is supported).

---

## 3. STEPS

### Step 1: Initialize

**Actions**:
1. Read config.yaml
2. Read templates: task_template.md, boundary_template.md
3. Validate task ID
4. Get rule files from config.yaml → command_stages.<command-id>.rules
5. Validate all rule files exist
6. Create task/{task-id}/ directory

**Validation**:
- [ ] Config and templates exist
- [ ] Task ID is unique
- [ ] Command ID exists in config.yaml
- [ ] All rule files exist

**Auto-continue**

---

### Step 2: Generate task.md

**Actions**:
1. Get command stages and rule files from config.yaml
2. Validate all rule files exist and readable
3. **CRITICAL**: Read language setting from config.yaml → specs.language
4. Fill task_template.md:
   - Metadata: task-id, command, author, timestamp
   - Command Info: stages, rule files
   - Rule Files List: full paths and filenames
   - Request: prompt (with file content if path)
   - Config: relevant config values (including language setting)
5. Write task/{task-id}/task.md using the language determined by config

**Validation**:
- [ ] task.md created
- [ ] All sections filled
- [ ] All rule files exist and readable
- [ ] Language setting read from config.yaml
- [ ] Content generated matches configured language

**Auto-continue**

---

### Step 3: Generate boundary.md

**Actions**:
1. Read task.md to get command ID and execution stages
2. For each execution stage:
   - Read stages/<stage-id>.md if exists
   - Extract CONTRACT section or create placeholder
3. Compile into boundary_template.md structure:
   - For each stage: Visible, Expected, Actual Scope
   - boundary.md contains ONLY scope information, NO rules
4. Write task/{task-id}/boundary.md

**Validation**:
- [ ] boundary.md created
- [ ] All execution stages included with scope sections
- [ ] No rule content included

**Auto-continue**

---

### Step 4: Complete

**Output**:
```
=== Stage Completion: build-context ===

Task ID: <task-id>
Command: <command-id>
Status: SUCCESS

Outputs:
- task/<task-id>/task.md
- task/<task-id>/boundary.md

Execution Stages: <count>
Next: <first-execution-stage>
```

**Wait for confirmation**

---

## 4. OUTPUTS

| Type     | Path                       | Description        |
| -------- | -------------------------- | ------------------ |
| task     | task/<task-id>/task.md     | Execution record   |
| boundary | task/<task-id>/boundary.md | Compiled contracts |

---

## 5. VALIDATION

### 5.1 Success Criteria

- [ ] task.md and boundary.md exist
- [ ] All execution stages included
- [ ] All rule files exist and accessible
- [ ] Language matches specs.language

### 5.2 Quality Gates

| Gate                  | Check Method        | Pass Condition      |
| --------------------- | ------------------- | ------------------- |
| Task completeness     | Verify all sections | All sections filled |
| Boundary completeness | Count stages        | All stages present  |
| Rule references       | Check file paths    | Files exist         |

---

## 6. ERROR HANDLING

| Error             | Action                     |
| ----------------- | -------------------------- |
| Config missing    | Abort                      |
| Template missing  | Abort                      |
| Task ID duplicate | Suggest new ID, abort      |
| Command not found | Report error, abort        |
| Rule file missing | Report missing file, abort |
| Stage missing     | Report missing file        |
| Write failed      | Show error, wait           |

---

## 7. DESIGN NOTES

### 7.1 Single Source of Truth

Execution stages **only** read:
- task/{task-id}/task.md - command info, request, config
- task/{task-id}/boundary.md - compiled contracts
- skills/contract-coding/rules/<rule-file>.md - execution rules

### 7.2 Token Optimization

Strategies:
- Minimal step descriptions (detailed logic in stage docs)
- No inline config examples (reference task.md)
- No template structures (reference template files)
- Shared validation logic
- Rule files referenced by path, not duplicated

**boundary.md Structure** (per stage):
```
## <stage-id>

### Visible Scope
Trace IDs: <list>

### Expected Scope
Trace IDs: <list>

### Actual Scope
Trace IDs: <to be filled after execution>
```

**IMPORTANT**: boundary.md contains ONLY scope information. NO rule content or rule file references.

### 7.3 Language Settings

- Command Name: Always English
- Content language: From specs.language (any language code supported)
- **Language Enforcement**: Content language in generated task.md and boundary.md MUST match `specs.language` in config.yaml (any language code is supported)

---

## 8. RELATED FILES

| Type     | Path                               | Role                  |
| -------- | ---------------------------------- | --------------------- |
| Config   | skills/contract-coding/config.yaml | Stages, rules         |
| Template | templates/task_template.md         | task.md structure     |
| Template | templates/boundary_template.md     | boundary.md structure |
| Output   | task/{task-id}/task.md             | Context source        |
| Output   | task/{task-id}/boundary.md         | Contract source       |
| Rules    | skills/contract-coding/rules/*.md  | Execution rules       |
