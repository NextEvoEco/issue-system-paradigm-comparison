---
id: "generate-test-code"
version: "4.0"
est_token_cost: 30000
depends_on:
  - "config.yaml"
  - "rules/base.md"
  - "rules/test_code.md"
  - "templates/validation_template.md"
  - "{project.task.path}/{project.task.filename.task}"
  - "{project.task.path}/{project.task.filename.boundary}"
  - "specs/sts.md"
  - "specs/srs.md"
  - "specs/sds.md"
  - "specs/cas.md"
  - "specs/cis.md"
  - "specs/css.md"
  - "source/"
---

# Generate Test Code Stage

## 1. PURPOSE

Generate comprehensive test implementations based on enhanced STS specifications that include complete input source references. The stage maintains 1:1 Trace ID correspondence with STS and utilizes cross-references to CSS, CAS, CIS, and source/ for accurate test implementation with 100% executability.

**Mock-First Strategy**: Generate complete mock implementations alongside tests to ensure tests can run immediately without requiring production source code.

**STS Correspondence**: Each TEST-* Trace ID maintains 1:1 correspondence with STS-TC-* Trace IDs, where STS defines "what to test" (specification) and Test Code defines "how to test" (implementation).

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

- config.yaml exists and is parseable
- {project.task.path}/{project.task.filename.task} exists
- {project.task.path}/{project.task.filename.boundary} exists
- build-context complete
- STS exists with complete three-layer test specifications
- SRS, SDS, CAS, CIS, CSS exist for cross-reference
- source/ directory exists for E2E component analysis
- STS contains proper traceability to specification documents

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

**Validation Report Configuration** (MUST READ):
```yaml
project:
  task:
    path: "tasks/{task-id}"
    filename:
      task: "task.md"
      boundary: "boundary.md"
      report: "{report_name}_report.md"
```

**Task File Path Configuration**:
- Task definition: `{project.task.path}/{project.task.filename.task}` = `tasks/{task-id}/task.md`
- Boundary rules: `{project.task.path}/{project.task.filename.boundary}` = `tasks/{task-id}/boundary.md`
- Validation report: `{project.task.path}/{project.task.filename.report}` with `report_name="validation"` = `tasks/{task-id}/validation_report.md`

**Note**: All task-related files are stored in task directory (not specs directory) as they are one-time task outputs, not permanent specification documents.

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
- Ensure test integrity, update {project.task.path}/{project.task.filename.boundary} Actual Scope
- **Ensure 100% test executability** using generated mocks

**Inherited from STS**:
- Test strategy and acceptance criteria (what to test)
- Test layer classification (Unit/Integration/E2E)
- Input source mappings:
  - Unit Tests → CSS functional units + SRS requirements
  - Integration Tests → CAS component interfaces + SRS scenarios
  - E2E Tests → SRS Test Story + source components
- Trace ID correspondence (STS-TC-{LAYER}-{ID} → TEST-{LAYER}-{ID})

**Excluded**: Source code generation, test execution, production code modification, STS generation

---

## 4. STEPS

### Step 1: Pre-flight Check

**Actions**:
1. Read config.yaml for project type, test framework, mock structure
2. Read project.task.path and project.task.filename settings
3. Verify files exist ({project.task.path}/{project.task.filename.task}, {project.task.path}/{project.task.filename.boundary}, specs)
4. Validate target parameter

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

**Validation**:
- [ ] config.yaml valid and parseable
- [ ] project.task.path and project.task.filename settings read
- [ ] {project.task.path}/{project.task.filename.task} exists
- [ ] {project.task.path}/{project.task.filename.boundary} exists
- [ ] Framework determined
- [ ] Target validated

**Auto-continue**

---

### Step 2: Load Boundary and Specifications

**Actions**:
1. Read {project.task.path}/{project.task.filename.boundary}, parse MUST/MUST_NOT
2. Read {project.task.path}/{project.task.filename.task} for task context
3. Read specifications with priority levels:
   - **Primary**: specs/sts.md (main test specifications with complete traceability)
   - **Secondary**: specs/srs.md (e2e workflows), specs/sds.md (design reference)
   - **Auxiliary**: specs/cas.md (integration interfaces), specs/cis.md (test values), specs/css.md (unit functions)
   - **Reference**: source/ directory (e2e component structure)
4. Map STS Trace IDs to Test Code Trace IDs (1:1 correspondence: STS-TC-UNIT-001 → TEST-UNIT-001)
5. Establish input source mappings for each test layer

**Actions**:

1. **Read Boundary and Task Files**:
   - Read {project.task.path}/{project.task.filename.boundary}, parse MUST/MUST_NOT rules
   - Read {project.task.path}/{project.task.filename.task} for task context and requirements

2. **Parse STS with Enhanced Logic**:
   - **Extract STS Trace IDs**: Parse all STS-TC-UNIT-*, STS-TC-INT-*, STS-TC-E2E-* IDs
   - **Map Input Sources**: For each STS Trace ID, identify referenced input sources:
     - Unit tests → CSS functional units + SRS requirement IDs
     - Integration tests → CAS component interfaces + SRS scenario IDs  
     - E2E tests → SRS Test Story IDs + source/ component paths
   - **Establish Correspondence Table**: Create STS-TC-* → TEST-* mapping matrix
   - **Validate Traceability**: Ensure all STS items have proper specification references

