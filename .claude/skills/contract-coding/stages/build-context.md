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
project:
  task:
    path: "tasks/{task-id}"
    filename:
      task: "task.md"
      boundary: "boundary.md"

specs:
  language: "en"  # Content language for task.md and boundary.md
```

**Language Configuration**: Content language in task.md and boundary.md is **determined by `specs.language`** (any language code is supported).
**Path Resolution**: `{path}/{filename.task}` and `{path}/{filename.boundary}` after variable substitution.

---

## 3. STEPS

### Step 1: Initialize

**Actions**:
1. Read config.yaml
2. Read templates: task_template.md, boundary_template.md
3. Validate task ID
4. Validate all rule files exist
5. **CRITICAL**: Get task config from config.yaml:
   - Read `project.task.path`
   - Read `project.task.filename.task`
   - Read `project.task.filename.boundary`
6. Substitute variables: {task-id}, {date}, {time}, {session-id}
7. Create directory from substituted path

**Validation**:
- [ ] Config and templates exist
- [ ] Task ID is unique
- [ ] All rule files exist
- [ ] Task path config exists in config.yaml
- [ ] Variable substitution successful

**Auto-continue**

---

### Step 2: Generate task.md

**Actions**:
1. Get command stages and rule files from command description
2. Validate all rule files exist and readable
3. **CRITICAL**: Read language setting from config.yaml → specs.language → **determines content language in task.md**
4. Fill task_template.md:
   - Metadata: task-id, command, author, timestamp
   - Command Info: stages, rule files
   - Rule Files List: full paths and filenames
   - Request: prompt (with file content if path)
   - Config: relevant config values (including language setting)
5. **CRITICAL**: Write to `{project.task.path}/{project.task.filename.task}` after variable substitution

**Validation**:
- [ ] Task file created at resolved path
- [ ] All sections filled
- [ ] All rule files exist and readable
- [ ] **Language setting read from config.yaml** → determines content language
- [ ] **Content generated matches specs.language setting**

**Auto-continue**

---

### Step 3: Generate boundary.md

**Actions**:
1. Read task file from `{project.task.path}/{project.task.filename.task}` to get command ID and execution stages
2. For each execution stage:
   - Read stages/<stage-id>.md if exists
   - Extract CONTRACT section or create placeholder
3. Compile into boundary_template.md structure:
   - For each stage: Visible, Expected, Actual Scope
   - boundary.md contains ONLY scope information, NO rules
   - **Content language follows specs.language from config.yaml**
4. **CRITICAL**: Write to `{project.task.path}/{project.task.filename.boundary}` after variable substitution

**Validation**:
- [ ] Boundary file created at resolved path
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

Config Resolution:
- Path: <substituted-path>
- Task file: <substituted-task-filename>
- Boundary file: <substituted-boundary-filename>

Outputs:
- <full-task-path>
- <full-boundary-path>

Execution Stages: <count>
Next: <first-execution-stage>
```

**Wait for confirmation**

---

## 4. OUTPUTS

| Type     | Path Format                                            | Description        |
| -------- | ------------------------------------------------------ | ------------------ |
| task     | `{project.task.path}/{project.task.filename.task}`     | Execution record   |
| boundary | `{project.task.path}/{project.task.filename.boundary}` | Compiled contracts |

---

## 5. VALIDATION

### 5.1 Success Criteria

- [ ] Task and boundary files exist at resolved paths
- [ ] All execution stages included
- [ ] All rule files exist and accessible
- [ ] **Content language matches specs.language from config.yaml**
- [ ] Variable substitution successful

### 5.2 Quality Gates

| Gate                  | Check Method        | Pass Condition      |
| --------------------- | ------------------- | ------------------- |
| Task completeness     | Verify all sections | All sections filled |
| Boundary completeness | Count stages        | All stages present  |
| Rule references       | Check file paths    | Files exist         |

---

## 6. ERROR HANDLING

| Error                        | Action                       |
| ---------------------------- | ---------------------------- |
| Config missing               | Abort                        |
| Template missing             | Abort                        |
| Task ID duplicate            | Suggest new ID, abort        |
| Command not found            | Report error, abort          |
| Rule file missing            | Report missing file, abort   |
| Stage missing                | Report missing file          |
| Task path config missing     | Report missing config, abort |
| Variable substitution failed | Show error, abort            |
| Directory creation failed    | Show error, abort            |
| Write failed                 | Show error, wait             |

---

## 7. DESIGN NOTES

### 7.1 Single Source of Truth

Execution stages **only** read:
- `{project.task.path}/{project.task.filename.task}` - command info, request, config
- `{project.task.path}/{project.task.filename.boundary}` - compiled contracts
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
- **Content Language**: **MUST match `specs.language` from config.yaml**
- **Generated Files**: Both task.md and boundary.md content language **determined by `specs.language`**
- **Enforcement**: Content language in generated files **MUST match** config setting

---

## 8. RELATED FILES

| Type     | Path                                                   | Role                  |
| -------- | ------------------------------------------------------ | --------------------- |
| Config   | skills/contract-coding/config.yaml                     | Stages, rules, paths  |
| Template | templates/task_template.md                             | task.md structure     |
| Template | templates/boundary_template.md                         | boundary.md structure |
| Output   | `{project.task.path}/{project.task.filename.task}`     | Context source        |
| Output   | `{project.task.path}/{project.task.filename.boundary}` | Contract source       |
| Rules    | skills/contract-coding/rules/*.md                      | Execution rules       |
