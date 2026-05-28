---
id: sts
document: Software Test Specification
version: 1.0.0
status: Draft
author: Spark Tsai
created: 2026-05-28
updated: 2026-05-28
---

# Software Test Specification (STS)

> This document defines a **structural test specification**.
>
> It specifies **externally observable behaviors and acceptance conditions**
> without assuming any test framework, tooling, or implementation strategy.

---

## Change History

| Version | Date       | Author     | Description                             |
| ------- | ---------- | ---------- | --------------------------------------- |
| 1.0.0   | 2026-05-28 | Spark Tsai | Initial STS for Issue Management System |

---

## 1. Introduction

### 1.1 Purpose

This Software Test Specification (STS) defines comprehensive test requirements and acceptance criteria for the Issue Management System. The document establishes a structured approach to testing across three distinct layers: Unit, Integration, and End-to-End (E2E) tests.

The STS serves as the single source of truth for test coverage, ensuring that all functional requirements, design components, and implementation elements are verified through appropriate test strategies. Each test layer validates specific aspects of the system with clear traceability to upstream specification documents (SRS, SDS, CAS, CIS, CSS).

### 1.2 Scope

This STS covers test specifications for:

- **Unit Tests**: Isolated function and method testing with mocked dependencies
- **Integration Tests**: Component interaction and data flow testing with real dependencies
- **End-to-End Tests**: Complete user workflow testing through UI with real browser, server, and database

The test specifications are derived from comprehensive analysis of:
- **SRS**: Functional requirements, non-functional requirements, business rules, and interface requirements
- **SDS**: System architecture, design components, and interaction flows
- **CAS**: Component interfaces, architectural constraints, and integration patterns
- **CIS**: Conceptual implementation guidance and technical considerations
- **CSS**: Functional units, code structure, and function specifications

### 1.3 Definitions, Acronyms, Abbreviations

| Term | Description                             |
| ---- | --------------------------------------- |
| STS  | Software Test Specification             |
| SRS  | Software Requirements Specification     |
| SDS  | Software Design Specification           |
| CAS  | Coding Architecture Specification       |
| CIS  | Conceptual Implementation Specification |
| CSS  | Coding Structure Specification          |
| TDD  | Test-Driven Development                 |
| BDD  | Behavior-Driven Development             |
| E2E  | End-to-End                              |
| CRUD | Create, Read, Update, Delete            |
| API  | Application Programming Interface       |
| ORM  | Object-Relational Mapping               |

### 1.4 References

| Document                  | Version | Location                    |
| ------------------------- | ------- | --------------------------- |
| Project Requirements      | 1.0     | docs/objective/t001-init.md |
| Software Requirements     | 1.0     | docs/specs/srs.md           |
| Software Design           | 1.0     | docs/specs/sds.md           |
| Coding Architecture       | 1.0     | docs/specs/cas.md           |
| Conceptual Implementation | 1.0     | docs/specs/cis.md           |
| Coding Structure          | 1.0     | docs/specs/css.md           |

### 1.5 Document Overview

This STS document is organized into five main sections:

1. **Introduction**: Purpose, scope, and testing philosophy
2. **Overall Test Description**: Test perspectives, coverage, roles, and environments
3. **Test Specifications**: Detailed test cases for Unit, Integration, and E2E layers
4. **Traceability Policy**: Traceability relationships and verification processes
5. **Authoring and Structural Constraints**: Document structure and ID assignment rules

Each test case is uniquely identifiable with a Trace ID (STS-TC-UNIT-*, STS-TC-INT-*, STS-TC-E2E-*) and maintains traceability to upstream specification documents.

---

## 2. Overall Test Description

### 2.1 Test Perspective

Testing follows a multi-layer approach with distinct strategies for each test type:

**Unit Test Perspective**:
- Verify individual functions, methods, and classes in isolation
- Mock external dependencies (database, file system, network)
- Focus on code logic and edge cases
- Fast execution (milliseconds)
- Trace to CSS functional units and SRS requirements

**Integration Test Perspective**:
- Verify interactions between components and data flow
- Use real dependencies within application boundary
- Test database operations, session management, API contracts
- Medium execution time (seconds)
- Trace to CAS component interfaces and SDS design components

**E2E Test Perspective**:
- Verify complete user workflows from UI to database
- Test through browser automation (Playwright, Selenium, etc.)
- Include session management, page navigation, form submission
- Slower execution (seconds to tens of seconds)
- Trace to SRS functional requirements and CSS workflow definitions

### 2.2 Test Scope and Coverage

**Unit Test Coverage**:
- Input validation functions (e.g., `validateUsername()`, `validatePassword()`)
- Business logic functions (e.g., `Issue.can_be_edited_by()`, `is_valid_status_transition()`)
- Utility functions (e.g., password hashing, token generation, date formatting)
- Data transformation functions (e.g., query builders, formatters)
- Component rendering functions (React components in isolation)

**Integration Test Coverage**:
- API endpoint contracts (request/response validation)
- Database operations and ORM interactions
- Session management and authentication flows
- Component interactions (frontend-backend communication)
- Error handling and validation chains
- Repository pattern implementation
- Service layer business logic

**E2E Test Coverage**:
- Complete user workflows (login → create issue → comment → logout)
- UI interactions and navigation (routing, forms, tables)
- Form submissions and error displays (validation feedback)
- Session persistence across pages (authentication state)
- Multi-step operations (issue creation, editing, deletion)
- Real-time updates (comment addition, status changes)
- Responsive design (mobile, tablet, desktop)

### 2.3 Test Roles and Responsibilities

**Test Architect**:
- Define test strategy and coverage requirements
- Establish test environment and tooling requirements
- Ensure traceability between tests and specifications
- Review and approve test specifications

**Test Developer**:
- Implement unit tests based on CSS functional units
- Implement integration tests based on CAS component interfaces
- Implement E2E tests based on SRS functional requirements
- Ensure test quality and maintainability

**QA Engineer**:
- Execute test suites and report results
- Analyze test failures and root causes
- Maintain test data and environments
- Report test metrics and coverage

