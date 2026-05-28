---
id: `{{task.id}}`
timestamp: `{{task.timestamp}}`
Author: {{task.author}}
---

# Task Boundary Record

## {{stage.name}}

### Visible Scope

This scope defines what is currently visible/in-scope for this stage execution.

**Trace IDs**:
```
{{stage.scope.visible}}
```

---

### Expected Scope

This scope defines what should be produced/completed by this stage.

**Trace IDs**:
```
{{stage.scope.expected}}
```

---

### Actual Scope

This scope defines what was actually produced/completed during stage execution.

Each trace ID should be annotated with its change nature: `[create]`, `[update]`, or `[delete]`.

**Trace IDs**:
```
{{stage.scope.actual}}
```

**Format Examples**:
- `[create]` `trace-id-1` - Newly created trace
- `[update]` `trace-id-2` - Modified existing trace
- `[delete]` `trace-id-3` - Removed trace

---

**IMPORTANT**: This boundary.md file contains ONLY scope information. All rule files and their content are referenced in task.md, not duplicated here.

---
