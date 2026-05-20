---
id: "generate-test-code"
version: "1.0"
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

**Test Hierarchy** (hardcoded):
- Unit: `tests/unit/*.unit.test.*`, `TEST-UNIT-*` (mocked, fast)
- Integration: `tests/integration/*.integration.test.*`, `TEST-INT-*` (real/test deps, moderate)
- E2E: `tests/e2e/*.e2e.test.*`, `TEST-E2E-*` (production-like, slow)

**From config.yaml**:
```yaml
project:
  language:
    test: "auto"  # auto, jest, pytest, go test, junit
```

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
1. Read config.yaml for test framework
2. Verify files exist (task.md, boundary.md, specs)
3. Use hardcoded hierarchy: unit, integration, e2e

**Validation**: Config valid, files exist, framework determined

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

**Actions**:

**Unit Tests** (tests/unit/*.unit.test.*):
- Import mocks from `tests/mocks/` using language-specific import syntax
- Test individual functions in isolation
- Fast execution (milliseconds)
- Trace IDs: TEST-UNIT-*
- Reference SDS design elements

**Integration Tests** (tests/integration/*.integration.test.*):
- Import mock app and database from `tests/mocks/` using language-specific import syntax
- Test component interactions with mock implementations
- Moderate execution (seconds)
- Trace IDs: TEST-INT-*
- Reference SDS interactions + STS integration cases

**E2E Tests** (tests/e2e/*.e2e.test.*):
- Import mock app for browser automation (Playwright, Selenium, Cypress, etc.)
- Test complete user workflows with browser automation
- Longer execution (minutes)
- Trace IDs: TEST-E2E-*
- Reference SRS functional requirements

**Test Integrity** (all levels):
- No production code modification
- Scope matches declaration
- Appropriate Trace ID prefixes
- **All tests use generated mocks to ensure executability**

**Validation**: Framework conventions match, Trace IDs correct, MUST/TI rules pass, **all tests can run without source code**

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
- Only test framework from config.yaml: project.language.test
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