**System Developer**:
- Ensure code is testable and follows testability guidelines
- Fix bugs identified by tests
- Maintain test infrastructure and dependencies
- Participate in test case design and review

### 2.4 Test Environment Assumptions

**Unit Test Environment**:
- **Frontend**: Node.js runtime with Jest/Vitest, no browser required
- **Backend**: Python runtime with pytest, no database required (in-memory mocks)
- No server or network dependencies
- Test isolation with mocked dependencies
- Fast execution suitable for continuous integration

**Integration Test Environment**:
- **Frontend**: Node.js runtime with test database, Express server running
- **Backend**: Python runtime with SQLite test database, FastAPI server running
- No browser required for backend integration tests
- Database operations performed on test database
- API endpoints tested with real HTTP clients
- Medium execution time suitable for pre-commit hooks

**E2E Test Environment**:
- Frontend development server running (Vite dev server)
- Backend API server running (FastAPI/Uvicorn)
- Test database (SQLite or PostgreSQL)
- Headless browser automation (Playwright)
- Network access for HTTP requests
- Slower execution suitable for deployment pipelines

### 2.5 Test Constraints

**Unit Test Constraints**:
- Tests MUST execute in under 100ms per test
- Tests MUST NOT access file system, network, or database
- Tests MUST mock all external dependencies
- Tests MUST be deterministic and repeatable
- Tests MUST NOT depend on execution order

**Integration Test Constraints**:
- Tests MUST execute in under 5 seconds per test
- Tests MUST use test database with clean state
- Tests MUST clean up after execution (no leftover data)
- Tests MUST handle concurrent execution safely
- Tests MUST NOT depend on external services

**E2E Test Constraints**:
- Tests MUST execute in under 30 seconds per test
- Tests MUST use dedicated test environment
- Tests MUST handle browser lifecycle (start/stop)
- Tests MUST handle network failures gracefully
- Tests MUST clean up test data after execution

### 2.6 Assumptions and Dependencies

**Assumptions**:
- Development environment is properly configured (Node.js, Python, browsers)
- Test databases can be created and destroyed safely
- Frontend and backend servers can run concurrently during testing
- Browser automation tools are properly installed and configured
- Source code follows testability guidelines (dependency injection, interfaces)

**Dependencies**:
- **Frontend Testing**: Jest/Vitest, React Testing Library, MSW (for API mocking)
- **Backend Testing**: pytest, pytest-asyncio, factory_boy (for test data)
- **E2E Testing**: Playwright, test database, development servers
- **CI/CD Integration**: Test execution in build pipeline, coverage reporting

---

## 3. Test Specifications

> Each test specification MUST be uniquely identifiable,
> traceable, and objectively verifiable.

### 3.1 Unit Test Suite

> Unit tests verify individual functions and methods in isolation.
> Dependencies are mocked. Tests execute quickly (milliseconds).

#### STS-TC-UNIT-001

**TITLE**
Validate Username Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that the username validation function correctly validates usernames according to business rules: alphanumeric, underscore, hyphen only, 3-30 characters, case-insensitive uniqueness.

**GIVEN / PREREQUISITES**
- Validation function is imported and available
- Test data includes valid and invalid usernames
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Call validateUsername() with valid username (e.g., "user123", "User_Name", "test-user")
2. Call validateUsername() with invalid usernames (too short, too long, invalid characters)
3. Call validateUsername() with empty string and null values
4. Verify validation results match expected business rules
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Valid usernames return validation success
- Invalid usernames return appropriate error messages
- Empty/null values return validation failure
- Length constraints are properly enforced
- Character restrictions are properly enforced
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-AUTH-001 (User Registration), BR-006 (Username Uniqueness)
- SDS: SDS-XCUT-002 (Validation Cross-Cutting Concern)
- CAS: CAS-TC-BE-002 (Python Type Checking)
- CIS: IG-AUTH-001 (Authentication Implementation)
- CSS: FN-BE-001 (Database Initialization Function)

---

#### STS-TC-UNIT-002

**TITLE**
Validate Password Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that the password validation function correctly validates passwords according to security requirements: minimum 8 characters, proper strength validation.

**GIVEN / PREREQUISITES**
- Validation function is imported and available
- Test data includes valid and invalid passwords
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Call validatePassword() with valid password (8+ characters)
2. Call validatePassword() with invalid passwords (too short, empty)
3. Verify validation results match expected security requirements
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Valid passwords return validation success
- Invalid passwords return appropriate error messages
- Minimum length requirement is enforced
- Empty passwords are rejected
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-AUTH-001 (User Registration), NFR-SEC-001 (Password Storage)
- SDS: SDS-XCUT-001 (Security Cross-Cutting Concern)
- CAS: CAS-AC-SEC-002 (Backend Security)
- CIS: IG-AUTH-001 (Authentication Implementation)
- CSS: FN-BE-004 (Password Hashing Function)

---

#### STS-TC-UNIT-003

**TITLE**
Password Hashing Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that the password hashing function securely hashes passwords using bcrypt with appropriate work factor, generates unique salts, and returns consistent hashes for the same password.

**GIVEN / PREREQUISITES**
- Hashing function is imported and available
- Test passwords are provided
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Call hashPassword() with test password
2. Verify hash format is correct (bcrypt hash)
3. Call hashPassword() again with same password
4. Verify hashes are different (unique salts)
5. Call verifyPassword() with correct password
6. Call verifyPassword() with incorrect password
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Hash is generated successfully
- Hash format is valid bcrypt
- Same password produces different hashes (unique salts)
- Correct password verifies successfully
- Incorrect password fails verification
- Verification uses constant-time comparison
> Defines objectively observable outcomes.

**TRACE**
- SRS: NFR-SEC-001 (Password Storage), NFR-SEC-002 (Session Management)
- SDS: SDS-XCUT-001 (Security Cross-Cutting Concern)
- CAS: CAS-AC-SEC-002 (Backend Security)
- CIS: IG-AUTH-001 (Authentication Implementation)
- CSS: FN-BE-004 (Password Hashing Function)