3. **Load Supporting Specifications**:
   - **Secondary**: Read specs/srs.md (E2E workflows, Test Stories)
   - **Secondary**: Read specs/sds.md (architecture design patterns)
   - **Auxiliary**: Read specs/cas.md (component interfaces for integration tests)
   - **Auxiliary**: Read specs/cis.md (concept implementations for test values)
   - **Auxiliary**: Read specs/css.md (functional units for unit tests)
   - **Reference**: Analyze source/ directory structure (actual E2E components)

4. **Generate Test Code Trace IDs**:
   - Apply 1:1 correspondence: STS-TC-UNIT-001 → TEST-UNIT-001
   - Maintain sequential order and layer prefixes
   - Document mapping in correspondence table

**Validation**:
- [ ] Boundary file loaded successfully with MUST/MUST_NOT rules parsed
- [ ] Task file loaded with context extracted
- [ ] STS parsed successfully with complete three-layer specifications
- [ ] All STS Trace IDs extracted and categorized by layer
- [ ] STS-to-Test Code Trace ID correspondence table established
- [ ] Input source mappings identified for each test layer
- [ ] Secondary specs (SRS, SDS) loaded and accessible
- [ ] Auxiliary specs (CAS, CIS, CSS) loaded for cross-reference
- [ ] source/ directory analyzed for E2E component structure
- [ ] Traceability validation passed (all STS items reference correct specs)

**Auto-continue**

---

### Step 3: Analyze Existing Tests and Establish STS Correspondence

**Actions**:
1. **Scan Test Directories**: Analyze existing tests in all three directories (unit, integration, e2e)

2. **Map Existing Tests to STS**:
   - Extract existing TEST-* Trace IDs from current test files
   - Cross-reference with STS Trace IDs from correspondence table
   - Identify: matched tests, orphaned tests (no STS reference), missing tests (STS without implementation)

3. **Gap Analysis by Layer**:
   - **Unit Tests**: Compare TEST-UNIT-* against STS-TC-UNIT-* with CSS functional units
   - **Integration Tests**: Compare TEST-INT-* against STS-TC-INT-* with CAS component interfaces
   - **E2E Tests**: Compare TEST-E2E-* against STS-TC-E2E-* with SRS Test Stories

4. **Establish Trace ID Mapping Strategy**:
   - **Matched Tests**: Maintain existing TEST-* IDs, ensure alignment with STS-TC-* counterparts
   - **Orphaned Tests**: Flag for review - may need STS updates or test removal
   - **Missing Tests**: Generate new TEST-* IDs maintaining 1:1 correspondence with STS-TC-* IDs

**Validation**:
- [ ] All test directories scanned successfully
- [ ] Existing TEST-* Trace IDs extracted and categorized
- [ ] STS correspondence analysis completed for all three layers
- [ ] Gap analysis documented with:
  - Matched tests (existing tests with STS correspondence)
  - Orphaned tests (existing tests without STS reference)
  - Missing tests (STS specifications without test implementation)
- [ ] Trace ID mapping strategy established for each category
- [ ] Input source cross-references verified (CSS for Unit, CAS for Integration, SRS/source for E2E)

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

**MUST EXECUTE: Trace ID Generation with STS Correspondence**:

Generate Trace IDs maintaining 1:1 correspondence with STS Trace IDs:

1. **Parse STS**: Extract all STS-TC-{LAYER}-{*} IDs from STS specifications
2. **Map to Test Code**: Create corresponding TEST-{LAYER}-{*} IDs:
   - STS-TC-UNIT-001 → TEST-UNIT-001
   - STS-TC-INT-001 → TEST-INT-001
   - STS-TC-E2E-001 → TEST-E2E-001
3. **Maintain Sequence**: Preserve sequential order from STS
4. **Document Mapping**: Record correspondence in validation report

**Trace ID Formats**:
- **Unit Tests**: `TEST-UNIT-{sequence}` (e.g., TEST-UNIT-001, TEST-UNIT-002)
- **Integration Tests**: `TEST-INT-{sequence}` (e.g., TEST-INT-001, TEST-INT-002)
- **E2E Tests**: `TEST-E2E-{sequence}` (e.g., TEST-E2E-001, TEST-E2E-002)

**Example Output**:
```
# STS Trace IDs (from specifications)
STS-TC-UNIT-001
STS-TC-INT-001
STS-TC-E2E-001

# Corresponding Test Code Trace IDs
TEST-UNIT-001
TEST-INT-001
TEST-E2E-001

# Separated project
TEST-FE-UNIT-001 (corresponds to STS-TC-FE-UNIT-001)
TEST-FE-INT-001 (corresponds to STS-TC-FE-INT-001)
TEST-BE-UNIT-001 (corresponds to STS-TC-BE-UNIT-001)
TEST-BE-INT-001 (corresponds to STS-TC-BE-INT-001)
```

