---
id: "generate-test-code"
version: "2.1"
est_token_cost: 15000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/test_code.md"
  - "task/{task_id}/task.md"
  - "task/{task_id}/boundary.md"
---

# Generate Test Code Stage

## 1. PURPOSE

Analyze specifications and test code, generate/update tests across three levels (unit, integration, e2e) with comprehensive mock implementations to ensure 100% test executability.

**Mock-First Strategy**: Generate complete mock implementations alongside tests to ensure tests can run immediately without requiring production source code.

---

## 2. INPUTS

### 2.1 Syntax

```bash
/stage generate-test-code --task-id <task-id> [--file <path>] [--prompt <text>]
```

### 2.2 Parameters

| Parameter   | Type   | Required | Default | Description                  |
| ----------- | ------ | -------- | ------- | ---------------------------- |
| `--task-id` | string | Yes      | -       | Task identifier              |
| `--file`    | string | No       | -       | Existing test file to modify |
| `--prompt`  | string | No       | -       | User prompt/goal description |

### 2.3 Preconditions

- config.yaml exists
- task.md and boundary.md exist
- build-context complete
- Specs exist (SRS, SDS, STS)

### 2.4 Configuration

**From config.yaml**:

**Project Type**:
```yaml
project:
  mode:
    type: "fullstack"  # fullstack | frontend | backend | separated
```

**Target Parameter**:
```yaml
target: "full"  # full | frontend | backend
```

**Mock Structure** (MUST READ):
```yaml
# Determine Mock structure based on mode
IF mode IN ["fullstack", "frontend", "backend"]:
  mock_dir = config.mock.single.directory
  mock_files = config.mock.single.files

IF mode == "separated":
  frontend_mock_dir = config.mock.frontend.directory
  backend_mock_dir = config.mock.backend.directory
  frontend_mock_files = config.mock.frontend.files
  backend_mock_files = config.mock.backend.files
```

**Test Retry Config** (MUST READ):
```yaml
retry_config = config.test.retry
# Reference retry configuration during test execution
```

**Test Hierarchy**:
- Unit: `tests/unit/*.unit.test.*` (mocked, fast)
- Integration: `tests/integration/*.integration.test.*` (real/test deps, moderate)
- E2E: `tests/e2e/*.e2e.test.*` (production-like, slow)
- Trace ID prefix determined by base_format.prefix

---

## 3. CONTRACT

### 3.1 Rules

Comply with `rules/base.md` (BD, CN, TR, AR) and `rules/test_code.md` (TI).

### 3.2 Scope

**Included**:
- Generate tests: unit (mocked, fast), integration (mock app, moderate), e2e (mock app + browser, slow)
- **Generate comprehensive mock implementations**:
  - `tests/mocks/database.*` - Complete mock database with CRUD operations
  - `tests/mocks/services.*` - Mock service implementations
  - `tests/mocks/middleware.*` - Mock middleware implementations
  - `tests/mocks/app.*` - Mock web framework app with routes
  - `tests/setup.*` - Test framework configuration with mock setup
- Assign Trace IDs: TEST-UNIT-*, TEST-INT-*, TEST-E2E-*
- Ensure test integrity, update boundary.md Actual Scope
- **Ensure 100% test executability** using generated mocks

**Excluded**: Source code generation, test execution, production code modification

---

## 4. STEPS

### Step 1: Pre-flight Check

**Actions**:
1. Read config.yaml for project type, test framework, mock structure
2. Verify files exist (task.md, boundary.md, specs)
3. Validate target parameter

**MUST EXECUTE: Target Parameter Validation**:
```yaml
mode = config.project.mode.type
target = parameters.target OR "full"

# Valid combinations
valid_combinations = {
  fullstack:  ["full", "frontend", "backend"],
  frontend:  ["full", "frontend"],
  backend:   ["full", "backend"],
  separated: ["full", "frontend", "backend"]
}

IF target NOT IN valid_combinations[mode]:
  IF mode == "frontend" AND target == "backend":
    ERROR "target='backend' is incompatible with mode='frontend'.
           frontend projects have no backend component.
           Allowed target values: full, frontend"

  IF mode == "backend" AND target == "frontend":
    ERROR "target='frontend' is incompatible with mode='backend'.
           backend projects have no frontend component.
           Allowed target values: full, backend"

# Resolve scope
IF target == "full":
  IF mode == "fullstack" OR mode == "separated":
    scope = ["frontend", "backend"]
  ELSE IF mode == "frontend":
    scope = ["frontend"]
  ELSE IF mode == "backend":
    scope = ["backend"]
ELSE:
  scope = [target]
```