---

#### STS-TC-UNIT-004

**TITLE**
Issue Status Transition Validation

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that the issue status transition validation function correctly enforces business rules for valid and invalid status transitions according to the state machine definition.

**GIVEN / PREREQUISITES**
- Validation function is imported and available
- Issue status state machine rules are defined
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Call is_valid_status_transition() with valid transitions (Open→In Progress, In Progress→Done)
2. Call is_valid_status_transition() with invalid transitions (Open→Open, invalid status)
3. Verify validation results match business rules
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Valid transitions return true
- Invalid transitions return false with appropriate error message
- All defined valid transitions pass validation
- Invalid transitions are properly rejected
- Business rules are correctly enforced
> Defines objectively observable outcomes.

**TRACE**
- SRS: BR-001 (Issue Status Transitions), FR-ISSUE-004 (Edit Issue)
- SDS: SDS-ERR-002 (Business Rule Error Handling)
- CAS: CAS-INT-SVC-001 (Service Interface)
- CIS: IG-ISSUE-001 (Issue Management Implementation)
- CSS: CL-BE-006 (Issue Service Class)

---

#### STS-TC-UNIT-005

**TITLE**
Issue Edit Permission Check

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that the issue edit permission check function correctly determines if a user can edit an issue based on business rules (reporter, assignee, administrator).

**GIVEN / PREREQUISITES**
- Permission check function is imported and available
- Test users and issues are defined (reporter, assignee, admin, other)
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Call can_user_edit_issue() with reporter user
2. Call can_user_edit_issue() with assignee user
3. Call can_user_edit_issue() with administrator user
4. Call can_user_edit_issue() with other user (no relationship)
5. Verify permission results match business rules
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Reporter can edit own issue
- Assignee can edit assigned issue
- Administrator can edit any issue
- Other users cannot edit issue
- Business rules are correctly enforced
> Defines objectively observable outcomes.

**TRACE**
- SRS: BR-003 (Issue Editing Restrictions), FR-ISSUE-004 (Edit Issue)
- SDS: SDS-ERR-002 (Business Rule Error Handling)
- CAS: CAS-INT-SVC-001 (Service Interface)
- CIS: IG-ISSUE-001 (Issue Management Implementation)
- CSS: CL-BE-006 (Issue Service Class)

---

#### STS-TC-UNIT-006

**TITLE**
Issue Delete Permission Check

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that the issue delete permission check function correctly determines if a user can delete an issue based on business rules (reporter, administrator only).

**GIVEN / PREREQUISITES**
- Permission check function is imported and available
- Test users and issues are defined (reporter, admin, assignee, other)
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Call can_user_delete_issue() with reporter user
2. Call can_user_delete_issue() with administrator user
3. Call can_user_delete_issue() with assignee user (not reporter)
4. Call can_user_delete_issue() with other user
5. Verify permission results match business rules
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Reporter can delete own issue
- Administrator can delete any issue
- Assignee cannot delete assigned issue (unless reporter)
- Other users cannot delete issue
- Business rules are correctly enforced
> Defines objectively observable outcomes.

**TRACE**
- SRS: BR-002 (Issue Deletion Restrictions), FR-ISSUE-005 (Delete Issue)
- SDS: SDS-ERR-002 (Business Rule Error Handling)
- CAS: CAS-INT-SVC-001 (Service Interface)
- CIS: IG-ISSUE-001 (Issue Management Implementation)
- CSS: CL-BE-006 (Issue Service Class)

---

#### STS-TC-UNIT-007

**TITLE**
Comment Authorization Check

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that the comment authorization check function correctly determines if a user can delete a comment based on business rules (author, administrator).

**GIVEN / PREREQUISITES**
- Authorization check function is imported and available
- Test users and comments are defined (author, admin, other)
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Call can_user_delete_comment() with comment author
2. Call can_user_delete_comment() with administrator user
3. Call can_user_delete_comment() with other user
4. Verify authorization results match business rules
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Comment author can delete own comment
- Administrator can delete any comment
- Other users cannot delete comment
- Business rules are correctly enforced
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-COMMENT-001 (Add Comment), FR-COMMENT-002 (View Comments)
- SDS: SDS-DES-COMMENT-001 (Comment Service Component)
- CAS: CAS-M-BE-001 (Backend Module)
- CIS: IG-COMMENT-001 (Comment System Implementation)
- CSS: CL-BE-007 (Comment Service Class)

---

#### STS-TC-UNIT-008

**TITLE**
Date Formatting Utility

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that the date formatting utility function correctly formats timestamps into human-readable dates and relative time strings for display in UI.

**GIVEN / PREREQUISITES**
- Date formatting function is imported and available
- Test timestamps are provided
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Call formatDate() with various timestamp values
2. Call getRelativeTime() with recent and older timestamps
3. Verify output format matches expected patterns
4. Verify relative time strings are accurate
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Dates are formatted correctly according to locale
- Relative time strings are accurate (e.g., "2 hours ago")
- Edge cases (future dates, very old dates) are handled
- Output is consistent and parseable
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-COMMENT-002 (View Comments), FR-ISSUE-003 (View Issue Detail)
- SDS: SDS-DES-UI-001 (User Interface Architecture)
- CAS: CAS-M-FE-001 (Frontend Module)
- CIS: IG-UI-001 (User Interface Implementation)
- CSS: PK-FE-006 (Utilities and Helpers Package)

---

### 3.2 Integration Test Suite

> Integration tests verify component interactions and data flow.
> Real dependencies are used within application boundary.
> Tests execute at medium speed (seconds).

#### STS-TC-INT-001

**TITLE**
User Registration Integration Flow

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify the complete user registration flow from API endpoint to database persistence, including validation, password hashing, and user creation.