**Correspondence Validation**:
- Every STS Trace ID must have exactly one Test Code Trace ID
- No orphaned or duplicate Trace IDs allowed
- Layer prefixes must match (UNIT, INT, E2E)
- Sequential order must be preserved

**Actions**:

**Unit Tests** (tests/unit/*.unit.test.*):
- Import mocks from `tests/mocks/` using language-specific import syntax
- Test individual functions in isolation based on STS unit specifications
- Fast execution (milliseconds)
- Trace IDs: maintain 1:1 correspondence with STS-TC-UNIT-* (e.g., STS-TC-UNIT-001 → TEST-UNIT-001)
- **Enhanced Input References**:
  - CSS functional units: specific functions/methods to test
  - SRS requirement IDs: traceability to functional requirements
  - SDS design patterns: architectural context for unit behavior
  - CIS concept implementations: test value examples and expected behaviors

**Integration Tests** (tests/integration/*.integration.test.*):
- Import mock app and database from `tests/mocks/` using language-specific import syntax
- Test component interactions with mock implementations based on STS integration specifications
- Moderate execution (seconds)
- Trace IDs: maintain 1:1 correspondence with STS-TC-INT-* (e.g., STS-TC-INT-001 → TEST-INT-001)
- **Enhanced Input References**:
  - CAS component interfaces: API contracts, data structures, communication protocols
  - SRS scenario IDs: integration scenario requirements
  - SDS component architecture: component interaction patterns
  - CIS concept applications: integration flow examples and data validation

**E2E Tests** (tests/e2e/*.e2e.test.*):
- Import mock app for browser automation (Playwright, Selenium, Cypress, etc.)
- Test complete user workflows with browser automation based on STS E2E specifications
- Longer execution (minutes)
- Trace IDs: maintain 1:1 correspondence with STS-TC-E2E-* (e.g., STS-TC-E2E-001 → TEST-E2E-001)
- **Enhanced Input References**:
  - SRS Test Story IDs: complete user workflow definitions and acceptance criteria
  - source/ component structure: actual UI components and user flows
  - CSS functional units: individual workflow steps and component interactions
  - CAS component boundaries: workflow scope and system limits

**Test Integrity** (all levels):
- No production code modification
- Scope matches declaration
- Appropriate Trace ID prefixes with STS correspondence maintained
- **All tests use generated mocks to ensure executability**

**Test Value Generation Strategy** (optimized with Enhanced Input References):
- **CIS-Based Test Values**: Extract realistic test values from CIS concept implementations
  - Unit tests: Use example function parameters and return values from CIS
  - Integration tests: Use sample API requests/responses from CIS concept applications
  - E2E tests: Use realistic user workflow data from CIS scenario examples
- **Specification-Aligned Values**: Ensure test values align with input source specifications
  - CSS-defined constraints for unit test inputs
  - CAS interface specifications for integration test data structures
  - SRS requirement boundaries for E2E test workflow parameters
- **Edge Case Coverage**: Generate boundary values, null checks, and error scenarios
  - Based on SDS error handling patterns
  - Derived from CIS error case examples
  - Validated against SRS acceptance criteria

**Validation**: Framework conventions match, Trace IDs correct (follow format), MUST/TI rules pass, **all tests can run without source code**

**Auto-continue**

---

### Step 6: Test Code Validation

**Purpose**: Validate generated test code structure, syntax, mocks, and configuration against validation_template.md format.

**Actions**:

1. **Read Validation Template**:
   - Load `templates/validation_template.md`
   - Extract expected validation structure and sections

2. **Structure Validation**:
   - Verify test directory structure matches project mode
   - Check all required mock files exist and are properly structured
   - Validate configuration files (test framework configs)
   - Verify mode implementation (single vs separated)

3. **Syntax Validation**:
   - Validate frontend test syntax (if applicable)
   - Validate backend test syntax (if applicable)
   - Check import statements and dependencies
   - Verify configuration file syntax

4. **Mock Structure Validation**:
   - Validate frontend mocks (api, router, state, app)
   - Validate backend mocks (database, services, middleware, app)
   - Check mock interface compatibility
   - Verify mock methods support required operations

5. **Detailed Test Inventory**:
   - Count frontend unit tests
   - Count frontend integration tests
   - Count frontend e2e tests
   - Count backend unit tests
   - Count backend integration tests
   - Document all test Trace IDs

6. **Configuration Validation**:
   - Validate frontend test configuration
   - Validate backend test configuration
   - Check coverage thresholds
   - Verify retry mechanisms

7. **Enhanced Traceability and STS Correspondence Validation**:
   - **STS Trace ID Coverage**: Verify complete STS-TC-* → TEST-* correspondence
     - All STS-TC-UNIT-* IDs have corresponding TEST-UNIT-* implementations
     - All STS-TC-INT-* IDs have corresponding TEST-INT-* implementations
     - All STS-TC-E2E-* IDs have corresponding TEST-E2E-* implementations
     - Generate correspondence matrix with mapping status
   - **Trace ID Format Validation**: Ensure 1:1 correspondence maintained
     - Sequential order preserved (STS-TC-UNIT-001 → TEST-UNIT-001)
     - Layer prefixes match correctly
     - No orphaned or duplicate Trace IDs
     - No gaps in sequence numbering
   - **Input Source Cross-Reference Validation**:
     - Unit tests properly reference CSS functional units and SRS requirements
     - Integration tests properly reference CAS component interfaces and SRS scenarios
     - E2E tests properly reference SRS Test Stories and source/ components
     - All references are accessible and properly formatted
   - **CIS Concept Coverage**: Verify test value derivation from concept implementations
     - Test values align with CIS concept examples
     - Edge cases derived from CIS error scenarios
     - Realistic data based on CIS implementation patterns
   - **Documentation Completeness**: Record all traceability relationships in validation report

8. **Input Source Completeness Validation**:
   - **STS Specification Completeness**: Verify STS contains all required information
     - Three-layer test specifications present (Unit, Integration, E2E)
     - Each test layer has proper input source references
     - Trace ID assignments complete and sequential
     - Test strategies and acceptance criteria defined
   - **Cross-Reference Specification Accessibility**: Ensure all referenced specs are accessible
     - CSS functional units exist and referenceable
     - CAS component interfaces defined with proper structure
     - SRS requirements and Test Stories identifiable
     - CIS concept implementations accessible for test values
     - source/ directory structure analyzable for E2E components
   - **Input Data Consistency**: Verify alignment between specification sources
     - CSS functional units align with SDS architecture
     - CAS interfaces align with SDS component design
     - SRS Test Stories align with source/ component structure
     - CIS examples align with SRS acceptance criteria

9. **Compliance Validation**:
   - Verify Contract Coding Skill v2.0 requirements
   - Check testing best practices
   - Validate mock structure compliance
   - Document any deviations

10. **Quality Metrics**:
    - Calculate test distribution
    - Estimate execution times
    - Assess coverage targets
    - Document mock file count

11. **Generate Enhanced Validation Report**:
    - Use validation_template.md structure
    - Fill all sections with validation results
    - **Enhanced Section 6 (Detailed Validation)** with:
      - STS Trace ID correspondence matrix
      - Input source cross-reference validation results
      - Test value derivation from CIS concepts
      - Gap analysis results (matched, orphaned, missing tests)
    - **Add Section 7 (STS Correspondence Report)**:
      - Complete STS-TC-* → TEST-* mapping table
      - Coverage statistics by test layer
      - Input source validation summary
      - Recommendations for addressing gaps
    - Write to `{project.task.path}/{project.task.filename.report}` with report_name="validation"
    - Resolves to: `tasks/{task-id}/validation_report.md`

**Validation**:
- [ ] validation_template.md structure followed
- [ ] All test files validated
- [ ] All mock files validated
- [ ] All configurations validated
- [ ] Traceability verified with STS correspondence confirmed
- [ ] STS Trace ID coverage 100% (all STS-TC-* have corresponding TEST-*)
- [ ] Input source cross-references validated (CSS/CAS/SRS/CIS/source)
- [ ] Input source completeness verified (all specs accessible and consistent)
- [ ] CIS concept coverage verified for test values
- [ ] STS specification completeness confirmed
- [ ] Compliance checked
- [ ] Report generated in task directory (not specs directory)
- [ ] Report uses project.task.filename.report template
- [ ] Test-specific details in Section 6 (Detailed Validation)
- [ ] STS-to-Test Code Trace ID correspondence matrix documented
- [ ] Enhanced Section 7 (STS Correspondence Report) included

**Quality Gates**:
- ✅/❌ Structure validation: All directories and files present
- ✅/❌ Syntax validation: No syntax errors, valid imports
- ✅/❌ Mock validation: All required mocks implemented
- ✅/❌ Configuration validation: Valid configs, proper thresholds
- ✅/❌ **Enhanced Traceability validation**:
  - STS coverage complete (100% STS-TC-* → TEST-* correspondence)
  - Trace IDs valid with proper 1:1 mapping
  - Sequential order maintained
  - No orphaned or duplicate IDs
- ✅/❌ **Input source completeness validation**:
  - STS contains complete three-layer specifications
  - All cross-reference specs accessible (CSS, CAS, SRS, CIS, source/)
  - Input data consistency verified between specifications
- ✅/❌ **Cross-reference validation**: All test layers reference correct specification sources
- ✅/❌ **CIS concept validation**: Test values derived from concept implementations
- ✅/❌ **STS specification validation**: Complete traceability and proper formatting
- ✅/❌ Compliance validation: Contract Coding Skill requirements met

**Output**:
```
Validation Summary:
- Total Test Files: <count>
- Total Mock Files: <count>
- Configuration Files: <count>
- Trace IDs Validated: <count>
- STS Coverage: <percentage>%

Quality Gates:
- Structure Validation: PASSED/FAILED
- Syntax Validation: PASSED/FAILED
- Mock Validation: PASSED/FAILED
- Configuration Validation: PASSED/FAILED
- Traceability Validation: PASSED/FAILED
- Compliance Validation: PASSED/FAILED

Ready for Test Execution: YES/NO

Report Location: tasks/{task-id}/validation_report.md
```

**Auto-continue**

---

### Step 7: Update Boundary Actual Scope

**Actions**:
1. Read {project.task.path}/{project.task.filename.boundary}
2. Add Trace IDs by test level
3. Add generated mock files to Actual Scope
4. Document files created/modified
5. Update coverage metrics
6. Document deviations
7. Save {project.task.path}/{project.task.filename.boundary}

**Validation**:
- [ ] Actual Scope updated in {project.task.path}/{project.task.filename.boundary}
- [ ] Trace IDs listed
- [ ] Mock files documented
- [ ] Metrics updated

**Auto-continue**

---

### Step 7.5: STS Document Output (Optional)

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

### Step 7.8: Testing Integration and Validation (Phase 4)

**Purpose**: Verify adjusted logic works correctly through comprehensive testing, integration validation, and compatibility checks.

**Actions**:

1. **Unit Testing of Adjusted Logic**:
   - **STS Parsing Logic**: Verify STS Trace ID extraction works correctly
     - Test with complete three-layer STS specifications
     - Validate extraction of STS-TC-UNIT-*, STS-TC-INT-*, STS-TC-E2E-* IDs
     - Confirm input source mapping accuracy (Unit→CSS/SRS, Integration→CAS/SRS, E2E→SRS/source)
   - **Trace ID Correspondence**: Test 1:1 mapping mechanism
     - Verify sequential order preservation (STS-TC-UNIT-001 → TEST-UNIT-001)
     - Test gap detection (missing STS or missing tests)
     - Validate orphaned test identification
   - **Input Source Cross-Reference**: Test specification accessibility
     - Verify CSS functional units can be referenced
     - Confirm CAS component interfaces are accessible
     - Check SRS requirements and Test Stories are identifiable
     - Validate CIS concept implementations can be extracted
   - **Test Value Generation**: Verify CIS-based test value derivation
     - Test realistic value extraction from CIS concepts
     - Validate edge case generation from CIS error scenarios
     - Confirm specification-aligned values (CSS limits, CAS interfaces, SRS boundaries)

2. **Integration Testing of Complete Workflow**:
   - **End-to-End Flow Test**: Execute complete generate-test-code workflow
     - Input: Enhanced STS with complete traceability
     - Process: All steps from boundary loading through validation
     - Output: Tests with proper STS correspondence and input references
   - **Multi-Specification Integration**: Test with all specification sources
     - Verify concurrent reading of STS, SRS, SDS, CAS, CIS, CSS
     - Validate cross-referencing between specifications
     - Confirm source/ directory analysis for E2E tests
   - **Trace ID Chain Validation**: Test complete traceability chain
     - SRS requirements → STS-TC-* → TEST-* correspondence
     - CSS functional units → STS-TC-UNIT-* → TEST-UNIT-* mapping
     - CAS interfaces → STS-TC-INT-* → TEST-INT-* mapping
     - SRS Test Stories → STS-TC-E2E-* → TEST-E2E-* mapping

3. **Backward Compatibility Verification**:
   - **Legacy STS Compatibility**: Test with older STS formats
     - Verify STS without enhanced input references still works
     - Confirm graceful degradation when auxiliary specs missing
     - Validate backward-compatible Trace ID generation
   - **Existing Tests Integration**: Test with pre-existing test suites
     - Verify existing TEST-* IDs are preserved when possible
     - Confirm orphaned test detection works correctly
     - Validate gap analysis provides actionable recommendations
   - **Interface Consistency**: Ensure public interfaces remain stable
     - Input parameters unchanged (--task-id, --file, --prompt)
     - Output file structure consistent
     - Trace ID format backward compatible

4. **Performance Impact Assessment**:
   - **Execution Time Measurement**: Benchmark adjusted vs previous implementation
     - Measure time for STS parsing with enhanced logic
     - Track specification loading with multiple inputs
     - Monitor validation report generation time
   - **Memory Usage Analysis**: Evaluate resource consumption
     - Track memory usage during multi-specification loading
     - Measure STS correspondence matrix memory footprint
     - Assess validation report generation memory impact
   - **Scalability Testing**: Test with larger projects
     - Verify performance scales with STS size
     - Test with numerous Trace IDs (100+)
     - Validate performance with complex specification networks

**Integration Validation**:
- [ ] Unit tests pass for all adjusted logic components
- [ ] End-to-end workflow executes successfully
- [ ] Multi-specification integration works correctly
- [ ] Complete traceability chain validated
- [ ] Backward compatibility confirmed with legacy STS
- [ ] Existing tests integrate properly
- [ ] Public interfaces remain stable
- [ ] Performance impact acceptable (<20% increase)
- [ ] Scalability maintained for large projects

**Quality Gates**:
- ✅/❌ **Unit Testing**: All adjusted logic components tested
- ✅/❌ **Integration Testing**: Complete workflow validated
- ✅/❌ **Compatibility**: Backward compatibility verified
- ✅/❌ **Performance**: Impact within acceptable limits

**Auto-continue**

---

### Step 8: Stage Completion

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
- {project.task.path}/{project.task.filename.boundary}
- {project.task.path}/{project.task.filename.report} (report_name="validation")

Test Coverage:
- Unit: <count> tests
- Integration: <count> tests
- E2E: <count> tests

Trace IDs:
- TEST-UNIT: <count> (100% correspondence with STS-TC-UNIT-*)
- TEST-INT: <count> (100% correspondence with STS-TC-INT-*)
- TEST-E2E: <count> (100% correspondence with STS-TC-E2E-*)

STS Correspondence Report:
- STS Trace IDs Mapped: <count>/<count> (100%)
- Matched Tests: <count> (existing tests with STS correspondence)
- Orphaned Tests: <count> (tests without STS reference - flagged for review)
- Missing Tests: <count> (STS without implementation - created)
- Input Source Validation: PASSED/FAILED
- Cross-Reference Completeness: PASSED/FAILED

Validation Summary:
- Total Test Files: <count>
- Total Mock Files: <count>
- Configuration Files: <count>
- Trace IDs Validated: <count>
- STS Coverage: <percentage>%
- Input Source Accessibility: 100%
- Specification Consistency: VERIFIED

Enhanced Quality Gates:
- Structure Validation: PASSED/FAILED
- Syntax Validation: PASSED/FAILED
- Mock Validation: PASSED/FAILED
- Configuration Validation: PASSED/FAILED
- **Enhanced Traceability Validation**: PASSED/FAILED
  - STS Coverage: 100% ✓
  - Trace ID Mapping: Complete ✓
  - Sequential Order: Maintained ✓
- **Input Source Completeness**: PASSED/FAILED
  - STS Completeness: Verified ✓
  - Cross-Reference Accessibility: 100% ✓
  - Data Consistency: Confirmed ✓
- **Cross-Reference Validation**: PASSED/FAILED
- **CIS Concept Integration**: PASSED/FAILED
- Compliance Validation: PASSED/FAILED

Ready for Test Execution: YES/NO

Boundary Compliance: PASSED
Test Integrity: PASSED
Mock Completeness: PASSED
STS Correspondence: PASSED
Input Source Validation: PASSED
Validation Report: {project.task.path}/validation_report.md
STS Correspondence Matrix: Included in validation report Section 7

Phase 4 Testing & Integration:
- Unit Testing: PASSED (all adjusted logic components validated)
- Integration Testing: PASSED (complete workflow verified)
- Backward Compatibility: PASSED (legacy STS and existing tests compatible)
- Performance Impact: <percentage>% increase (within acceptable limits)
- Scalability: VERIFIED (tested with <trace_id_count> Trace IDs)
```

**Wait for confirmation**

---

## 5. OUTPUTS

### 5.1 Files Created

```
tests/
├── mocks/
│   ├── database.*                    # Mock database implementation (language-specific extension)
│   ├── services.*                    # Mock service implementations (language-specific extension)
│   ├── middleware.*                  # Mock middleware implementations (language-specific extension)
│   └── app.*                         # Mock web framework app (language-specific extension)
├── unit/*.unit.test.*                # Unit test files
├── integration/*.integration.test.*  # Integration test files
├── e2e/*.e2e.test.*                  # E2E test files
└── setup.*                           # Test framework configuration (language-specific extension)
{project.task.path}/                  # Resolves to: tasks/{task-id}/
├── {project.task.filename.boundary}  # Resolves to: boundary.md
└── {project.task.filename.report} (report_name="validation")  # Resolves to: validation_report.md
```

### 5.2 Trace IDs

- **Created**: TEST-UNIT-*, TEST-INT-*, TEST-E2E-*

---

## 6. VALIDATION

### 6.1 Success Criteria

**All Levels**:
- [ ] Tests exist, parseable, match framework
- [ ] Trace IDs reference specifications with 1:1 STS correspondence
- [ ] Paths use hardcoded hierarchy
- [ ] MUST rules pass
- [ ] {project.task.path}/{project.task.filename.boundary} updated
- [ ] No production code modified
- [ ] **Mock implementations provided for all dependencies**
- [ ] **Tests can execute without source code**
- [ ] **Mock implementations adapt to project language**

**By Level**:
- [ ] Unit: mocked deps via tests/mocks/, fast, TEST-UNIT-*, 100% executable
- [ ] Integration: mock app and database, moderate, TEST-INT-*, 100% executable
- [ ] E2E: mock app with browser automation, complete workflows, TEST-E2E-*, 100% executable

**STS Correspondence** (Phase 3 Enhancement):
- [ ] Complete STS-TC-* → TEST-* correspondence established (100%)
- [ ] All STS Trace IDs have corresponding test implementations
- [ ] Sequential order maintained (STS-TC-UNIT-001 → TEST-UNIT-001)
- [ ] No orphaned or duplicate Trace IDs
- [ ] Input source cross-references validated and documented
- [ ] Test values derived from CIS concept implementations

**Input Source Validation** (Phase 3 Enhancement):
- [ ] STS contains complete three-layer test specifications
- [ ] All cross-reference specifications accessible (CSS, CAS, SRS, CIS, source/)
- [ ] Input data consistency verified between specification sources
- [ ] Each test layer uses correct input references (Unit→CSS/SRS, Integration→CAS/SRS, E2E→SRS/source)

**Validation Report** (Phase 3 Enhancement):
- [ ] Validation report generated in task directory
- [ ] Report follows validation_template.md structure
- [ ] All test files validated
- [ ] All mock files validated
- [ ] Configuration files validated
- [ ] Traceability verified with STS correspondence confirmed
- [ ] **Enhanced Section 6 (Detailed Validation)** includes:
  - [ ] STS Trace ID correspondence matrix
  - [ ] Input source cross-reference validation results
  - [ ] Test value derivation from CIS concepts
  - [ ] Gap analysis (matched, orphaned, missing tests)
- [ ] **New Section 7 (STS Correspondence Report)** includes:
  - [ ] Complete STS-TC-* → TEST-* mapping table
  - [ ] Coverage statistics by test layer
  - [ ] Input source validation summary
  - [ ] Recommendations for addressing gaps
- [ ] Compliance checked
- [ ] Quality gates documented
- [ ] Ready for test execution determination provided

**Testing Integration (Phase 4)**:
- [ ] **Unit Testing**: All adjusted logic components validated
  - [ ] STS parsing logic extracts Trace IDs correctly
  - [ ] Trace ID correspondence maintains 1:1 mapping
  - [ ] Input source cross-references work accurately
  - [ ] Test value generation derives from CIS concepts
- [ ] **Integration Testing**: Complete workflow verified
  - [ ] End-to-end flow executes with enhanced STS
  - [ ] Multi-specification integration works correctly
  - [ ] Complete traceability chain validated
- [ ] **Backward Compatibility**: Legacy support confirmed
  - [ ] Older STS formats process without errors
  - [ ] Existing tests integrate properly
  - [ ] Public interfaces remain stable
- [ ] **Performance Assessment**: Impact within acceptable limits
  - [ ] Execution time increase <20%
  - [ ] Memory usage manageable
  - [ ] Scalability maintained for large projects

### 6.2 Quality Gates

| Gate                       | Check Method                       | Pass Condition                 |
| -------------------------- | ---------------------------------- | ------------------------------ |
| Trace ID coverage          | Verify vs STS by level             | All STS at appropriate level   |
| Test integrity             | Check production code              | No source modifications        |
| Boundary compliance        | Check MUST/MUST_NOT                | 100% MUST pass                 |
| Framework compliance       | Validate syntax                    | No framework errors            |
| Test level separation      | Verify test locations              | No misplaced tests             |
| Mock completeness          | Verify all dependencies have mocks | All deps mocked                |
| Mock functionality         | Test mocks with STS scenarios      | All scenarios passable         |
| Test executability         | Run tests without source code      | 100% execute without errors    |
| Unit quality               | Verify mocks, speed                | All mocked, fast               |
| Integration quality        | Verify deps, time                  | Mock app provided, moderate    |
| E2E quality                | Verify env, workflows              | Mock app provided, complete    |
| Validation report          | Check validation_report.md exists  | Report in task directory       |
| Validation structure       | Verify vs validation_template.md   | Structure matches exactly      |
| Validation gates           | Check all 6 validation gates       | All gates documented           |
| STS coverage in validation | Verify traceability section        | Coverage percentage calculated |
| **Phase 4: Unit Testing**  | Test adjusted logic components      | All unit tests pass            |
| **Phase 4: Integration**   | Execute complete workflow           | End-to-end flow succeeds       |
| **Phase 4: Compatibility** | Test with legacy STS and tests      | No breaking changes             |
| **Phase 4: Performance**   | Benchmark vs previous implementation | <20% execution time increase   |
| Compliance check           | Verify Contract Coding Skill v2.0  | Requirements documented        |

---

## 7. ERROR HANDLING

| Error Condition                   | Action                         |
| --------------------------------- | ------------------------------ |
| Config/specs missing              | Abort                          |
| Framework detection fail          | Show error, wait               |
| Generation fail                   | Show error, wait               |
| Validation fail                   | Show failures, wait            |
| Production code modified          | Abort, revert                  |
| Scope expansion                   | Abort, remove tests            |
| Test level misplacement           | Move to correct dir            |
| Unit not isolated                 | Add mocks, revalidate          |
| Integration only mocks            | Replace, revalidate            |
| E2E incomplete                    | Extend, revalidate             |
| Validation template missing       | Abort                          |
| Validation report generation fail | Show error, retry              |
| Structure validation fail         | Report gap, continue           |
| Syntax validation fail            | Report errors, continue        |
| Mock validation fail              | Report missing mocks, continue |
| Configuration validation fail     | Report errors, continue        |
| **STS Trace ID correspondence fail** | **Report unmapped STS IDs, provide guidance** |
| **Incomplete STS specifications** | **Report missing layers, provide template** |
| **Input source accessibility fail** | **List missing specifications, provide resolution** |
| **Cross-reference inconsistency** | **Report conflicts, suggest alignment** |
| **CIS concept extraction fail** | **Report missing concepts, use fallback values** |
| **Input source completeness fail** | **Report gaps, recommend specification updates** |

**Rollback**:
- Generation fails: Delete partial files
- {project.task.path}/{project.task.filename.boundary} fails: Keep tests, manual update
- Validation fails: Display report, wait
- Production modified: Always abort and revert
- Validation report fails: Keep tests, manual validation report creation

---

## 8. NOTES

- **STS Correspondence (Phase 2-4 Enhancement)**:
  - Maintains 1:1 correspondence between STS-TC-* and TEST-* Trace IDs
  - STS defines "what to test" (specification), Test Code defines "how to test" (implementation)
  - Enhanced input source references for accurate test implementation:
    - Unit Tests → CSS functional units + SRS requirements + SDS design + CIS concepts
    - Integration Tests → CAS component interfaces + SRS scenarios + SDS architecture + CIS applications
    - E2E Tests → SRS Test Stories + source/ components + CSS units + CAS boundaries
  - Test values derived from CIS concept implementations for realistic scenarios
  - **Phase 3 Validation**: Complete STS correspondence validation, input source completeness checks, enhanced validation reporting
  - **Phase 4 Testing**: Comprehensive testing of adjusted logic with integration validation and compatibility checks

- **Enhanced Validation Mechanisms (Phase 3-4)**:
  - STS Trace ID correspondence validation with 100% coverage requirement
  - Input source completeness verification across all specification layers
  - Cross-reference consistency validation between specifications
  - Enhanced validation report with STS correspondence matrix and gap analysis
  - New Section 7 dedicated to STS Correspondence Report
  - **Phase 4 Integration Testing**: End-to-end workflow validation, backward compatibility verification, performance assessment

- **Testing Integration Strategy (Phase 4)**:
  - **Unit Testing**: Validates all adjusted logic components (STS parsing, Trace ID correspondence, input source cross-references, test value generation)
  - **Integration Testing**: Ensures complete workflow works with multi-specification inputs and maintains traceability chains
  - **Compatibility Testing**: Verifies backward compatibility with legacy STS formats and existing test suites
  - **Performance Testing**: Benchmarks execution time, memory usage, and scalability to ensure acceptable impact

- **Quality Assurance (Phase 4)**:
  - All adjusted logic components validated through comprehensive unit testing
  - Complete end-to-end workflow verified through integration testing
  - Backward compatibility confirmed with legacy support and stable interfaces
  - Performance impact assessed and maintained within acceptable limits (<20% increase)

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
- **Validation Report**:
  - Generated automatically after test code generation
  - Follows validation_template.md structure
  - Stored at: `{project.task.path}/{project.task.filename.report}` with `report_name="validation"`
  - Resolves to: `tasks/{task-id}/validation_report.md`
  - One-time output, not a permanent specification document
  - Contains 7 main sections, with optional Section 6 (Detailed Validation) for test-specific details
  - Provides "Ready for Test Execution" determination
  - Documents all quality gates with pass/fail status

- **Task Files Configuration**:
  - All task-related files use `project.task.path` and `project.task.filename.*` from config.yaml
  - Task definition: `{project.task.path}/{project.task.filename.task}`
  - Boundary rules: `{project.task.path}/{project.task.filename.boundary}`
  - Reports: `{project.task.path}/{project.task.filename.report}`
  - These are one-time task outputs, stored in task directory, not in specs directory

---

## 9. RELATED FILES

| Type     | Path                                                                          | Description                |
| -------- | ----------------------------------------------------------------------------- | -------------------------- |
| Config   | skills/contract-coding/config.yaml                                            | Configuration              |
| Rules    | skills/contract-coding/rules/base.md                                          | Base rules                 |
| Rules    | skills/contract-coding/rules/test_code.md                                     | Test rules (TI)            |
| Template | skills/contract-coding/templates/validation_template.md                       | Validation report template |
| Input    | {project.task.path}/{project.task.filename.task}                              | Task definition            |
| Input    | {project.task.path}/{project.task.filename.boundary}                          | Boundary rules             |
| Input (Primary)    | specs/sts.md                                                                  | Test Specification (main input with traceability)         |
| Input (Secondary)  | specs/srs.md                                                                  | Requirements & Test Story (e2e workflows)         |
| Input (Secondary)  | specs/sds.md                                                                  | Architecture Design (unit/int reference)          |
| Input (Auxiliary)  | specs/cas.md                                                                  | Component Architecture (integration interfaces)         |
| Input (Auxiliary)  | specs/cis.md                                                                  | Concept Implementations (test value reference)          |
| Input (Auxiliary)  | specs/css.md                                                                  | Component Specifications (unit functions)         |
| Input (Reference)  | source/                                                                       | Source Code (e2e component structure)          |
| Output   | tests/unit/*.unit.test.*                                                      | Unit tests                 |
| Output   | tests/integration/*.integration.test.*                                        | Integration tests          |
| Output   | tests/e2e/*.e2e.test.*                                                        | E2E tests                  |
| Output   | {project.task.path}/{project.task.filename.report} (report_name="validation") | Test validation report     |