**Validation**: Config valid, files exist, framework determined, target validated

**Auto-continue**

---

### Step 2: Load Boundary and Specifications

**Actions**:
1. Read boundary.md, parse MUST/MUST_NOT
2. Read specs (STS primary, SRS for e2e, SDS for unit/integration)
3. Map Trace IDs to test levels

**Validation**: Boundary loaded, specs exist, Trace IDs mapped

**Auto-continue**

---

### Step 3: Analyze Existing Tests

**Actions**:
1. Scan all three test directories
2. Map existing tests to Trace IDs
3. Identify gaps at each level

**Validation**: All analyzed, gaps documented

**Auto-continue**

---

### Step 4: Generate Mock Implementations

**Actions**:

Generate comprehensive mock implementations in `tests/mocks/` directory:

**Mock Database** (`tests/mocks/database.*`):
- MockDatabase class/interface with in-memory storage
- CRUD operations for all data tables defined in SDS
- Query methods with filtering and searching
- Transaction simulation
- Cascade delete simulation
- Implementation adapts to project language

**Mock Services** (`tests/mocks/services.*`):
- All services defined in SDS with complete mock implementations
- Authentication service: credential validation, session management
- Business logic services: CRUD operations, validation, filtering, searching
- Implementation adapts to project language

**Mock Middleware** (`tests/mocks/middleware.*`):
- Authentication middleware: session validation
- Error handling middleware: error response generation
- Request/response logging middleware
- Implementation adapts to project language

**Mock Web Framework App** (`tests/mocks/app.*`):
- Web framework app setup with routes (language-specific framework)
- Session configuration
- Route handlers for all endpoints
- Framework adapts to project language:
  - TypeScript/JavaScript: Express, Fastify, Koa
  - Python: Flask, Django, FastAPI
  - Go: Gin, Echo, Chi
  - Java: Spring Boot, Javalin
  - C#: ASP.NET Core

**Validation**:
- All mocks provide complete implementations (not just stubs)
- Mocks match SDS interface definitions
- Mocks support all test scenarios from STS
- Mocks are importable and usable by test files
- Mock implementations use language-appropriate patterns

**Auto-continue**

**Actions**:

### Step 5: Generate Test Code

**MUST EXECUTE: Trace ID Generation**:

Generate Trace IDs for test cases using standard format:

- **Unit Tests**: `TEST-UNIT-{sequence}` (e.g., TEST-UNIT-001, TEST-UNIT-002)
- **Integration Tests**: `TEST-INT-{sequence}` (e.g., TEST-INT-001, TEST-INT-002)
- **E2E Tests**: `TEST-E2E-{sequence}` (e.g., TEST-E2E-001, TEST-E2E-002)

**Example Output**:
```
# Single language project
TEST-UNIT-001
TEST-INT-001
TEST-E2E-001

# Separated project
TEST-FE-UNIT-001
TEST-FE-INT-001
TEST-BE-UNIT-001
TEST-BE-INT-001
```

**Actions**:

**Unit Tests** (tests/unit/*.unit.test.*):
- Import mocks from `tests/mocks/` using language-specific import syntax
- Test individual functions in isolation
- Fast execution (milliseconds)
- Trace IDs: generated using format_template
- Reference SDS design elements

**Integration Tests** (tests/integration/*.integration.test.*):
- Import mock app and database from `tests/mocks/` using language-specific import syntax
- Test component interactions with mock implementations
- Moderate execution (seconds)
- Trace IDs: generated using format_template
- Reference SDS interactions + STS integration cases

**E2E Tests** (tests/e2e/*.e2e.test.*):
- Import mock app for browser automation (Playwright, Selenium, Cypress, etc.)
- Test complete user workflows with browser automation
- Longer execution (minutes)
- Trace IDs: generated using format_template
- Reference SRS functional requirements

**Test Integrity** (all levels):
- No production code modification
- Scope matches declaration
- Appropriate Trace ID prefixes
- **All tests use generated mocks to ensure executability**

**Validation**: Framework conventions match, Trace IDs correct (follow format), MUST/TI rules pass, **all tests can run without source code**

**Auto-continue**

---

### Step 6: Update Boundary Actual Scope

**Actions**:
1. Read boundary.md
2. Add Trace IDs by test level
3. Add generated mock files to Actual Scope
4. Document files created/modified
5. Update coverage metrics
6. Document deviations
7. Save boundary.md

**Validation**: Actual Scope updated, Trace IDs listed, mock files documented, metrics updated

**Auto-continue**

---

### Step 6.5: STS Document Output (Optional)

**MUST EXECUTE: STS Document Naming Rules**:

```yaml
# Generate corresponding STS document based on target parameter

# Single test level
IF test-level == "unit":
  sts_file = "sts-unit.md"
IF test-level == "integration":
  sts_file = "sts-integration.md"
IF test-level == "e2e":
  sts_file = "sts-e2e.md"

# Full test
IF test-level == "full":
  sts_file = "sts.md"  # Includes all test levels

# Separated project additional rules
IF mode == "separated":
  IF target == "frontend":
    sts_file = "sts-frontend.md"
  IF target == "backend":
    sts_file = "sts-backend.md"
  IF target == "full":
    sts_file = "sts.md"  # Includes both frontend and backend
```

**MUST EXECUTE: STS Document Content Adjustment**:

```yaml
# STS document content adjusted based on target and test-level

# 1. Title: Specify test scope
title = "Test Specification - {mode} - {target} - {test-level}"

# 2. Test case list: Only include test cases in specified scope

# 3. Trace ID prefix: According to naming rules

# 4. Trace ID format description
trace_id_format_section = """
## Trace ID Format

Trace IDs follow standard format: {prefix}-{level}-{sequence}

- prefix: TEST (or TEST-FE, TEST-BE for separated projects)
- level: UNIT | INT | E2E
- sequence: 3-digit sequence number (001-999)
"""
```

**Actions**:
1. Determine STS document name based on target and test-level
2. Generate corresponding STS document content
3. Include Trace ID format description
4. Write to specs/ directory

**Validation**: STS document name is correct, content matches parameter scope, Trace ID format description is complete

**Auto-continue**

---

### Step 7: Stage Completion

**Output**:
```
=== Stage Completion: generate-test-code ===

Task ID: <task-id>
Status: SUCCESS

Outputs:
- tests/unit/*.unit.test.*
- tests/integration/*.integration.test.*
- tests/e2e/*.e2e.test.*
- tests/mocks/*.*
- tests/setup.*
- task/boundary.md

Test Coverage:
- Unit: <count> tests
- Integration: <count> tests
- E2E: <count> tests

Trace IDs:
- TEST-UNIT: <count>
- TEST-INT: <count>
- TEST-E2E: <count>

Boundary Compliance: PASSED
Test Integrity: PASSED
Mock Completeness: PASSED
```

**Wait for confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

```
tests/
├── mocks/
│   ├── database.*         # Mock database implementation (language-specific extension)
│   ├── services.*         # Mock service implementations (language-specific extension)
│   ├── middleware.*       # Mock middleware implementations (language-specific extension)
│   └── app.*             # Mock web framework app (language-specific extension)
├── unit/*.unit.test.*      # Unit test files
├── integration/*.integration.test.*  # Integration test files
├── e2e/*.e2e.test.*        # E2E test files
└── setup.*               # Test framework configuration (language-specific extension)
task/boundary.md
```

### 5.2 Trace IDs

- **Created**: TEST-UNIT-*, TEST-INT-*, TEST-E2E-*

---

## 6. VALIDATION

### 6.1 Success Criteria

**All Levels**:
- [ ] Tests exist, parseable, match framework
- [ ] Trace IDs reference specifications
- [ ] Paths use hardcoded hierarchy
- [ ] MUST rules pass
- [ ] boundary.md updated
- [ ] No production code modified
- [ ] **Mock implementations provided for all dependencies**
- [ ] **Tests can execute without source code**
- [ ] **Mock implementations adapt to project language**

**By Level**:
- [ ] Unit: mocked deps via tests/mocks/, fast, TEST-UNIT-*, 100% executable
- [ ] Integration: mock app and database, moderate, TEST-INT-*, 100% executable
- [ ] E2E: mock app with browser automation, complete workflows, TEST-E2E-*, 100% executable

### 6.2 Quality Gates

| Gate                  | Check Method                       | Pass Condition               |
| --------------------- | ---------------------------------- | ---------------------------- |
| Trace ID coverage     | Verify vs STS by level             | All STS at appropriate level |
| Test integrity        | Check production code              | No source modifications      |
| Boundary compliance   | Check MUST/MUST_NOT                | 100% MUST pass               |
| Framework compliance  | Validate syntax                    | No framework errors          |
| Test level separation | Verify test locations              | No misplaced tests           |
| Mock completeness     | Verify all dependencies have mocks | All deps mocked              |
| Mock functionality    | Test mocks with STS scenarios      | All scenarios passable       |
| Test executability    | Run tests without source code      | 100% execute without errors  |
| Unit quality          | Verify mocks, speed                | All mocked, fast             |
| Integration quality   | Verify deps, time                  | Mock app provided, moderate  |
| E2E quality           | Verify env, workflows              | Mock app provided, complete  |

---

## 7. ERROR HANDLING

| Error Condition          | Action                |
| ------------------------ | --------------------- |
| Config/specs missing     | Abort                 |
| Framework detection fail | Show error, wait      |
| Generation fail          | Show error, wait      |
| Validation fail          | Show failures, wait   |
| Production code modified | Abort, revert         |
| Scope expansion          | Abort, remove tests   |
| Test level misplacement  | Move to correct dir   |
| Unit not isolated        | Add mocks, revalidate |
| Integration only mocks   | Replace, revalidate   |
| E2E incomplete           | Extend, revalidate    |

**Rollback**:
- Generation fails: Delete partial files
- boundary.md fails: Keep tests, manual update
- Validation fails: Display report, wait
- Production modified: Always abort and revert

---

## 8. NOTES

- **Test hierarchy hardcoded** (not from config.yaml):
  - Unit: tests/unit/*.unit.test.*, TEST-UNIT-* (fast, mocked)
  - Integration: tests/integration/*.integration.test.*, TEST-INT-* (moderate, mock app)
  - E2E: tests/e2e/*.e2e.test.*, TEST-E2E-* (slow, mock app + browser)
- Only test framework from config.yaml: project.mode.single.tests.language (or frontend/backend.language for separated mode)
- **Mock-First Approach**: Complete mock implementations are generated to ensure test executability
- **Mock implementations adapt to project language and framework**:
  - TypeScript/JavaScript: Express, Fastify, Koa
  - Python: Flask, Django, FastAPI
  - Go: Gin, Echo, Chi
  - Java: Spring Boot, Javalin
  - C#: ASP.NET Core
- **Mock file extensions adapt to project language**:
  - TypeScript/JavaScript: `.ts` or `.js`
  - Python: `.py`
  - Go: `.go`
  - Java: `.java`
  - C#: `.cs`
- **Mock files generated** (language-specific extensions):
  - `tests/mocks/database.*` - Full CRUD operations for all tables
  - `tests/mocks/services.*` - All service methods implemented
  - `tests/mocks/middleware.*` - Authentication and error handling
  - `tests/mocks/app.*` - Web framework app with all routes configured
- Test integrity rules (TI) strictly enforced
- Supported frameworks: auto, jest, pytest, go test, junit
- Test code MUST NOT modify production code
- Auto-continue after steps, confirm at completion
- **100% executability goal**: All tests should pass using generated mocks, even without source code

---

## 9. RELATED FILES

| Type   | Path                                      | Description        |
| ------ | ----------------------------------------- | ------------------ |
| Config | skills/contract-coding/config.yaml        | Configuration      |
| Rules  | skills/contract-coding/rules/base.md      | Base rules         |
| Rules  | skills/contract-coding/rules/test_code.md | Test rules (TI)    |
| Input  | task/{task_id}/task.md                    | Task definition    |
| Input  | task/{task_id}/boundary.md                | Boundary rules     |
| Input  | specs/sts.md                              | Test Specification |
| Input  | specs/srs.md                              | Requirements (e2e) |
| Input  | specs/sds.md                              | Design (unit/int)  |
| Output | tests/unit/*.unit.test.*                  | Unit tests         |
| Output | tests/integration/*.integration.test.*    | Integration tests  |
| Output | tests/e2e/*.e2e.test.*                    | E2E tests          |