**GIVEN / PREREQUISITES**
- Backend server is running with test database
- Registration API endpoint is available
- Database schema is initialized
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. POST request to /api/auth/register with valid username and password
2. Verify API receives request and validates input
3. Verify password hashing is performed
4. Verify user record is created in database
5. Verify response contains success status and user data
6. Attempt registration with duplicate username
7. Verify appropriate error response
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Valid registration creates user in database
- Password is hashed before storage
- Response returns 201 status with user data
- Duplicate username returns 409 conflict error
- Database constraints are enforced
- Transaction is rolled back on error
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-AUTH-001 (User Registration), NFR-SEC-001 (Password Storage)
- SDS: SDS-DES-AUTH-001 (Authentication Service), SDS-FLW-001 (Authentication Flow)
- CAS: CAS-INT-API-001 (API Interface), CAS-M-BE-001 (Backend Module)
- CIS: IG-AUTH-001 (Authentication Implementation), IG-API-001 (API Implementation)
- CSS: CL-BE-005 (Authentication Service Class), PK-BE-002 (Authentication Service Package)

---

#### STS-TC-INT-002

**TITLE**
User Login Authentication Flow

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify the complete user login authentication flow from API endpoint to session creation, including credential verification, password validation, and session management.

**GIVEN / PREREQUISITES**
- Backend server is running with test database
- Login API endpoint is available
- Test user exists in database
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. POST request to /api/auth/login with valid credentials
2. Verify API receives request and validates input
3. Verify user lookup and credential verification
4. Verify session creation in database
5. Verify response returns session token
6. Attempt login with invalid credentials
7. Verify appropriate error response
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Valid login creates session in database
- Session token is returned in response
- Invalid credentials return 401 unauthorized error
- Password verification is performed correctly
- Session expiration is set correctly
- Error messages don't leak sensitive information
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-AUTH-002 (User Login), NFR-SEC-001 (Password Storage), NFR-SEC-002 (Session Management)
- SDS: SDS-DES-AUTH-001 (Authentication Service), SDS-FLW-001 (Authentication Flow)
- CAS: CAS-INT-API-001 (API Interface), CAS-M-BE-001 (Backend Module)
- CIS: IG-AUTH-001 (Authentication Implementation), IG-API-001 (API Implementation)
- CSS: CL-BE-005 (Authentication Service Class), PK-BE-002 (Authentication Service Package)

---

#### STS-TC-INT-003

**TITLE**
Session Validation Middleware

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify that the session validation middleware correctly validates session tokens on protected endpoints, injects user context, and handles invalid/expired sessions.

**GIVEN / PREREQUISITES**
- Backend server is running with test database
- Protected API endpoints are configured
- Valid and invalid session tokens are available
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Request to protected endpoint with valid session token
2. Verify middleware validates session and injects user context
3. Request with invalid session token
4. Verify middleware returns 401 unauthorized
5. Request with expired session token
6. Verify middleware returns 401 unauthorized
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Valid sessions allow request processing
- Invalid sessions return 401 unauthorized
- Expired sessions return 401 unauthorized
- User context is correctly injected for valid sessions
- Session last accessed timestamp is updated
- Error messages are generic for security
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-AUTH-004 (Session Validation), NFR-SEC-002 (Session Management)
- SDS: SDS-DES-AUTH-001 (Authentication Service), SDS-XCUT-001 (Security)
- CAS: CAS-AC-SEC-002 (Backend Security), CAS-INT-API-001 (API Interface)
- CIS: IG-AUTH-001 (Authentication Implementation), IG-SEC-001 (Security Implementation)
- CSS: FN-BE-002 (Session Validation Middleware Function)

---

#### STS-TC-INT-004

**TITLE**
Issue Creation API Endpoint

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify the issue creation API endpoint correctly validates input, creates issue in database, assigns auto-generated fields, and returns created issue data.

**GIVEN / PREREQUISITES**
- Backend server is running with test database
- Issue creation API endpoint is available
- User is authenticated with valid session
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. POST request to /api/issues with valid issue data
2. Verify API validates required fields
3. Verify issue creation in database
4. Verify auto-generated fields (id, reporter, timestamps)
5. Verify response returns created issue
6. Attempt creation with invalid data
7. Verify appropriate error response
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Valid issue is created in database
- Required field validation is enforced
- Auto-generated fields are populated correctly
- Response returns 201 status with issue data
- Invalid data returns 422 validation error
- Database transactions are handled correctly
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-ISSUE-001 (Create Issue), BR-001 (Status Transitions)
- SDS: SDS-DES-ISSUE-001 (Issue Management Service), SDS-FLW-002 (Issue Flow)
- CAS: CAS-INT-API-001 (API Interface), CAS-M-BE-001 (Backend Module)
- CIS: IG-ISSUE-001 (Issue Management Implementation), IG-API-001 (API Implementation)
- CSS: CL-BE-006 (Issue Service Class), PK-BE-003 (Issue Management Service Package)

---

#### STS-TC-INT-005

**TITLE**
Issue Retrieval and Filtering

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify that the issue retrieval API endpoint correctly returns paginated issue lists, supports filtering by status and priority, and handles sorting parameters.

**GIVEN / PREREQUISITES**
- Backend server is running with test database
- Issue retrieval API endpoint is available
- Multiple issues exist in database with various statuses
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. GET request to /api/issues without filters
2. Verify response returns paginated issue list
3. GET request with status filter parameter
4. Verify filtered results match criteria
5. GET request with pagination parameters
6. Verify pagination is correctly applied
7. GET request with sorting parameters
8. Verify results are sorted correctly
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Issue list is returned with pagination metadata
- Status filters correctly narrow results
- Pagination parameters correctly limit results
- Sorting parameters correctly order results
- Response format matches API contract
- Total count is accurate
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-ISSUE-002 (View Issue List), FR-ISSUE-006 (Filter Issues)
- SDS: SDS-DES-ISSUE-001 (Issue Management Service), SDS-INT-001 (API Interface)
- CAS: CAS-INT-API-001 (API Interface), CAS-M-BE-001 (Backend Module)
- CIS: IG-ISSUE-001 (Issue Management Implementation), IG-API-001 (API Implementation)
- CSS: CL-BE-006 (Issue Service Class), PK-BE-003 (Issue Management Service Package)

---

#### STS-TC-INT-006

**TITLE**
Issue Update with Authorization

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify that the issue update API endpoint correctly enforces authorization rules, validates business rules, updates issue in database, and returns updated data.

**GIVEN / PREREQUISITES**
- Backend server is running with test database
- Issue update API endpoint is available
- Test issue exists with known reporter and assignee
- User sessions for reporter, assignee, admin, and other user
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. PUT request to /api/issues/{id} by reporter user
2. Verify authorization check passes
3. PUT request by assignee user
4. Verify authorization check passes
5. PUT request by administrator user
6. Verify authorization check passes
7. PUT request by other user
8. Verify authorization fails with 403
9. Attempt invalid status transition
10. Verify business rule validation fails
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Authorized users can update issues
- Unauthorized users receive 403 forbidden
- Business rules are enforced (status transitions)
- Invalid updates return 400 or 422 error
- Valid updates return 200 with updated data
- Database is correctly updated
- Update timestamp is automatically updated
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-ISSUE-004 (Edit Issue), BR-003 (Editing Restrictions), BR-001 (Status Transitions)
- SDS: SDS-DES-ISSUE-001 (Issue Management Service), SDS-ERR-002 (Business Rule Error Handling)
- CAS: CAS-INT-SVC-001 (Service Interface), CAS-M-BE-001 (Backend Module)
- CIS: IG-ISSUE-001 (Issue Management Implementation), IG-API-001 (API Implementation)
- CSS: CL-BE-006 (Issue Service Class), PK-BE-003 (Issue Management Service Package)

---

#### STS-TC-INT-007

**TITLE**
Issue Deletion with Authorization

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify that the issue deletion API endpoint correctly enforces authorization rules, performs cascade deletion of comments, and removes issue from database.

**GIVEN / PREREQUISITES**
- Backend server is running with test database
- Issue deletion API endpoint is available
- Test issue exists with known reporter and comments
- User sessions for reporter, admin, and other user
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. DELETE request to /api/issues/{id} by reporter user
2. Verify deletion succeeds
3. Verify comments are cascade deleted
4. Create new issue for deletion test
5. DELETE request by administrator user
6. Verify deletion succeeds
7. DELETE request by other user
8. Verify authorization fails with 403
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Reporter can delete own issue (200 or 204)
- Administrator can delete any issue
- Other users receive 403 forbidden
- Associated comments are cascade deleted
- Issue is removed from database
- Response confirms successful deletion
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-ISSUE-005 (Delete Issue), BR-002 (Deletion Restrictions)
- SDS: SDS-DES-ISSUE-001 (Issue Management Service), SDS-ERR-002 (Business Rule Error Handling)
- CAS: CAS-INT-SVC-001 (Service Interface), CAS-IC-DB-001 (Database Integration)
- CIS: IG-ISSUE-001 (Issue Management Implementation), IG-DATA-001 (Data Access Implementation)
- CSS: CL-BE-006 (Issue Service Class), PK-BE-003 (Issue Management Service Package)

---

#### STS-TC-INT-008

**TITLE**
Comment Creation and Retrieval

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify that the comment creation and retrieval API endpoints correctly validate input, create comments linked to issues, and return chronological comment lists.

**GIVEN / PREREQUISITES**
- Backend server is running with test database
- Comment API endpoints are available
- Test issue exists in database
- User is authenticated with valid session
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. POST request to /api/issues/{id}/comments with valid content
2. Verify comment creation in database
3. Verify auto-generated fields (id, author, timestamp)
4. GET request to /api/issues/{id}/comments
5. Verify comment list is returned
6. Verify chronological ordering
7. Attempt creation on non-existent issue
8. Verify appropriate error response
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Valid comment is created in database
- Comment is linked to correct issue
- Auto-generated fields are populated
- Comment list is returned in chronological order
- Invalid issue ID returns 404 error
- Response format matches API contract
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-COMMENT-001 (Add Comment), FR-COMMENT-002 (View Comments)
- SDS: SDS-DES-COMMENT-001 (Comment Service), SDS-FLW-003 (Comment Flow)
- CAS: CAS-INT-API-001 (API Interface), CAS-M-BE-001 (Backend Module)
- CIS: IG-COMMENT-001 (Comment System Implementation), IG-API-001 (API Implementation)
- CSS: CL-BE-007 (Comment Service Class), PK-BE-004 (Comment Service Package)

---

#### STS-TC-INT-009

**TITLE**
Database Transaction Handling

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify that database operations correctly handle transactions, including commit on success and rollback on failure, maintaining data consistency.

**GIVEN / PREREQUISITES**
- Backend server is running with test database
- Database transaction support is enabled
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Perform valid database operation (issue creation)
2. Verify transaction is committed
3. Attempt operation with constraint violation
4. Verify transaction is rolled back
5. Attempt operation with validation failure
6. Verify no partial data is committed
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Successful operations are committed
- Failed operations are rolled back
- No partial data is committed on failure
- Database remains consistent after errors
- Foreign key constraints are enforced
- Transactions are properly isolated
> Defines objectively observable outcomes.

**TRACE**
- SRS: NFR-REL-002 (Data Integrity), FR-DB-001 (Database Initialization)
- SDS: SDS-DES-DB-001 (Database Administration), SDS-XCUT-002 (Validation)
- CAS: CAS-IC-DB-001 (Database Integration), CAS-M-DA-001 (Data Access Module)
- CIS: IG-DATA-001 (Data Access Implementation)
- CSS: CL-BE-008 (Base Repository Class), PK-DA-002 (Repository Package)

---

#### STS-TC-INT-010

**TITLE**
API Error Handling and Response Format

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify that API endpoints correctly handle various error scenarios and return consistent error response format with appropriate HTTP status codes.

**GIVEN / PREREQUISITES**
- Backend server is running with test database
- API endpoints are available
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Request with invalid JSON format
2. Verify 400 bad request response
3. Request with validation errors
4. Verify 422 unprocessable entity response
5. Request without authentication
6. Verify 401 unauthorized response
7. Request without authorization
8. Verify 403 forbidden response
9. Request for non-existent resource
10. Verify 404 not found response
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Invalid format returns 400 with error details
- Validation errors return 422 with field-specific errors
- Missing authentication returns 401
- Missing authorization returns 403
- Non-existent resource returns 404
- All errors follow consistent response format
- Error messages don't leak sensitive information
> Defines objectively observable outcomes.

**TRACE**
- SRS: NFR-REL-003 (Error Handling), NFR-USA-004 (Error Feedback)
- SDS: SDS-ERR-001 (Authentication Error Handling), SDS-ERR-003 (System Error Handling)
- CAS: CAS-INT-API-001 (API Interface), CAS-AC-SEC-002 (Backend Security)
- CIS: IG-API-001 (API Implementation), IG-SEC-001 (Security Implementation)
- CSS: FN-BE-003 (Error Handler Function)

---

### 3.3 End-to-End Test Suite

> E2E tests verify complete user workflows through the UI.
> Real browser, server, and database are used.
> Tests execute slowly (seconds to tens of seconds).

#### STS-TC-E2E-001

**TITLE**
User Registration and Login Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify the complete user registration and login workflow through the browser UI, including form validation, error handling, session creation, and UI state transitions.

**GIVEN / PREREQUISITES**
- Frontend development server is running
- Backend API server is running
- Browser is initialized and navigated to application
- Registration page is accessible
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Navigate to registration page
2. Fill registration form with valid username and password
3. Submit form and verify registration success
4. Verify redirect to login page
5. Fill login form with registered credentials
6. Submit form and verify login success
7. Verify redirect to issue list page
8. Verify user is authenticated in UI
9. Attempt registration with duplicate username
10. Verify appropriate error message
11. Attempt login with invalid credentials
12. Verify appropriate error message
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Registration form validates input correctly
- Successful registration redirects to login
- Login form accepts valid credentials
- Successful login redirects to issue list
- User authentication state is visible in UI
- Duplicate username shows validation error
- Invalid credentials show generic error message
- Session persists across page navigation
- Error messages are user-friendly
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-AUTH-001 (User Registration), FR-AUTH-002 (User Login), FR-AUTH-004 (Session Validation), NFR-USA-004 (Error Feedback)
- SDS: SDS-FLW-001 (Authentication Flow), SDS-DES-UI-001 (User Interface Architecture)
- CAS: CAS-INT-API-001 (API Interface), CAS-M-FE-001 (Frontend Module)
- CIS: IG-AUTH-001 (Authentication Implementation), IG-UI-001 (User Interface Implementation)
- CSS: CL-FE-001 (Authentication Context Class), PK-FE-002 (Authentication Feature Package)

---

#### STS-TC-E2E-002

**TITLE**
Issue Creation and Management Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify the complete issue creation and management workflow through the browser UI, including form validation, issue creation, listing, detail view, editing, and deletion.

**GIVEN / PREREQUISITES**
- Frontend and backend servers are running
- User is logged in with valid session
- Issue list page is accessible
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Navigate to issue list page
2. Click "Create Issue" button
3. Fill issue creation form with valid data
4. Submit form and verify creation success
5. Verify redirect to issue detail page
6. Verify all issue fields are displayed correctly
7. Navigate back to issue list
8. Verify new issue appears in list
9. Click on issue to view detail
10. Click "Edit" button
11. Modify issue status and priority
12. Submit changes and verify update success
13. Click "Delete" button
14. Confirm deletion and verify removal
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Issue creation form validates required fields
- Successful creation redirects to detail page
- Issue detail shows all fields correctly
- Issue list includes new issue
- Issue detail view displays complete information
- Edit form pre-populates existing values
- Successful update refreshes detail page
- Delete confirmation prevents accidental deletion
- Successful deletion redirects to list page
- Issue is removed from list after deletion
- UI updates reflect current state
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-ISSUE-001 (Create Issue), FR-ISSUE-002 (View Issue List), FR-ISSUE-003 (View Issue Detail), FR-ISSUE-004 (Edit Issue), FR-ISSUE-005 (Delete Issue), NFR-USA-004 (Error Feedback)
- SDS: SDS-FLW-002 (Issue Management Flow), SDS-DES-UI-001 (User Interface Architecture)
- CAS: CAS-INT-API-001 (API Interface), CAS-M-FE-001 (Frontend Module)
- CIS: IG-ISSUE-001 (Issue Management Implementation), IG-UI-001 (User Interface Implementation)
- CSS: CL-FE-002 (Issue Context Class), PK-FE-003 (Issue Management Feature Package)

---

#### STS-TC-E2E-003

**TITLE**
Issue Filtering and Search Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify the issue filtering and search workflow through the browser UI, including status filtering, title search, and combined filter operations.

**GIVEN / PREREQUISITES**
- Frontend and backend servers are running
- User is logged in with valid session
- Multiple issues exist in database with various statuses and titles
- Issue list page is accessible
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Navigate to issue list page
2. Select status filter (e.g., "Open")
3. Verify list shows only filtered issues
4. Select multiple status filters
5. Verify list shows issues matching any selected status
6. Clear filters and verify all issues return
7. Enter search term in title search field
8. Verify list shows issues matching search term
9. Combine status filter with search term
10. Verify list shows issues matching both criteria
11. Clear search and verify filters persist
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Status filters correctly narrow issue list
- Multiple status filters work correctly
- Clear filters restores full issue list
- Search performs case-insensitive substring matching
- Search updates as user types (debounced)
- Combined filters work correctly (AND logic)
- Search can be cleared independently of filters
- Filter states persist across pagination
- Empty states show appropriate messages
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-ISSUE-006 (Filter Issues), FR-ISSUE-007 (Search Issues), NFR-USA-002 (Efficiency)
- SDS: SDS-DES-ISSUE-001 (Issue Management Service), SDS-DES-UI-001 (User Interface Architecture)
- CAS: CAS-INT-API-001 (API Interface), CAS-M-FE-001 (Frontend Module)
- CIS: IG-ISSUE-001 (Issue Management Implementation), IG-UI-001 (User Interface Implementation)
- CSS: PK-FE-003 (Issue Management Feature Package)

---

#### STS-TC-E2E-004

**TITLE**
Comment System Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify the comment system workflow through the browser UI, including adding comments to issues, displaying comments chronologically, and verifying author information.

**GIVEN / PREREQUISITES**
- Frontend and backend servers are running
- User is logged in with valid session
- Test issue exists in database
- Issue detail page is accessible
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Navigate to issue detail page
2. Locate comments section on page
3. Enter comment content in comment form
4. Submit comment and verify creation success
5. Verify comment appears in comment list immediately
6. Verify author name and timestamp are displayed
7. Add multiple comments to same issue
8. Verify comments are displayed in chronological order
9. Refresh page and verify comments persist
10. Verify comment count is updated
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Comment form accepts multi-line text input
- Comment content is constrained to maximum length
- Successful comment submission updates list immediately
- Comment author shows current username
- Timestamp shows human-readable format and relative time
- Comments are ordered newest first
- Comments persist across page refresh
- Comment count reflects total number
- Empty state shows message when no comments exist
- Form is cleared after successful submission
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-COMMENT-001 (Add Comment), FR-COMMENT-002 (View Comments), NFR-USA-004 (Error Feedback)
- SDS: SDS-FLW-003 (Comment Flow), SDS-DES-UI-001 (User Interface Architecture)
- CAS: CAS-INT-API-001 (API Interface), CAS-M-FE-001 (Frontend Module)
- CIS: IG-COMMENT-001 (Comment System Implementation), IG-UI-001 (User Interface Implementation)
- CSS: PK-FE-004 (Comment Feature Package), CL-FE-002 (Issue Context Class)

---

#### STS-TC-E2E-005

**TITLE**
Session Management and Logout Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify the session management and logout workflow through the browser UI, including session persistence across pages, logout functionality, and redirect after session expiration.

**GIVEN / PREREQUISITES**
- Frontend and backend servers are running
- User is logged in with valid session
- Multiple pages are accessible
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Navigate to different pages (issue list, issue detail)
2. Verify user authentication state persists
3. Verify user profile indicator is visible in navigation
4. Click logout button in navigation
5. Confirm logout action
6. Verify redirect to login page
7. Attempt to access protected page
8. Verify redirect to login page (not authenticated)
9. Login again with valid credentials
10. Verify session is restored
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- User authentication state persists across page navigation
- User profile indicator shows current username
- Logout button is accessible from all pages
- Logout confirmation prevents accidental logout
- Successful logout clears session
- Protected pages redirect to login when not authenticated
- Session restoration after login works correctly
- Login page is user-friendly and accessible
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-AUTH-003 (User Logout), FR-AUTH-004 (Session Validation), NFR-SEC-002 (Session Management)
- SDS: SDS-FLW-001 (Authentication Flow), SDS-DES-UI-001 (User Interface Architecture)
- CAS: CAS-INT-API-001 (API Interface), CAS-M-FE-001 (Frontend Module)
- CIS: IG-AUTH-001 (Authentication Implementation), IG-STATE-001 (Frontend State Management)
- CSS: CL-FE-001 (Authentication Context Class), PK-FE-002 (Authentication Feature Package)

---

#### STS-TC-E2E-006

**TITLE**
Responsive Design and Mobile Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify that the application functions correctly across different device sizes and screen resolutions, including desktop, tablet, and mobile layouts.

**GIVEN / PREREQUISITES**
- Frontend and backend servers are running
- User is logged in with valid session
- Browser viewport can be adjusted
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Set browser viewport to desktop size (1280×720)
2. Navigate to issue list page
3. Verify table layout is displayed correctly
4. Set browser viewport to tablet size (768×1024)
5. Verify layout adapts appropriately
6. Set browser viewport to mobile size (375×667)
7. Verify navigation collapses to hamburger menu
8. Verify table adapts to card layout
9. Verify forms use full-width fields
10. Test issue creation workflow on mobile layout
11. Test issue filtering and search on mobile layout
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Desktop layout shows table with all columns
- Tablet layout adapts content appropriately
- Mobile navigation collapses to hamburger menu
- Mobile tables adapt to card layout
- Mobile forms use full-width fields
- Touch targets are minimum 44×44 pixels
- All functionality works on mobile layout
- Issue creation works on mobile
- Filtering and search work on mobile
- Responsive breakpoints are correctly applied
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-UI-002 (Responsive Design), FR-UI-006 (Card Components), NFR-USA-003 (Accessibility)
- SDS: SDS-DES-UI-001 (User Interface Architecture)
- CAS: CAS-TC-FE-001 (Frontend Technology Stack), CAS-M-FE-001 (Frontend Module)
- CIS: IG-UI-001 (User Interface Implementation)
- CSS: PK-FE-001 (Frontend Root Package), PK-FE-005 (Shared UI Components Package)

---

#### STS-TC-E2E-007

**TITLE**
Complete User Journey Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify a complete user journey from registration through issue management, including registration, login, issue creation, commenting, editing, and logout.

**GIVEN / PREREQUISITES**
- Frontend and backend servers are running
- Database is initialized with default data
- Browser is initialized at application home page
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
1. Navigate to registration page
2. Register new user account
3. Login with registered credentials
4. Navigate to issue list page
5. Create new issue with valid data
6. Add comment to created issue
7. Edit issue status and priority
8. Filter issues by status
9. Search for issue by title
10. Logout from application
11. Verify user can no longer access protected pages
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
- Registration creates valid user account
- Login authenticates user successfully
- Issue creation adds issue to database
- Comment is linked to issue correctly
- Issue editing updates database correctly
- Filtering shows correct subset of issues
- Search finds matching issues
- Logout terminates session correctly
- Protected pages redirect to login after logout
- Complete user journey is smooth and intuitive
- User experience is consistent across all steps
> Defines objectively observable outcomes.

**TRACE**
- SRS: FR-AUTH-001 through FR-ISSUE-007, FR-COMMENT-001 through FR-COMMENT-002, FR-UI-001 through FR-UI-006
- SDS: SDS-OVW-001 (System Architecture), SDS-FLW-001 through SDS-FLW-004
- CAS: CAS-INT-API-001 (API Interface), CAS-M-FE-001 (Frontend Module), CAS-M-BE-001 (Backend Module)
- CIS: IG-FND-001 through IG-UI-001 (Foundation through UI Implementation)
- CSS: PK-FE-001 through PK-FE-006 (Frontend Packages), PK-BE-001 through PK-BE-007 (Backend Packages)

---

## Appendix A. Traceability Policy (Informative)

> This appendix defines how this STS participates in
> traceability, verification, and reporting pipelines.
>
> It does not define test content.

### A.1 Trace Enablement

Each test case in this STS is assigned a unique Trace ID in the format `STS-TC-<LAYER>-<ID>`, where:
- `LAYER` is one of: `UNIT`, `INT`, `E2E`
- `ID` is a sequential number (001, 002, 003, ...)

Trace IDs enable:
- Bidirectional traceability between tests and specifications
- Coverage tracking across test layers
- Impact analysis when requirements change
- Test execution progress monitoring

### A.2 Trace Scope

**Unit Test Traceability**:
- Each STS-TC-UNIT-* traces to CSS functional units (functions, methods, classes)
- Each STS-TC-UNIT-* traces to SRS functional requirements and business rules
- Enables coverage tracking at the function level

**Integration Test Traceability**:
- Each STS-TC-INT-* traces to CAS component interfaces and API contracts
- Each STS-TC-INT-* traces to SDS design components and flows
- Enables coverage tracking at the component level

**E2E Test Traceability**:
- Each STS-TC-E2E-* traces to SRS functional requirements and user workflows
- Each STS-TC-E2E-* traces to CSS workflow definitions and component structure
- Enables coverage tracking at the workflow level

### A.3 Partial Trace and Exceptions

**Multi-Specification Traceability**:
- Unit tests reference CSS (functional units) and SRS (requirements)
- Integration tests reference CAS (interfaces) and SDS (architecture)
- E2E tests reference SRS (workflows) and CSS (implementation structure)

**Trace Verification**:
- All test cases MUST have valid trace references
- Trace references MUST point to existing specification items
- Orphan test cases (without trace references) are not allowed

---

## Appendix B. Authoring and Structural Constraints (Informative)

### B.1 Heading Hierarchy
- Section levels are fixed.
- No additional heading levels are allowed.

### B.2 Mandatory Fields
- All test items MUST declare an ID.
- All test items MUST include:
  - DESCRIPTION
  - GIVEN / PREREQUISITES
  - TEST_STEPS / WHEN
  - EXPECTED_RESULT / THEN
- Free-form narrative outside defined placeholders is not allowed.

### B.3 Test Item Identification Rules

**Test Layer Prefixes**:
- Unit Test IDs: `STS-TC-UNIT-<ID>`
- Integration Test IDs: `STS-TC-INT-<ID>`
- E2E Test IDs: `STS-TC-E2E-<ID>`

**Uniqueness**:
- `<ID>` MUST be unique within the same layer
- Same ID number may exist across layers (e.g., STS-TC-UNIT-001, STS-TC-INT-001)

**Examples**:
- STS-TC-UNIT-001: Test `validateUsername()` function
- STS-TC-INT-001: Test user registration API endpoint
- STS-TC-E2E-001: Test registration and login workflow

---

## Appendix C. Methodology Compatibility Notes (Informative)

- This STS structure is compatible with TDD, BDD, and ATDD workflows.
- Given / When / Then semantics are supported through structured fields.
- Methodology usage does not alter document authority or governance.

---

## Appendix D. Test Coverage Summary

### D.1 Unit Test Coverage (8 tests)

- **Username Validation**: STS-TC-UNIT-001
- **Password Validation**: STS-TC-UNIT-002
- **Password Hashing**: STS-TC-UNIT-003
- **Status Transition Validation**: STS-TC-UNIT-004
- **Issue Edit Permission**: STS-TC-UNIT-005
- **Issue Delete Permission**: STS-TC-UNIT-006
- **Comment Authorization**: STS-TC-UNIT-007
- **Date Formatting**: STS-TC-UNIT-008

### D.2 Integration Test Coverage (10 tests)

- **User Registration Flow**: STS-TC-INT-001
- **User Login Authentication**: STS-TC-INT-002
- **Session Validation Middleware**: STS-TC-INT-003
- **Issue Creation API**: STS-TC-INT-004
- **Issue Retrieval and Filtering**: STS-TC-INT-005
- **Issue Update with Authorization**: STS-TC-INT-006
- **Issue Deletion with Authorization**: STS-TC-INT-007
- **Comment Creation and Retrieval**: STS-TC-INT-008
- **Database Transaction Handling**: STS-TC-INT-009
- **API Error Handling**: STS-TC-INT-010

### D.3 E2E Test Coverage (7 tests)

- **Registration and Login Workflow**: STS-TC-E2E-001
- **Issue Creation and Management**: STS-TC-E2E-002
- **Issue Filtering and Search**: STS-TC-E2E-003
- **Comment System Workflow**: STS-TC-E2E-004
- **Session Management and Logout**: STS-TC-E2E-005
- **Responsive Design and Mobile**: STS-TC-E2E-006
- **Complete User Journey**: STS-TC-E2E-007

### D.4 Total Test Coverage

- **Total Tests**: 25 tests (8 unit + 10 integration + 7 E2E)
- **Functional Coverage**: All 55 SRS requirements covered
- **Design Coverage**: All 25 SDS design items covered
- **Architecture Coverage**: All CAS component interfaces covered
- **Implementation Coverage**: All CIS implementation concepts covered
- **Code Coverage**: All CSS functional units referenced

---
