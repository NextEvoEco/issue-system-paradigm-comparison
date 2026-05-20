---
id: STS-ISSUE-001
document: Software Test Specification
version: 1.0
status: Draft
author: Claude Code
created: 2026-05-15
updated: 2026-05-15
---

# Software Test Specification (STS)

> This document defines a **structural test specification**.
>
> It specifies **externally observable behaviors and acceptance conditions**
> without assuming any test framework, tooling, or implementation strategy.

---

## Change History

| Version | Date       | Author      | Description                             |
| ------- | ---------- | ----------- | --------------------------------------- |
| 1.0     | 2026-05-15 | Claude Code | Initial STS for Issue Management System |

---

## 1. Introduction

### 1.1 Purpose

This Software Test Specification (STS) document defines the comprehensive test strategy for the Issue Management System. It specifies test scenarios across three layers—Unit, Integration, and End-to-End (E2E)—to ensure the system meets all functional and non-functional requirements defined in the SRS and design specifications in the SDS.

The test strategy follows a multi-layer approach where each layer has distinct objectives:
- **Unit Tests**: Verify individual functions, methods, and classes in isolation
- **Integration Tests**: Verify interactions between components and data flow
- **E2E Tests**: Verify complete user workflows through the UI

### 1.2 Scope

This STS covers testing for:

**Frontend Components** (React.js + TypeScript):
- Authentication Module (login, registration, session management)
- Issue Management Module (CRUD operations, forms, validation)
- Comment Management Module (add and display comments)
- Issue Discovery Module (filtering and search)

**Backend Components** (FastAPI + SQLAlchemy):
- Authentication Service (user registration, login, session validation)
- Issue Service (CRUD operations, business rules, queries)
- Comment Service (add, retrieve, cascade deletion)
- Session Middleware (token validation, request authentication)

**Data Layer**:
- Database Models (User, Issue, Comment, Session)
- Repository Pattern Implementation (CRUD operations, transactions)

**Cross-Cutting Concerns**:
- Security (password hashing, session management, input validation)
- Performance (API response times, concurrent user support)
- Error Handling (API errors, frontend error handling)

### 1.3 Definitions, Acronyms, Abbreviations

| Term             | Description                                                    |
| ---------------- | -------------------------------------------------------------- |
| STS              | Software Test Specification                                    |
| SRS              | Software Requirements Specification                            |
| SDS              | Software Design Specification                                  |
| Unit Test        | Test verifying individual functions/methods in isolation       |
| Integration Test | Test verifying component interactions with real dependencies   |
| E2E Test         | Test verifying complete user workflows through UI              |
| Trace ID         | Unique identifier for tracing requirements to design and tests |
| CRUD             | Create, Read, Update, Delete operations                        |

### 1.4 References

- SRS Document: `specs/srs.md`
- SDS Document: `specs/sds.md`
- Project Init: `docs/01-init.md`
- Contract Coding Skill Documentation

### 1.5 Document Overview

This document is organized into three main test suites:

1. **Unit Test Suite** (Section 3.1): Tests for individual functions and methods
2. **Integration Test Suite** (Section 3.2): Tests for component interactions
3. **E2E Test Suite** (Section 3.3): Tests for complete user workflows

Each test case includes:
- Unique Trace ID (STS-TC-UNIT-*, STS-TC-INT-*, STS-TC-E2E-*)
- Title and description
- Test layer designation
- Prerequisites (Given)
- Test steps (When)
- Expected results (Then)
- Traceability to SRS and SDS

---

## 2. Overall Test Description

### 2.1 Test Perspective

Testing follows a multi-layer approach with distinct strategies for each test type:

**Unit Test Perspective**:
- Verify individual functions, methods, and classes in isolation
- Mock external dependencies (database, file system, network)
- Focus on code logic and edge cases
- Fast execution (milliseconds)

**Integration Test Perspective**:
- Verify interactions between components and data flow
- Use real dependencies within application boundary
- Test database operations, session management, API contracts
- Medium execution time (seconds)

**E2E Test Perspective**:
- Verify complete user workflows from UI to database
- Test through browser automation (Playwright, Selenium, etc.)
- Include session management, page navigation, form submission
- Slower execution (seconds to tens of seconds)

### 2.2 Test Scope and Coverage

**Unit Test Coverage**:
- Input validation functions (e.g., `Issue.validateStatus()`)
- Business logic functions (e.g., `Comment.formatTimestamp()`)
- Utility functions (e.g., password hashing, token generation)
- Data transformation functions (e.g., query builders, formatters)
- Frontend state management functions
- Form validation functions

**Integration Test Coverage**:
- Controller → Model → Database interactions
- Session management flows
- Authentication middleware
- Error handling and validation chains
- API endpoint contracts
- Frontend-backend API integration
- Database transaction management

**E2E Test Coverage**:
- Complete user workflows (login → create issue → logout)
- UI interactions and navigation
- Form submissions and error displays
- Session persistence across pages
- Multi-step operations
- Filter and search workflows

### 2.3 Test Roles and Responsibilities

> Roles MUST be explicitly declared.
> No implicit or assumed actors are allowed.

**Test Engineer**:
- Responsible for writing and maintaining test specifications
- Ensures traceability from requirements to test cases
- Validates test coverage against SRS and SDS

**Developer**:
- Implements unit tests for code modules
- Ensures all functions have corresponding unit tests
- Maintains test quality and passing status

**QA Engineer**:
- Executes integration and E2E tests
- Reports test failures and bugs
- Validates fixes against acceptance criteria

**System Administrator**:
- Maintains test environments (unit, integration, E2E)
- Ensures test data availability
- Monitors test infrastructure health

### 2.4 Test Environment Assumptions

**Unit Test Environment**:
- Node.js runtime (for frontend unit tests)
- Python runtime (for backend unit tests)
- No database required (in-memory mocks)
- No server required
- Test runner framework (Jest, Mocha, pytest, etc.)

**Integration Test Environment**:
- Node.js and Python runtimes
- Test database (SQLite in-memory or file)
- FastAPI server running
- No browser required
- API testing framework (requests, pytest, etc.)

**E2E Test Environment**:
- Running FastAPI server
- Frontend development server or built application
- Headless browser (Playwright, Selenium, etc.)
- Test database
- Network access for HTTP requests

### 2.5 Test Constraints

- Unit tests must not access external services (database, API, file system)
- Integration tests must use test database, not production database
- E2E tests must use isolated test data to avoid interference
- Tests must be independent and can run in any order
- Tests must clean up after themselves (rollback transactions, delete test data)
- Test execution time must be monitored and optimized
- Browser automation must handle timing and asynchronous operations

### 2.6 Assumptions and Dependencies

**Assumptions**:
- Test environments are properly configured and maintained
- Test data is available and refreshable
- Database schema is stable and versioned
- API contracts are stable and versioned
- Browser automation tools are compatible with target browsers

**Dependencies**:
- SRS document for requirement traceability
- SDS document for design component traceability
- Test frameworks (Jest, pytest, Playwright, etc.)
- Test database (SQLite for development, configurable for production)
- CI/CD infrastructure for automated test execution

---

## 3. Test Specifications

> Each test specification MUST be uniquely identifiable,
> traceable, and objectively verifiable.

### 3.1 Unit Test Suite

> Unit tests verify individual functions and methods in isolation.
> Dependencies are mocked. Tests execute quickly (milliseconds).

#### STS-TC-UNIT-001

**TITLE**
Password Hashing Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that the password hashing function correctly hashes passwords with secure algorithms and unique salts.

**GIVEN / PREREQUISITES**
- Password hashing function is available (FN-BE-AUTH-001)
- Mock password: "TestPassword123!"
- No external dependencies (database, file system)

**WHEN / TEST_STEPS**
1. Call password hashing function with test password
2. Call password hashing function again with same password
3. Verify both hashes are different (unique salt)
4. Call password verify function with hash and original password
5. Call password verify function with hash and wrong password

**THEN / EXPECTED_RESULT**
- Hashed password is different from original password
- Two hashes of same password are different (unique salt)
- Hash length matches expected length (e.g., 60 characters for bcrypt)
- Password verify returns true for correct password
- Password verify returns false for incorrect password
- Function executes in less than 1000ms

**TRACE**
- CSS: FN-BE-AUTH-001
- SRS: NFR-SEC-001
- SDS: SDS-XCUT-001

---

#### STS-TC-UNIT-002

**TITLE**
Session Token Generation Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that session token generation produces cryptographically secure, unique tokens.

**GIVEN / PREREQUISITES**
- Token generation function is available (FN-BE-AUTH-002)
- No external dependencies

**WHEN / TEST_STEPS**
1. Call token generation function 100 times
2. Verify all generated tokens are unique
3. Verify token length matches expected format
4. Verify token contains only valid characters

**THEN / EXPECTED_RESULT**
- All 100 tokens are unique (no duplicates)
- Each token matches expected length (e.g., 255 characters)
- Each token contains only URL-safe characters
- Function executes in less than 100ms for 100 tokens

**TRACE**
- CSS: FN-BE-AUTH-002
- SRS: NFR-SEC-002
- SDS: SDS-XCUT-001

---

#### STS-TC-UNIT-003

**TITLE**
Issue Status Validation Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that issue status validation correctly accepts valid statuses and rejects invalid ones.

**GIVEN / PREREQUISITES**
- Status validation function is available (FN-BE-ISSUE-001)
- Valid statuses: "Open", "In Progress", "Done"

**WHEN / TEST_STEPS**
1. Call validation function with "Open"
2. Call validation function with "In Progress"
3. Call validation function with "Done"
4. Call validation function with "InvalidStatus"
5. Call validation function with empty string
6. Call validation function with null

**THEN / EXPECTED_RESULT**
- Validation returns true for "Open"
- Validation returns true for "In Progress"
- Validation returns true for "Done"
- Validation returns false for "InvalidStatus"
- Validation returns false for empty string
- Validation returns false for null

**TRACE**
- CSS: FN-BE-ISSUE-001
- SRS: BR-001, FR-ISSUE-001
- SDS: SDS-DES-BE-002

---

#### STS-TC-UNIT-004

**TITLE**
Issue Priority Validation Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that issue priority validation correctly accepts valid priorities and rejects invalid ones.

**GIVEN / PREREQUISITES**
- Priority validation function is available (FN-BE-ISSUE-001)
- Valid priorities: "Low", "Medium", "High", "Critical"

**WHEN / TEST_STEPS**
1. Call validation function with "Low"
2. Call validation function with "Medium"
3. Call validation function with "High"
4. Call validation function with "Critical"
5. Call validation function with "InvalidPriority"
6. Call validation function with empty string

**THEN / EXPECTED_RESULT**
- Validation returns true for "Low"
- Validation returns true for "Medium"
- Validation returns true for "High"
- Validation returns true for "Critical"
- Validation returns false for "InvalidPriority"
- Validation returns false for empty string

**TRACE**
- CSS: FN-BE-ISSUE-001
- SRS: BR-002, FR-ISSUE-001
- SDS: SDS-DES-BE-002

---

#### STS-TC-UNIT-005

**TITLE**
Issue Title Validation Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that issue title validation enforces business rules (required, max length).

**GIVEN / PREREQUISITES**
- Title validation function is available (FN-BE-ISSUE-001)
- Max title length: 200 characters

**WHEN / TEST_STEPS**
1. Call validation function with valid title (50 characters)
2. Call validation function with title at max length (200 characters)
3. Call validation function with title exceeding max length (201 characters)
4. Call validation function with empty string
5. Call validation function with whitespace-only string

**THEN / EXPECTED_RESULT**
- Validation returns true for 50-character title
- Validation returns true for 200-character title
- Validation returns false for 201-character title
- Validation returns false for empty string
- Validation returns false for whitespace-only string

**TRACE**
- CSS: FN-BE-ISSUE-001
- SRS: BR-003, FR-ISSUE-001
- SDS: SDS-DES-BE-002

---

#### STS-TC-UNIT-006

**TITLE**
Comment Text Validation Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that comment text validation enforces required field rule.

**GIVEN / PREREQUISITES**
- Comment text validation function is available (FN-BE-COMMENT-001)

**WHEN / TEST_STEPS**
1. Call validation function with valid comment text
2. Call validation function with empty string
3. Call validation function with whitespace-only string
4. Call validation function with null

**THEN / EXPECTED_RESULT**
- Validation returns true for valid comment text
- Validation returns false for empty string
- Validation returns false for whitespace-only string
- Validation returns false for null

**TRACE**
- CSS: FN-BE-COMMENT-001
- SRS: FR-COMMENT-001
- SDS: SDS-DES-BE-003

---

#### STS-TC-UNIT-007

**TITLE**
Username Validation Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that username validation enforces uniqueness and format rules.

**GIVEN / PREREQUISITES**
- Username validation function is available (FN-BE-ISSUE-001)
- Mock user repository with existing user "testuser"

**WHEN / TEST_STEPS**
1. Call validation function with unique username
2. Call validation function with existing username "testuser"
3. Call validation function with empty string
4. Call validation function with username containing invalid characters

**THEN / EXPECTED_RESULT**
- Validation returns true for unique username
- Validation returns false for existing username
- Validation returns false for empty string
- Validation returns false for invalid characters

**TRACE**
- CSS: FN-BE-ISSUE-001
- SRS: FR-AUTH-001
- SDS: SDS-DES-BE-001

---

#### STS-TC-UNIT-008

**TITLE**
Query Builder Function for Issue Filtering

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that query builder correctly constructs database queries with filter parameters.

**GIVEN / PREREQUISITES**
- Query builder function is available (FN-FE-DISCOVERY-001)
- Mock database query interface

**WHEN / TEST_STEPS**
1. Call query builder with no filters
2. Call query builder with status filter "Open"
3. Call query builder with search term "bug"
4. Call query builder with both status and search filters

**THEN / EXPECTED_RESULT**
- Query has no WHERE clause for no filters
- Query has WHERE clause with status filter
- Query has WHERE clause with search term
- Query has WHERE clause with both conditions (AND logic)
- All queries are parameterized (no SQL injection)

**TRACE**
- CSS: FN-FE-DISCOVERY-001
- SRS: FR-LIST-001, FR-LIST-002
- SDS: SDS-DES-BE-002

---

#### STS-TC-UNIT-009

**TITLE**
Timestamp Formatting Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that timestamp formatting correctly converts datetime to display format.

**GIVEN / PREREQUISITES**
- Timestamp formatting function is available (CL-FE-COMMENT-001)
- Mock datetime: "2026-05-15T10:30:00Z"

**WHEN / TEST_STEPS**
1. Call formatting function with ISO datetime string
2. Call formatting function with datetime object
3. Call formatting function with null

**THEN / EXPECTED_RESULT**
- Returns formatted string (e.g., "May 15, 2026 10:30 AM")
- Handles both string and object inputs
- Returns empty string or placeholder for null input

**TRACE**
- CSS: CL-FE-COMMENT-001
- SRS: FR-COMMENT-002
- SDS: SDS-DES-BE-003

---

#### STS-TC-UNIT-010

**TITLE**
Session Expiration Check Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that session expiration check correctly identifies expired and valid sessions.

**GIVEN / PREREQUISITES**
- Session expiration check function is available (FN-BE-AUTH-002)
- Mock current time: "2026-05-15T10:00:00Z"
- Mock sessions: expired (expires at "2026-05-15T09:00:00Z"), valid (expires at "2026-05-15T11:00:00Z")

**WHEN / TEST_STEPS**
1. Call check function with expired session
2. Call check function with valid session
3. Call check function with null session

**THEN / EXPECTED_RESULT**
- Returns true (is expired) for expired session
- Returns false (not expired) for valid session
- Returns true for null session (treat as expired)

**TRACE**
- CSS: FN-BE-AUTH-002
- SRS: FR-AUTH-003, NFR-SEC-002
- SDS: SDS-DES-BE-004

---

#### STS-TC-UNIT-011

**TITLE**
Frontend Form Validation Hook

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that frontend form validation hook correctly validates form fields and displays errors.

**GIVEN / PREREQUISITES**
- Form validation hook is available (CL-FE-ISSUE-003)
- Mock form state
- Mock validation rules

**WHEN / TEST_STEPS**
1. Call validation hook with valid form data
2. Call validation hook with invalid form data (empty title)
3. Call validation hook with partial form data
4. Verify error messages are returned

**THEN / EXPECTED_RESULT**
- Validation passes for valid form data
- Validation fails for invalid form data
- Appropriate error messages are returned for each field
- Error state is updated correctly

**TRACE**
- CSS: CL-FE-ISSUE-003
- SRS: FR-ISSUE-001, FR-AUTH-001
- SDS: SDS-DES-FE-001, SDS-DES-FE-002

---

#### STS-TC-UNIT-012

**TITLE**
Frontend Authentication State Management

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that authentication state management correctly tracks login state and session token.

**GIVEN / PREREQUISITES**
- Auth state management is available (CL-FE-AUTH-001)
- Mock session token

**WHEN / TEST_STEPS**
1. Call login action with credentials
2. Verify auth state is updated
3. Call logout action
4. Verify auth state is cleared
5. Call session check action

**THEN / EXPECTED_RESULT**
- Auth state updates to authenticated on login
- Session token is stored
- Auth state updates to unauthenticated on logout
- Session token is cleared
- Session check returns correct auth status

**TRACE**
- CSS: CL-FE-AUTH-001
- SRS: FR-AUTH-002, FR-AUTH-003, FR-AUTH-004
- SDS: SDS-DES-FE-001

---

#### STS-TC-UNIT-013

**TITLE**
Frontend Token Storage Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that token storage function correctly stores, retrieves, and clears session tokens.

**GIVEN / PREREQUISITES**
- Token storage function is available (FN-FE-AUTH-001)
- Mock browser localStorage

**WHEN / TEST_STEPS**
1. Call token storage with valid session token
2. Call token retrieval to verify storage
3. Call token clear function
4. Verify token is removed
5. Call token retrieval after clear

**THEN / EXPECTED_RESULT**
- Token is stored correctly in localStorage
- Token retrieval returns stored token
- Token clear removes token from storage
- Token retrieval returns null after clear
- Token availability is correctly validated

**TRACE**
- CSS: FN-FE-AUTH-001
- SRS: FR-AUTH-003, NFR-SEC-002
- SDS: SDS-DES-FE-001

---

#### STS-TC-UNIT-014

**TITLE**
Frontend Authentication Validation Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that authentication validation function correctly validates authentication status.

**GIVEN / PREREQUISITES**
- Authentication validation function is available (FN-FE-AUTH-002)
- Mock authentication states

**WHEN / TEST_STEPS**
1. Call validation with authenticated state
2. Call validation with unauthenticated state
3. Call validation with expired token
4. Call validation with invalid token format

**THEN / EXPECTED_RESULT**
- Validation returns true for authenticated state
- Validation returns false for unauthenticated state
- Validation returns false for expired token
- Validation returns false for invalid token format
- Validation redirects unauthenticated users

**TRACE**
- CSS: FN-FE-AUTH-002
- SRS: FR-AUTH-004, NFR-SEC-002
- SDS: SDS-DES-FE-001

---

#### STS-TC-UNIT-015

**TITLE**
Frontend Issue Fetch Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that issue fetch function correctly retrieves issue data from API.

**GIVEN / PREREQUISITES**
- Issue fetch function is available (FN-FE-ISSUE-001)
- Mock API response with issue data
- Mock authentication token

**WHEN / TEST_STEPS**
1. Call issue fetch function without filters
2. Call issue fetch function with status filter
3. Call issue fetch function with search term
4. Call issue fetch function with both filters
5. Simulate API error response

**THEN / EXPECTED_RESULT**
- Function returns issue list for no filters
- Function returns filtered issues for status filter
- Function returns searched issues for search term
- Function returns combined results for multiple filters
- Function handles API errors gracefully
- Function includes authentication token in requests

**TRACE**
- CSS: FN-FE-ISSUE-001
- SRS: FR-ISSUE-001, FR-ISSUE-002, FR-LIST-001
- SDS: SDS-DES-FE-002, SDS-INT-001

---

#### STS-TC-UNIT-016

**TITLE**
Frontend Issue Mutation Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that issue mutation function correctly creates, updates, and deletes issues.

**GIVEN / PREREQUISITES**
- Issue mutation function is available (FN-FE-ISSUE-002)
- Mock API responses
- Mock authentication token

**WHEN / TEST_STEPS**
1. Call mutation function with CREATE operation
2. Call mutation function with UPDATE operation
3. Call mutation function with DELETE operation
4. Simulate API validation error
5. Simulate API authentication error

**THEN / EXPECTED_RESULT**
- CREATE operation sends POST request with issue data
- UPDATE operation sends PUT request with issue ID
- DELETE operation sends DELETE request with issue ID
- Function handles validation errors correctly
- Function handles authentication errors correctly
- Function includes authentication token in requests

**TRACE**
- CSS: FN-FE-ISSUE-002
- SRS: FR-ISSUE-003, FR-ISSUE-004, FR-ISSUE-005
- SDS: SDS-DES-FE-002, SDS-INT-001

---

#### STS-TC-UNIT-017

**TITLE**
Frontend Comment Fetch Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that comment fetch function correctly retrieves comments for specific issue.

**GIVEN / PREREQUISITES**
- Comment fetch function is available (FN-FE-COMMENT-001)
- Mock API response with comment data
- Mock issue ID

**WHEN / TEST_STEPS**
1. Call comment fetch function with issue ID
2. Call comment fetch function with non-existent issue ID
3. Simulate API error response
4. Verify comment data processing

**THEN / EXPECTED_RESULT**
- Function returns comment list for valid issue ID
- Function handles non-existent issue ID gracefully
- Function handles API errors correctly
- Function processes comment data (author, timestamp, text)
- Function includes authentication token in requests

**TRACE**
- CSS: FN-FE-COMMENT-001
- SRS: FR-COMMENT-001
- SDS: SDS-DES-FE-003, SDS-INT-001

---

#### STS-TC-UNIT-018

**TITLE**
Frontend Comment Submission Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that comment submission function correctly submits new comments.

**GIVEN / PREREQUISITES**
- Comment submission function is available (FN-FE-COMMENT-002)
- Mock API response
- Mock issue ID and comment text

**WHEN / TEST_STEPS**
1. Call submission function with valid comment data
2. Call submission function with empty comment text
3. Call submission function with non-existent issue ID
4. Simulate API error response

**THEN / EXPECTED_RESULT**
- Function submits comment with valid data
- Function validates comment text before submission
- Function handles validation errors correctly
- Function handles API errors gracefully
- Function includes authentication token in requests

**TRACE**
- CSS: FN-FE-COMMENT-002
- SRS: FR-COMMENT-002
- SDS: SDS-DES-FE-003, SDS-INT-001

---

#### STS-TC-UNIT-019

**TITLE**
Frontend Filter State Management Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that filter state management function correctly manages filter parameters.

**GIVEN / PREREQUISITES**
- Filter state management function is available (FN-FE-DISCOVERY-001)
- Mock filter state

**WHEN / TEST_STEPS**
1. Call function with status filter
2. Call function with search filter
3. Call function with both filters
4. Call function to reset filters
5. Verify filter parameter generation

**THEN / EXPECTED_RESULT**
- Function maintains filter state correctly
- Function generates correct API parameters for status filter
- Function generates correct API parameters for search filter
- Function combines multiple filters correctly
- Function resets to default state when requested

**TRACE**
- CSS: FN-FE-DISCOVERY-001
- SRS: FR-LIST-001, FR-LIST-002
- SDS: SDS-DES-FE-004

---

#### STS-TC-UNIT-020

**TITLE**
Frontend Search Debounce Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that search debounce function correctly prevents excessive API calls.

**GIVEN / PREREQUISITES**
- Search debounce function is available (FN-FE-DISCOVERY-002)
- Mock search callback function
- Mock timer

**WHEN / TEST_STEPS**
1. Call debounce function with search term
2. Call debounce function again within debounce period
3. Call debounce function after debounce period
4. Verify callback execution timing
5. Cancel pending debounce operation

**THEN / EXPECTED_RESULT**
- Function delays callback execution by specified delay
- Function cancels previous pending callback when called again
- Function executes callback after delay period expires
- Function cancels pending callback when explicitly cancelled
- Function prevents excessive API calls

**TRACE**
- CSS: FN-FE-DISCOVERY-002
- SRS: FR-LIST-002, NFR-PERF-001
- SDS: SDS-DES-FE-004

---

#### STS-TC-UNIT-021

**TITLE**
API Request Validation Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that request validation function correctly validates incoming API requests.

**GIVEN / PREREQUISITES**
- Request validation function is available (FN-API-ENDPOINT-001)
- Mock request objects

**WHEN / TEST_STEPS**
1. Call validation with valid request data
2. Call validation with missing required fields
3. Call validation with invalid data types
4. Call validation with malformed JSON

**THEN / EXPECTED_RESULT**
- Validation passes for valid request data
- Validation fails for missing required fields
- Validation fails for invalid data types
- Validation fails for malformed JSON
- Appropriate error messages are returned for each validation failure

**TRACE**
- CSS: FN-API-ENDPOINT-001
- SRS: NFR-SEC-002
- SDS: SDS-INT-001, SDS-XCUT-001

---

#### STS-TC-UNIT-022

**TITLE**
API Response Formatting Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that response formatting function correctly formats API responses.

**GIVEN / PREREQUISITES**
- Response formatting function is available (FN-API-ENDPOINT-002)
- Mock success and error scenarios

**WHEN / TEST_STEPS**
1. Call formatting function with success response
2. Call formatting function with error response
3. Call formatting function with validation error
4. Call formatting function with server error

**THEN / EXPECTED_RESULT**
- Success response includes correct status code and data
- Error response includes correct status code and error message
- Validation error includes field-specific error details
- Server error includes generic error message
- All responses follow consistent JSON structure

**TRACE**
- CSS: FN-API-ENDPOINT-002
- SRS: API-001, API-002
- SDS: SDS-INT-001

---

#### STS-TC-UNIT-023

**TITLE**
CORS Configuration Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that CORS configuration function correctly configures cross-origin policies.

**GIVEN / PREREQUISITES**
- CORS configuration function is available (FN-XSEC-001)
- Mock request origins

**WHEN / TEST_STEPS**
1. Call configuration with allowed origin
2. Call configuration with disallowed origin
3. Call configuration with preflight request
4. Verify CORS headers are set correctly

**THEN / EXPECTED_RESULT**
- Allowed origins are accepted with correct headers
- Disallowed origins are rejected
- Preflight requests return correct CORS headers
- Appropriate methods and headers are configured
- Credentials configuration is correct

**TRACE**
- CSS: FN-XSEC-001
- SRS: NFR-SEC-002, NFR-POR-002
- SDS: SDS-XCUT-002

---

#### STS-TC-UNIT-024

**TITLE**
Security Headers Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that security headers function correctly adds security headers to responses.

**GIVEN / PREREQUISITES**
- Security headers function is available (FN-XSEC-002)
- Mock HTTP response

**WHEN / TEST_STEPS**
1. Call function to add security headers
2. Verify Content-Security-Policy header
3. Verify X-Frame-Options header
4. Verify other security headers

**THEN / EXPECTED_RESULT**
- Content-Security-Policy header is set correctly
- X-Frame-Options header is set to DENY or SAMEORIGIN
- X-Content-Type-Options header is set to nosniff
- Other security headers are configured correctly
- Headers are applied to all responses

**TRACE**
- CSS: FN-XSEC-002
- SRS: NFR-SEC-002
- SDS: SDS-XCUT-001

---

#### STS-TC-UNIT-025

**TITLE**
Error Logging Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that error logging function correctly logs error details.

**GIVEN / PREREQUISITES**
- Error logging function is available (FN-XERR-001)
- Mock error objects
- Mock logging system

**WHEN / TEST_STEPS**
1. Call logging function with validation error
2. Call logging function with authentication error
3. Call logging function with server error
4. Verify error context is captured

**THEN / EXPECTED_RESULT**
- Error details are logged correctly
- Error severity is assigned correctly
- Error context is captured (timestamp, user, request)
- Sensitive information is not logged
- Logs are persisted correctly

**TRACE**
- CSS: FN-XERR-001
- SRS: NFR-MAI-001, NFR-MAI-002
- SDS: SDS-XCUT-002

---

#### STS-TC-UNIT-026

**TITLE**
Error Formatting Function

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
Verify that error formatting function correctly formats errors for presentation.

**GIVEN / PREREQUISITES**
- Error formatting function is available (FN-XERR-002)
- Mock error objects

**WHEN / TEST_STEPS**
1. Call formatting function with validation error
2. Call formatting function with authentication error
3. Call formatting function with server error
4. Verify localized error messages

**THEN / EXPECTED_RESULT**
- Error messages are formatted consistently
- Error codes are extracted correctly
- Error context is added appropriately
- Error messages are localized correctly
- Formatted errors are user-friendly

**TRACE**
- CSS: FN-XERR-002
- SRS: NFR-USA-002
- SDS: SDS-XCUT-002

---

### 3.2 Integration Test Suite

> Integration tests verify component interactions and data flow.
> Real dependencies are used within application boundary.
> Tests execute at medium speed (seconds).

#### STS-TC-INT-001

**TITLE**
User Registration Flow Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify complete user registration flow from API request to database persistence.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database is available and empty
- POST /api/auth/register endpoint is available

**WHEN / TEST_STEPS**
1. Send POST request to /api/auth/register with username and password
2. Verify API receives request and validates data
3. Verify password is hashed before storage
4. Verify user record is created in database
5. Verify response returns 201 status with user data
6. Attempt to register same username again
7. Verify duplicate registration fails with 400 status

**THEN / EXPECTED_RESULT**
- API accepts valid registration data
- Password is hashed (not stored as plain text)
- User record exists in database with correct username
- Response includes user ID and username
- Response does not include password
- Duplicate username registration is rejected
- Appropriate error message is returned

**TRACE**
- SRS: FR-AUTH-001, NFR-SEC-001
- SDS: SDS-DES-BE-001, SDS-DES-DB-001, SDS-DES-DB-002

---

#### STS-TC-INT-002

**TITLE**
User Login Flow Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify complete user login flow from API request to session creation.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database contains registered user with known credentials
- POST /api/auth/login endpoint is available

**WHEN / TEST_STEPS**
1. Send POST request to /api/auth/login with correct credentials
2. Verify API validates credentials
3. Verify session is created in database
4. Verify response returns 200 status with session token
5. Send POST request with incorrect password
6. Verify login fails with 401 status
7. Send POST request with non-existent username
8. Verify login fails with 401 status

**THEN / EXPECTED_RESULT**
- API accepts correct credentials
- Session record is created in database
- Session token is returned in response
- Session token is cryptographically secure
- Incorrect password is rejected with appropriate error
- Non-existent user is rejected with appropriate error
- Error messages do not reveal sensitive information

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, NFR-SEC-002
- SDS: SDS-DES-BE-001, SDS-DES-BE-004, SDS-FLW-001

---

#### STS-TC-INT-003

**TITLE**
Session Validation Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify session validation on protected API endpoints.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database contains valid session
- Protected endpoint GET /api/issues is available

**WHEN / TEST_STEPS**
1. Send GET request to /api/issues with valid session token
2. Verify session middleware validates token
3. Verify request proceeds to controller
4. Send GET request without session token
5. Verify request is rejected with 401 status
6. Send GET request with expired session token
7. Verify request is rejected with 401 status
8. Send GET request with invalid session token
9. Verify request is rejected with 401 status

**THEN / EXPECTED_RESULT**
- Valid session token allows access to protected endpoint
- Session middleware extracts and validates token
- User information is attached to request context
- Missing token is rejected
- Expired token is rejected
- Invalid token is rejected
- All rejections return 401 status with clear error message

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002
- SDS: SDS-DES-BE-004, SDS-FLW-001

---

#### STS-TC-INT-004

**TITLE**
Issue Creation Flow Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify complete issue creation flow from API request to database persistence.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database contains registered user
- Valid session token for user
- POST /api/issues endpoint is available

**WHEN / TEST_STEPS**
1. Send POST request to /api/issues with valid issue data and session token
2. Verify API validates request data
3. Verify business rules are enforced (title required, status/priority valid)
4. Verify issue record is created in database
5. Verify reporter is set to authenticated user
6. Verify response returns 201 status with issue data including ID
7. Attempt to create issue without title
8. Verify creation fails with 400 status
9. Attempt to create issue without session token
10. Verify request is rejected with 401 status

**THEN / EXPECTED_RESULT**
- API accepts valid issue data
- Issue record is created in database
- Issue fields match request data
- Reporter is automatically set to authenticated user
- Status defaults to "Open" if not specified
- Response includes generated issue ID
- Missing title is rejected with appropriate error
- Unauthenticated request is rejected
- Error messages are clear and actionable

**TRACE**
- SRS: FR-ISSUE-001, FR-ISSUE-002, BR-003, BR-004
- SDS: SDS-DES-BE-002, SDS-FLW-002

---

#### STS-TC-INT-005

**TITLE**
Issue Update Flow Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify complete issue update flow from API request to database update.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database contains existing issue
- Valid session token for user
- PUT /api/issues/{id} endpoint is available

**WHEN / TEST_STEPS**
1. Send PUT request to /api/issues/{id} with updated data and session token
2. Verify API validates request data
3. Verify issue is updated in database
4. Verify updated_at timestamp is updated
5. Verify response returns 200 status with updated issue data
6. Attempt to update non-existent issue
7. Verify update fails with 404 status
8. Attempt to update issue without session token
9. Verify request is rejected with 401 status

**THEN / EXPECTED_RESULT**
- API accepts valid update data
- Issue fields are updated in database
- updated_at timestamp is automatically updated
- Reporter field cannot be modified
- Response includes all issue fields with new values
- Non-existent issue returns 404
- Unauthenticated request is rejected
- Error messages are clear

**TRACE**
- SRS: FR-ISSUE-003, BR-004
- SDS: SDS-DES-BE-002

---

#### STS-TC-INT-006

**TITLE**
Issue Deletion Flow Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify complete issue deletion flow including cascade deletion of comments.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database contains existing issue with multiple comments
- Valid session token for user
- DELETE /api/issues/{id} endpoint is available

**WHEN / TEST_STEPS**
1. Send DELETE request to /api/issues/{id} with session token
2. Verify issue is deleted from database
3. Verify all associated comments are cascade deleted
4. Verify response returns 200 status
5. Attempt to delete same issue again
6. Verify deletion fails with 404 status
7. Attempt to delete issue without session token
8. Verify request is rejected with 401 status

**THEN / EXPECTED_RESULT**
- Issue is deleted from database
- All comments associated with issue are deleted
- No orphaned comments remain in database
- Response confirms successful deletion
- Attempting to delete again returns 404
- Unauthenticated request is rejected
- Cascade deletion is atomic (all or nothing)

**TRACE**
- SRS: FR-ISSUE-004, BR-004
- SDS: SDS-DES-BE-002, SDS-DES-BE-003

---

#### STS-TC-INT-007

**TITLE**
Issue List Retrieval Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify issue list retrieval with filtering and search functionality.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database contains multiple issues with various statuses and titles
- Valid session token for user
- GET /api/issues endpoint is available

**WHEN / TEST_STEPS**
1. Send GET request to /api/issues with session token
2. Verify response returns 200 status with all issues
3. Send GET request with status parameter "Open"
4. Verify response includes only issues with "Open" status
5. Send GET request with search parameter "bug"
6. Verify response includes only issues with "bug" in title
7. Send GET request with both status and search parameters
8. Verify response includes issues matching both criteria
9. Send GET request without session token
10. Verify request is rejected with 401 status

**THEN / EXPECTED_RESULT**
- Response includes all issues in database
- Issues include summary information (title, status, priority, assignee)
- Status filter returns only matching issues
- Search filter returns only matching issues (case-insensitive)
- Combined filters use AND logic
- Filter results are accurate
- Unauthenticated request is rejected
- Response time is within 500ms

**TRACE**
- SRS: FR-ISSUE-005, FR-LIST-001, FR-LIST-002, NFR-PERF-001
- SDS: SDS-DES-BE-002, SDS-FLW-003

---

#### STS-TC-INT-008

**TITLE**
Comment Creation Flow Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify complete comment creation flow from API request to database persistence.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database contains existing issue
- Valid session token for user
- POST /api/issues/{id}/comments endpoint is available

**WHEN / TEST_STEPS**
1. Send POST request to /api/issues/{id}/comments with comment text and session token
2. Verify API validates comment text (required, not empty)
3. Verify comment record is created in database
4. Verify comment is associated with correct issue and user
5. Verify timestamp is automatically set
6. Verify response returns 201 status with comment data
7. Attempt to create comment with empty text
8. Verify creation fails with 400 status
9. Attempt to create comment on non-existent issue
10. Verify creation fails with 404 status
11. Attempt to create comment without session token
12. Verify request is rejected with 401 status

**THEN / EXPECTED_RESULT**
- API accepts valid comment data
- Comment record is created in database
- Comment is associated with correct issue (issue_id)
- Comment is associated with authenticated user (user_id)
- Timestamp is set to current time
- Response includes generated comment ID
- Empty comment text is rejected with appropriate error
- Non-existent issue returns 404
- Unauthenticated request is rejected
- Error messages are clear

**TRACE**
- SRS: FR-COMMENT-001, BR-004
- SDS: SDS-DES-BE-003

---

#### STS-TC-INT-009

**TITLE**
Comment Retrieval Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify comment retrieval for specific issue.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database contains issue with multiple comments
- Valid session token for user
- GET /api/issues/{id}/comments endpoint is available

**WHEN / TEST_STEPS**
1. Send GET request to /api/issues/{id}/comments with session token
2. Verify response returns 200 status with all comments for issue
3. Verify comments are sorted chronologically (oldest first)
4. Verify each comment includes text, author, timestamp
5. Send GET request for issue with no comments
6. Verify response returns 200 status with empty array
7. Send GET request for non-existent issue
8. Verify request fails with 404 status
9. Send GET request without session token
10. Verify request is rejected with 401 status

**THEN / EXPECTED_RESULT**
- Response includes all comments for specified issue
- Comments are sorted from oldest to newest
- Each comment includes all required fields
- Author field includes username (not password)
- Empty comments array is returned for issue with no comments
- Non-existent issue returns 404
- Unauthenticated request is rejected
- Response time is within 500ms

**TRACE**
- SRS: FR-COMMENT-002, BR-004, NFR-PERF-001
- SDS: SDS-DES-BE-003

---

#### STS-TC-INT-010

**TITLE**
API Error Handling Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify API error handling returns appropriate status codes and error messages.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database is available
- Various API endpoints are available

**WHEN / TEST_STEPS**
1. Send POST request to /api/auth/register with missing username
2. Verify response returns 400 with validation error
3. Send POST request to /api/auth/login with invalid credentials
4. Verify response returns 401 with clear error message
5. Send GET request to /api/issues/99999 (non-existent)
6. Verify response returns 404 with clear error message
7. Send POST request to /api/issues with invalid JSON
8. Verify response returns 400 with parsing error
9. Intentionally trigger server error (e.g., database connection failure)
10. Verify response returns 500 with generic error message

**THEN / EXPECTED_RESULT**
- Validation errors return 400 with field-specific messages
- Authentication errors return 401 with clear login prompt
- Not found errors return 404 with resource information
- Invalid JSON returns 400 with parsing error details
- Server errors return 500 with generic message
- Error responses follow consistent JSON format
- Error messages do not expose sensitive information (passwords, stack traces)
- All errors include appropriate HTTP status codes

**TRACE**
- SRS: NFR-REL-002, NFR-SEC-003
- SDS: SDS-ERR-001

---

#### STS-TC-INT-011

**TITLE**
Database Transaction Management Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify database transactions are properly managed for data consistency.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database is available
- Valid session token for user

**WHEN / TEST_STEPS**
1. Send POST request to create issue with valid data
2. Simulate database error during issue creation (e.g., constraint violation)
3. Verify no partial data is committed to database
4. Send POST request to create comment on non-existent issue
5. Verify comment is not created (referential integrity)
6. Send DELETE request to delete issue with comments
7. Verify both issue and comments are deleted (cascade)
8. Verify database is in consistent state after each operation

**THEN / EXPECTED_RESULT**
- Failed operations do not leave partial data
- Transactions are rolled back on error
- Referential integrity is maintained
- Cascade operations are atomic
- Database is always in consistent state
- No orphaned records exist

**TRACE**
- SRS: NFR-REL-001, DB-001, DB-002, DB-003, DB-004
- SDS: SDS-DES-DB-002

---

#### STS-TC-INT-012

**TITLE**
Frontend-Backend API Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify frontend correctly communicates with backend API including authentication and error handling.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend development server is running
- Test database is available
- Browser environment or API client

**WHEN / TEST_STEPS**
1. Load frontend application
2. Attempt to access protected route without authentication
3. Verify redirect to login page
4. Login with valid credentials
5. Verify session token is stored
6. Verify protected route is accessible
7. Navigate to issue list
8. Verify API call includes session token
9. Verify issue list is displayed
10. Logout
11. Verify session token is cleared
12. Verify redirect to login page

**THEN / EXPECTED_RESULT**
- Unauthenticated access redirects to login
- Login creates session and stores token
- Session token is sent with subsequent API requests
- Protected routes are accessible with valid session
- API responses are correctly parsed and displayed
- Logout clears session and redirects
- Frontend handles API errors gracefully
- Loading states are displayed during API calls
- User is informed of errors with clear messages

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, FR-AUTH-004, FR-ISSUE-005
- SDS: SDS-DES-FE-001, SDS-DES-FE-002, SDS-INT-002

---

#### STS-TC-INT-013

**TITLE**
API Versioning Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify API versioning strategy and backward compatibility.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- API endpoints are available with /api/v1/ prefix
- Test database is available
- Valid session token for user

**WHEN / TEST_STEPS**
1. Send GET request to /api/v1/issues with session token
2. Verify response returns 200 status
3. Send GET request to /api/issues (without version)
4. Verify response returns 404 or appropriate version error
5. Send POST request to /api/v1/issues with valid data
6. Verify issue is created successfully
7. Verify response follows v1 API structure
8. Test different API endpoints with version prefix

**THEN / EXPECTED_RESULT**
- API endpoints are accessible with /api/v1/ prefix
- Endpoints without version prefix return appropriate error
- All v1 endpoints follow consistent structure
- API version is clearly indicated in response
- Breaking changes would increment version number
- Version compatibility is maintained
- API documentation clearly indicates version
- Version-specific changes are properly isolated

**TRACE**
- CAS: CAS-IC-002
- SRS: API-004, NFR-MAI-001
- SDS: SDS-INT-002

---

#### STS-TC-INT-014

**TITLE**
CORS Configuration Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify CORS configuration allows secure cross-origin requests from frontend.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend development server is running on different origin
- Test database is available
- Browser environment or API client

**WHEN / TEST_STEPS**
1. Send OPTIONS preflight request from frontend origin
2. Verify CORS headers are returned correctly
3. Send GET request with Origin header from allowed frontend
4. Verify request succeeds with appropriate CORS headers
5. Send GET request with Origin header from disallowed origin
6. Verify request is rejected or CORS headers are not set
7. Verify Access-Control-Allow-Methods header includes allowed methods
8. Verify Access-Control-Allow-Headers header includes required headers
9. Test credentials configuration for authenticated requests

**THEN / EXPECTED_RESULT**
- Preflight requests return correct CORS headers
- Allowed origins are accepted with proper headers
- Disallowed origins are rejected
- Appropriate HTTP methods are configured (GET, POST, PUT, DELETE)
- Required headers are allowed (Authorization, Content-Type)
- Credentials are configured correctly for authenticated requests
- CORS configuration follows security best practices
- Frontend can successfully make cross-origin requests

**TRACE**
- CAS: CAS-IC-001, CAS-AC-003
- SRS: NFR-SEC-002, NFR-POR-002
- SDS: SDS-INT-001, SDS-INT-002, SDS-XCUT-001

---

#### STS-TC-INT-015

**TITLE**
Database Connection Pool Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify database connection pool management and resource cleanup.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- SQLAlchemy is configured with connection pooling
- Test database is available
- Valid session tokens for multiple users

**WHEN / TEST_STEPS**
1. Send 50 concurrent API requests to create issues
2. Monitor database connection pool usage
3. Verify all requests complete successfully
4. Verify connections are returned to pool after requests
5. Send requests in rapid succession
6. Verify connection pool does not exceed maximum size
7. Simulate long-running query
8. Verify connection is not prematurely released
9. Verify database sessions are properly scoped to requests
10. Check for connection leaks after multiple requests

**THEN / EXPECTED_RESULT**
- Connection pool handles concurrent requests efficiently
- Connections are properly reused from pool
- Pool size does not exceed configured maximum
- Connections are released back to pool after request completion
- No connection leaks occur
- Database sessions are scoped to individual requests
- Long-running queries maintain connection until completion
- Connection pool configuration supports expected load
- Resource utilization remains stable

**TRACE**
- CAS: CAS-IC-004
- SRS: NFR-PERF-001, NFR-PERF-002, NFR-REL-001
- SDS: SDS-INT-003, SDS-DES-DB-002

---

#### STS-TC-INT-016

**TITLE**
Session Lifecycle Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify complete session lifecycle from creation to expiration and cleanup.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database is available
- Registered user with known credentials
- Current time is tracked

**WHEN / TEST_STEPS**
1. Send POST request to /api/auth/login with valid credentials
2. Verify session is created in database with expiration time
3. Verify session token is returned in response
4. Send authenticated request using session token
5. Verify session is validated and user is authenticated
6. Send POST request to /api/auth/logout
7. Verify session is invalidated in database
8. Attempt to use invalidated session token
9. Verify request is rejected with 401 status
10. Wait for session to expire (or simulate expired session)
11. Attempt to use expired session token
12. Verify request is rejected with 401 status
13. Verify expired sessions are cleaned up from database

**THEN / EXPECTED_RESULT**
- Session creation stores session in database
- Session token is cryptographically secure
- Session expiration time is set correctly
- Valid session allows access to protected endpoints
- Logout immediately invalidates session
- Invalidated sessions cannot be used
- Expired sessions are rejected
- Session expiration is checked on each authenticated request
- Expired sessions are cleaned up from database
- Session lifecycle management is secure and reliable

**TRACE**
- CAS: CAS-IC-003, CAS-DC-006
- SRS: FR-AUTH-002, FR-AUTH-003, FR-AUTH-004, NFR-SEC-002
- SDS: SDS-DES-BE-001, SDS-DES-BE-004, SDS-FLW-001

---

#### STS-TC-INT-017

**TITLE**
Error Propagation Across Layers Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify error propagation and transformation across architectural layers.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database is available
- Valid session token for user
- Various error scenarios can be triggered

**WHEN / TEST_STEPS**
1. Attempt to create issue with invalid data (triggers validation error)
2. Verify API layer catches validation error
3. Verify appropriate HTTP status code (400) is returned
4. Verify error message is clear and actionable
5. Attempt to access non-existent issue (triggers not found error)
6. Verify Service layer throws business exception
7. Verify API layer converts to HTTP 404 response
8. Simulate database connection failure (triggers repository error)
9. Verify Repository layer catches database error
10. Verify Service layer catches repository exception
11. Verify API layer converts to HTTP 500 response
12. Verify generic error message is returned (no sensitive data)
13. Verify error details are logged server-side

**THEN / EXPECTED_RESULT**
- Repository layer catches database errors and wraps in domain exceptions
- Service layer catches repository exceptions and wraps in business exceptions
- API layer catches service exceptions and converts to HTTP error responses
- Each layer preserves error context for debugging
- Error messages are appropriate for each layer
- Frontend receives HTTP status codes and user-friendly messages
- Sensitive information is not exposed in error responses
- Error details are logged server-side for debugging
- Error propagation follows layered architecture constraints

**TRACE**
- CAS: CAS-IC-005, CAS-AC-004
- SRS: NFR-REL-002, NFR-USA-002, NFR-SEC-003
- SDS: SDS-ERR-001, SDS-ERR-002, SDS-DES-BE-001, SDS-DES-BE-002, SDS-DES-DB-002

---

#### STS-TC-INT-018

**TITLE**
Session Token Transmission Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify session token transmission via multiple mechanisms (cookie and header).

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Test database contains valid session
- Browser environment or API client

**WHEN / TEST_STEPS**
1. Send POST request to /api/auth/login with credentials
2. Verify session token is returned in response
3. Verify session token is set in httpOnly cookie
4. Send GET request to /api/issues with session cookie
5. Verify request is authenticated successfully
6. Send GET request to /api/issues with Authorization header (Bearer token)
7. Verify request is authenticated successfully
8. Send GET request without session token (no cookie or header)
9. Verify request is rejected with 401 status
10. Send GET request with invalid session cookie
11. Verify request is rejected with 401 status
12. Send GET request with invalid Authorization header
13. Verify request is rejected with 401 status

**THEN / EXPECTED_RESULT**
- Session token is set in httpOnly cookie on login
- Session token can be transmitted via cookie
- Session token can be transmitted via Authorization header
- Both transmission mechanisms are supported
- Missing token is rejected with 401 status
- Invalid token in cookie is rejected with 401 status
- Invalid token in header is rejected with 401 status
- Cookie security settings are configured (httpOnly, Secure, SameSite)
- Token transmission follows security best practices
- Session validation works consistently for both mechanisms

**TRACE**
- CAS: CAS-IC-001, CAS-IC-003, CAS-TC-004
- SRS: FR-AUTH-003, NFR-SEC-002
- SDS: SDS-DES-BE-001, SDS-DES-BE-004, SDS-XCUT-001

---

#### STS-TC-INT-019

**TITLE**
Layered Architecture Integration

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
Verify strict layered architecture with correct dependency direction (API → Service → Repository).

**GIVEN / PREREQUISITES**
- FastAPI server is running with layered architecture
- Test database is available
- Valid session token for user
- All layers are implemented correctly

**WHEN / TEST_STEPS**
1. Send POST request to /api/issues (API Layer)
2. Verify API endpoint receives request
3. Verify API endpoint calls Service layer (not Repository directly)
4. Verify Service layer contains business logic and validation
5. Verify Service layer calls Repository layer
6. Verify Repository layer performs database operations
7. Verify Repository returns ORM model to Service
8. Verify Service transforms to domain object and returns to API
9. Verify API transforms to JSON response
10. Verify no layer skips another layer
11. Verify no circular dependencies between layers
12. Test all CRUD operations follow same layer pattern

**THEN / EXPECTED_RESULT**
- API Layer handles HTTP concerns only (request/response)
- API Layer delegates to Service layer for business logic
- Service Layer contains validation and business rules
- Service Layer delegates to Repository layer for data access
- Repository Layer handles database operations only
- No layer accesses database except Repository layer
- No layer has HTTP concerns except API layer
- Data flows downward: API → Service → Repository → Database
- Results flow upward: Database → Repository → Service → API
- Each layer has single, well-defined responsibility
- Layered architecture constraints are enforced

**TRACE**
- CAS: CAS-AC-004, CAS-AC-005, CAS-DC-003, CAS-DC-004
- SRS: NFR-MAI-001, NFR-MAI-002, DB-001, DB-002
- SDS: SDS-DES-BE-001, SDS-DES-BE-002, SDS-DES-BE-003, SDS-DES-DB-002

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
Verify complete user registration and login workflow through browser UI.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- Test database is available and empty
- Browser automation tool is available (Playwright, Selenium)

**WHEN / TEST_STEPS**
1. Navigate to registration page
2. Fill registration form with username and password
3. Submit registration form
4. Verify user is redirected to main application
5. Verify user is logged in (session created)
6. Logout
7. Navigate to login page
8. Fill login form with registered credentials
9. Submit login form
10. Verify user is redirected to main application
11. Verify user is logged in

**THEN / EXPECTED_RESULT**
- Registration form is accessible and functional
- Registration creates user account
- User is automatically logged in after registration
- Logout successfully terminates session
- Login form is accessible and functional
- Login with correct credentials succeeds
- Session is maintained across page navigation
- UI reflects authenticated state
- User can access protected features
- Workflow completes without errors

**TRACE**
- SRS: FR-AUTH-001, FR-AUTH-002, FR-AUTH-003, FR-AUTH-004
- SDS: SDS-DES-FE-001, SDS-FLW-001, SDS-INT-001

---

#### STS-TC-E2E-002

**TITLE**
Create Issue Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify complete issue creation workflow from login to issue persistence.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- Test database is available
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Login with valid credentials
2. Navigate to create issue page
3. Fill issue form with title, description, status, priority
4. Select assignee from dropdown
5. Submit issue form
6. Verify redirect to issue detail page
7. Verify issue details are displayed correctly
8. Navigate back to issue list
9. Verify new issue appears in list

**THEN / EXPECTED_RESULT**
- Create issue page is accessible to authenticated users
- Issue form is displayed with all required fields
- Form validation prevents submission without title
- Successful creation redirects to issue detail page
- Issue detail page displays all issue fields correctly
- Issue appears in issue list with correct information
- Reporter field is set to current user
- Status defaults to "Open" if not specified
- Workflow completes without errors
- UI provides clear feedback at each step

**TRACE**
- SRS: FR-ISSUE-001, FR-ISSUE-002, FR-ISSUE-005, BR-003, BR-004
- SDS: SDS-DES-FE-002, SDS-FLW-002

---

#### STS-TC-E2E-003

**TITLE**
Edit Issue Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify complete issue edit workflow from accessing edit form to updating issue.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- Test database contains existing issue
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Navigate to issue detail page for existing issue
2. Click edit button
3. Verify edit form is pre-populated with current issue data
4. Modify issue title and status
5. Submit edit form
6. Verify redirect to issue detail page
7. Verify issue details are updated correctly
8. Verify updated_at timestamp is changed

**THEN / EXPECTED_RESULT**
- Edit button is accessible on issue detail page
- Edit form is pre-populated with current issue data
- Reporter field is disabled or hidden (cannot be modified)
- Form validation prevents submission without title
- Successful update redirects to issue detail page
- Issue detail page displays updated information
- Updated issue appears correctly in issue list
- updated_at timestamp reflects last modification
- Workflow completes without errors

**TRACE**
- SRS: FR-ISSUE-003, BR-004
- SDS: SDS-DES-FE-002, SDS-FLW-002

---

#### STS-TC-E2E-004

**TITLE**
Delete Issue Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify complete issue deletion workflow including confirmation and cascade deletion.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- Test database contains existing issue with comments
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Navigate to issue detail page for existing issue
2. Verify issue displays associated comments
3. Click delete button
4. Verify confirmation dialog is displayed
5. Confirm deletion
6. Verify redirect to issue list page
7. Verify deleted issue no longer appears in list
8. Attempt to navigate to deleted issue URL directly
9. Verify 404 or redirect to issue list

**THEN / EXPECTED_RESULT**
- Delete button is accessible on issue detail page
- Confirmation dialog prevents accidental deletion
- Confirming deletion removes issue immediately
- All associated comments are cascade deleted
- Issue list no longer displays deleted issue
- Direct navigation to deleted issue returns 404 or redirect
- User receives clear feedback about deletion
- Workflow completes without errors
- Database is in consistent state after deletion

**TRACE**
- SRS: FR-ISSUE-004, BR-004
- SDS: SDS-DES-FE-002

---

#### STS-TC-E2E-005

**TITLE**
Filter and Search Issues Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify complete issue filtering and search workflow through browser UI.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- Test database contains multiple issues with various statuses and titles
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Navigate to issue list page
2. Verify all issues are displayed
3. Select status filter "Open"
4. Verify only "Open" issues are displayed
5. Select status filter "In Progress"
6. Verify only "In Progress" issues are displayed
7. Reset status filter to "All"
8. Enter search term in search box
9. Verify only issues matching search term are displayed
10. Clear search term
11. Verify all issues are displayed again
12. Combine status filter with search term
13. Verify issues matching both criteria are displayed

**THEN / EXPECTED_RESULT**
- Issue list page displays all issues by default
- Status filter controls are functional
- Status filter correctly filters displayed issues
- Search input field is functional
- Search correctly filters by title (partial match, case-insensitive)
- Combining filters uses AND logic
- Clearing filters restores full issue list
- Filter state is reflected in UI
- Workflow completes without errors
- Filter results update quickly (within 1 second)

**TRACE**
- SRS: FR-LIST-001, FR-LIST-002, NFR-PERF-001
- SDS: SDS-DES-FE-004, SDS-FLW-003

---

#### STS-TC-E2E-006

**TITLE**
Add Comment Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify complete comment addition workflow from issue detail to comment persistence.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- Test database contains existing issue
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Navigate to issue detail page
2. Scroll to comment section
3. Verify existing comments are displayed (if any)
4. Enter comment text in comment input field
5. Submit comment
6. Verify new comment appears immediately in comment list
7. Verify comment displays correct author (current user)
8. Verify comment displays timestamp
9. Refresh page
10. Verify comment persists

**THEN / EXPECTED_RESULT**
- Comment input field is accessible on issue detail page
- Comment text field supports multi-line input
- Submit button is disabled for empty comments
- Successful submission adds comment to list immediately
- Comment displays correct author username
- Comment displays current timestamp
- Comments are sorted chronologically (oldest first)
- Comments persist across page refresh
- Multiple comments can be added in succession
- Workflow completes without errors

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002, BR-004
- SDS: SDS-DES-FE-003

---

#### STS-TC-E2E-007

**TITLE**
Session Persistence Across Pages

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify user session persists across page navigation and browser refresh.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- Test database is available
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Login with valid credentials
2. Verify user is authenticated (UI shows username)
3. Navigate to issue list page
4. Verify user remains authenticated
5. Navigate to create issue page
6. Verify user remains authenticated
7. Refresh browser page (F5)
8. Verify user remains authenticated after refresh
9. Close and reopen browser
10. Navigate to application
11. Verify user session persists if valid
12. Logout
13. Verify session is terminated
14. Attempt to navigate to protected route
15. Verify redirect to login page

**THEN / EXPECTED_RESULT**
- Session persists across page navigation
- Session persists across browser refresh
- Session token is stored and sent with API requests
- User remains authenticated throughout session
- UI consistently shows authenticated state
- Session expiration redirects to login
- Logout successfully terminates session
- After logout, protected routes redirect to login
- Session management is seamless and transparent to user
- Workflow completes without errors

**TRACE**
- SRS: FR-AUTH-003, FR-AUTH-004, NFR-SEC-002
- SDS: SDS-DES-FE-001, SDS-FLW-001

---

#### STS-TC-E2E-008

**TITLE**
Complete Issue Lifecycle Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify complete issue lifecycle from creation through status updates to completion.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- Test database is available
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Login with valid credentials
2. Create new issue with status "Open"
3. Navigate to issue detail page
4. Edit issue and change status to "In Progress"
5. Add comment: "Started working on this"
6. Navigate to issue list
7. Verify issue shows "In Progress" status
8. Navigate back to issue detail
9. Edit issue and change status to "Done"
10. Add comment: "Issue completed"
11. Navigate to issue list
12. Verify issue shows "Done" status
13. Logout

**THEN / EXPECTED_RESULT**
- Issue is created with initial status "Open"
- Issue status can be updated through edit form
- Status changes are reflected in issue list
- Comments can be added at any stage
- Issue detail page shows current status and all comments
- Status transitions are recorded (if audit trail is implemented)
- Complete workflow (Open → In Progress → Done) is supported
- All changes persist correctly
- User experience is smooth and intuitive
- Workflow completes without errors

**TRACE**
- SRS: FR-ISSUE-001, FR-ISSUE-003, FR-ISSUE-005, FR-COMMENT-001, BR-001
- SDS: SDS-DES-FE-002, SDS-DES-FE-003, SDS-FLW-002

---

#### STS-TC-E2E-009

**TITLE**
Error Handling and Validation Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify UI correctly displays validation errors and handles API errors gracefully.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- Test database is available
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Navigate to create issue page
2. Attempt to submit form without filling title
3. Verify validation error is displayed
4. Fill title and submit form
5. Simulate network error (disconnect network)
6. Attempt to create issue
7. Verify user-friendly error message is displayed
8. Reconnect network
9. Login with invalid credentials
10. Verify authentication error is displayed clearly
11. Navigate to non-existent issue URL
12. Verify 404 error page is displayed

**THEN / EXPECTED_RESULT**
- Form validation errors are displayed inline
- Validation errors prevent invalid form submission
- Network errors are handled gracefully
- Error messages are user-friendly and actionable
- Authentication errors provide clear guidance
- 404 errors display helpful not-found page
- Server errors display generic error message
- No sensitive information is exposed in errors
- UI remains responsive during errors
- Users can recover from errors without page reload

**TRACE**
- SRS: NFR-REL-002, NFR-USA-002, NFR-SEC-003
- SDS: SDS-ERR-001, SDS-ERR-002

---

#### STS-TC-E2E-010

**TITLE**
Responsive UI Across Screen Sizes

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify UI is responsive and functional across different screen sizes.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Login with valid credentials
2. Set browser viewport to desktop size (1280x720)
3. Navigate to issue list page
4. Verify UI displays correctly
5. Test all navigation and features
6. Set browser viewport to tablet size (768x1024)
7. Navigate to issue list and issue detail
8. Verify UI adapts to tablet layout
9. Set browser viewport to mobile size (375x667)
10. Navigate to issue list and issue detail
11. Verify UI adapts to mobile layout
12. Test touch interactions on mobile view
13. Verify all features are accessible on mobile

**THEN / EXPECTED_RESULT**
- Desktop layout displays correctly at 1280px and above
- Tablet layout adapts appropriately at 768px-1279px
- Mobile layout adapts appropriately at 320px-767px
- Navigation is accessible on all screen sizes
- Forms are usable on all screen sizes
- Tables/cards display appropriately on all screen sizes
- Touch interactions work on mobile
- No horizontal scrolling is required
- UI remains functional and usable on all devices
- User experience is consistent across screen sizes

**TRACE**
- SRS: NFR-USA-001, UI-001, UI-002
- SDS: SDS-DES-FE-001, SDS-DES-FE-002, SDS-DES-FE-003, SDS-DES-FE-004, SDS-INT-001

---

#### STS-TC-E2E-011

**TITLE**
Progressive Form Validation Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify progressive form validation provides immediate feedback at field, form, and submission levels.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Navigate to create issue page
2. Verify no validation errors are displayed initially
3. Enter invalid status value in status field
4. Verify immediate field-level validation error appears
5. Correct the status value
6. Verify field-level error disappears immediately
7. Enter title exceeding max length (201 characters)
8. Verify immediate feedback about length constraint
9. Reduce title to within valid length
10. Verify error clears
11. Leave required fields empty
12. Attempt to submit form
13. Verify form-level validation prevents submission
14. Verify all validation errors are displayed simultaneously
15. Fix all validation errors
16. Submit form
17. Verify submission succeeds

**THEN / EXPECTED_RESULT**
- Field-level validation provides immediate feedback on input
- Validation errors appear as user types (real-time feedback)
- Correcting errors immediately clears error messages
- Form-level validation checks cross-field consistency
- Submission validation performs final verification
- All validation errors are displayed simultaneously
- Validation prevents invalid data submission
- User experience is responsive with clear error indicators
- Progressive validation layers work correctly (field → form → submission)
- Visual indicators show error, warning, and success states

**TRACE**
- CIS: DC-UI-002, DC-DATA-004
- SRS: BR-001, BR-002, BR-003, NFR-USA-001
- SDS: SDS-DES-FE-002, SDS-XCUT-002

---

#### STS-TC-E2E-012

**TITLE**
Distributed Authentication State Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify distributed authentication state management between client token storage and server validation.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- Test database is available
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Navigate to application without authentication
2. Verify client-side auth state is unauthenticated
3. Login with valid credentials
4. Verify session token is stored on client (localStorage/cookie)
5. Verify client-side auth state updates to authenticated
6. Navigate to protected route
7. Verify server validates session token on each request
8. Verify user context is resolved from token
9. Open browser developer tools
10. Verify token is stored and sent with API requests
11. Manually delete token from storage
12. Navigate to protected route
13. Verify server redirects to login (no token)
14. Login again and verify token is re-created
15. Logout
16. Verify client-side state is cleared
17. Verify server-side session is invalidated

**THEN / EXPECTED_RESULT**
- Authentication state is distributed across client and server
- Client maintains token storage and transmission
- Server maintains token validation and user context resolution
- State synchronization occurs on each request-response cycle
- No single source of truth exists for complete state
- Client-side state reflects authentication status
- Server-side validation ensures security
- Removing client token breaks authentication
- Logout clears both client and server state
- Distributed state enables scalable architecture
- Request-response validation cycles maintain consistency

**TRACE**
- CIS: DC-AUTH-004, DC-AUTH-001
- SRS: FR-AUTH-003, FR-AUTH-004, NFR-PERF-001
- SDS: SDS-DES-FE-001, SDS-DES-BE-001, SDS-INT-001

---

#### STS-TC-E2E-013

**TITLE**
Client and Server State Management Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify hybrid state management with local component state and shared application state.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Navigate to issue list page
2. Verify shared application state (auth context) is accessible
3. Open create issue form
4. Verify local component state (form fields) is isolated
5. Fill form fields and verify local state updates
6. Navigate away without submitting
7. Return to create issue form
8. Verify local form state was reset (not persisted)
9. Verify shared auth state persists across navigation
10. Create issue and verify shared state updates (issue list)
11. Navigate between multiple pages
12. Verify shared state synchronization via props/context
13. Logout
14. Verify shared auth state is cleared
15. Verify all components reflect unauthenticated state

**THEN / EXPECTED_RESULT**
- Component state is isolated to individual components
- Shared state is accessible across component tree
- Local state is encapsulated within components
- State updates occur through specialized setter functions
- State synchronization happens via prop-driven updates
- Local state does not persist across unmount/remount
- Shared state persists across navigation
- Hybrid approach balances encapsulation and data sharing
- No global state management complexity (Redux not needed)
- State management is simple and maintainable
- All components reflect consistent state

**TRACE**
- CIS: DC-UI-003, DC-AUTH-004
- SRS: FR-AUTH-003, FR-ISSUE-001, FR-ISSUE-002, NFR-USA-001
- SDS: SDS-DES-FE-001, SDS-DES-FE-002

---

#### STS-TC-E2E-014

**TITLE**
Categorized User-Friendly Error Presentation Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify error presentation translates technical failures into categorized, actionable user guidance.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- User is logged in
- Browser automation tool is available
- Network can be throttled/simulated errors

**WHEN / TEST_STEPS**
1. Navigate to create issue page
2. Attempt to submit without required fields
3. Verify validation error is categorized and displayed inline
4. Verify error message explains what field is invalid and why
5. Fix validation error and submit
6. Simulate network error (disconnect network)
7. Attempt to create issue
8. Verify network error is categorized with retry suggestion
9. Reconnect network and attempt login with wrong credentials
10. Verify authentication error is categorized with login guidance
11. Navigate to non-existent issue URL
12. Verify not found error is categorized with search suggestion
13. Simulate server error (500 status)
14. Verify system error is categorized with support contact
15. Verify all error messages are user-friendly (not technical)

**THEN / EXPECTED_RESULT**
- Errors are categorized by type (validation, network, authentication, not found, system)
- Error messages are user-friendly and actionable
- Validation errors show field-specific issues
- Network errors suggest retry actions
- Authentication errors provide login guidance
- Not found errors suggest search alternatives
- System errors provide support contact information
- Error presentation is temporary with auto-dismissal
- Errors do not expose technical stack traces
- Errors include operation-specific context
- Error recovery suggestions are clear and helpful
- User can recover from errors without confusion

**TRACE**
- CIS: DC-UI-004, DC-API-003
- SRS: NFR-USA-001, NFR-USA-002, NFR-REL-002
- SDS: SDS-DES-FE-001, SDS-DES-FE-002, SDS-XCUT-002

---

#### STS-TC-E2E-015

**TITLE**
Session Security and Token Management Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify multi-layer session security with secure token transmission and time-based expiration.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- Test database is available
- Browser automation tool is available
- Session expiration is configured (short duration for testing)

**WHEN / TEST_STEPS**
1. Navigate to login page
2. Login with valid credentials
3. Open browser developer tools
4. Verify session token is stored in httpOnly cookie
5. Verify cookie has Secure, SameSite flags set
6. Verify all API requests use HTTPS (in production)
7. Navigate to protected route
8. Verify token is transmitted in Authorization header or cookie
9. Wait for session to expire (or modify expiration time)
10. Attempt to access protected route
11. Verify expired session is rejected with 401
12. Verify user is redirected to login with expiration message
13. Login again
14. Verify new session token is generated
15. Logout and verify session is terminated immediately
16. Verify token cannot be reused after logout

**THEN / EXPECTED_RESULT**
- Session security uses multi-layer protection (token validity, secure transmission, expiration)
- Token storage uses client-side persistence with secure access controls
- Token transmission uses HTTPS-encrypted communication
- Token is included in requests via header or cookie
- Token expiration is time-limited
- Expired sessions require re-authentication
- Session termination clears token and invalidates server-side session
- Tokens cannot be reused after logout
- Defense-in-depth approach protects against interception and misuse
- Security settings (httpOnly, Secure, SameSite) are configured
- Session management follows security best practices

**TRACE**
- CIS: DC-SEC-001, DC-AUTH-003
- SRS: NFR-SEC-001, NFR-SEC-002, NFR-SEC-003
- SDS: SDS-DES-BE-001, SDS-XCUT-001

---

#### STS-TC-E2E-016

**TITLE**
Defense-in-Depth Input Sanitization Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify multi-layer input sanitization provides defense-in-depth against malicious input.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Navigate to create issue page
2. Enter HTML tags in title field: "<script>alert('xss')</script>"
3. Verify client-side validation accepts input
4. Submit form
5. Verify server-side API schema validation processes input
6. Verify issue is created with sanitized title
7. View issue detail page
8. Verify HTML is escaped (not executed)
9. Enter SQL injection attempt in search: "'; DROP TABLE issues; --"
10. Verify client-side accepts input
11. Submit search
12. Verify backend parameterizes query (ORM protection)
13. Verify search returns no results (not error)
14. Enter special characters in comment: "<img src=x onerror=alert(1)>"
15. Submit comment
16. Verify comment is stored sanitized
17. Verify comment displays escaped HTML

**THEN / EXPECTED_RESULT**
- Client-side validation provides immediate user feedback
- API schema validation provides authoritative data structure verification
- Database parameterization protects against SQL injection (ORM usage)
- Sanitization layers exist as defense-in-depth against malicious input
- HTML tags are escaped and not executed
- SQL injection attempts are neutralized by parameterization
- XSS attempts are prevented by output escaping
- Multi-layer sanitization improves security
- Immediate feedback enhances UX
- No malicious input can compromise system
- All input layers are protected

**TRACE**
- CIS: DC-SEC-002, DC-DATA-004
- SRS: NFR-SEC-001, NFR-SEC-003
- SDS: SDS-DES-BE-002, SDS-XCUT-001

---

#### STS-TC-E2E-017

**TITLE**
API Version Compatibility Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify API versioning enables independent evolution of frontend and backend components.

**GIVEN / PREREQUISITES**
- FastAPI server is running with /api/v1/ endpoints
- Frontend application is running (configured for v1 API)
- Test database is available
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Login with valid credentials
2. Open browser developer tools Network tab
3. Navigate to issue list page
4. Verify API calls use /api/v1/ prefix
5. Verify responses follow v1 API structure
6. Create new issue
7. Verify POST request uses /api/v1/issues
8. Verify response structure matches v1 schema
9. Edit issue
10. Verify PUT request uses /api/v1/issues/{id}
11. Verify response includes all v1 fields
12. Delete issue
13. Verify DELETE request uses /api/v1/issues/{id}
14. Verify operation completes successfully
15. Attempt to access endpoint without version (e.g., /api/issues)
16. Verify appropriate error or redirect to v1

**THEN / EXPECTED_RESULT**
- API versioning uses URL path versioning (/api/v1/...)
- Frontend is configured to use specific API version
- All API calls include version prefix
- API responses follow consistent version-specific structure
- Version compatibility is maintained within major version
- Breaking changes would increment version number
- Frontend and backend can evolve independently
- Version deprecation is communicated in advance
- Version transitions are gradual with overlap support
- Version isolation allows separate endpoint implementations
- Independent deployment strategy is supported

**TRACE**
- CIS: DC-API-004, DC-DEPLOY-001
- SRS: NFR-POR-002, NFR-MAI-001
- SDS: SDS-INT-001, SDS-OPS-001

---

#### STS-TC-E2E-018

**TITLE**
Environment-Specific Configuration Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify runtime configuration injection enables deployment flexibility across environments.

**GIVEN / PREREQUISITES**
- FastAPI server is running with test environment configuration
- Frontend application is running with test environment configuration
- Test database is available
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Open browser developer tools
2. Navigate to application
3. Verify frontend loads with test environment API URL
4. Verify API requests go to test backend server
5. Login with test credentials
6. Verify authentication uses test database
7. Create test issue
8. Verify data persists in test database
9. Check application configuration
10. Verify configuration is loaded from environment variables
11. Verify security settings are appropriate for test environment
12. Verify CORS allows test frontend origin
13. Verify session timeout is configured for testing
14. Logout and verify session behavior
15. Verify all configuration is appropriate for test environment

**THEN / EXPECTED_RESULT**
- Configuration exists as environment-specific parameters
- Configuration injection occurs at runtime
- Frontend API URL is configured for test environment
- Backend database connection is configured for test environment
- Security settings are appropriate for test environment
- CORS allows test frontend origin
- Configuration validation occurs at startup
- Sensible defaults can be overridden for specific deployments
- Environment isolation exists (test, staging, production)
- No code changes are required for different environments
- Deployment flexibility is enabled
- Runtime configuration provides deployment agility

**TRACE**
- CIS: DC-DEPLOY-002, DC-DEPLOY-001
- SRS: CON-TECH-005, NFR-POR-002
- SDS: SDS-OPS-001, SDS-OPS-002

---

#### STS-TC-E2E-019

**TITLE**
Component Composition and Reusability Workflow

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
Verify component-based architecture with reusable, composable UI components.

**GIVEN / PREREQUISITES**
- FastAPI server is running
- Frontend application is running
- User is logged in
- Browser automation tool is available

**WHEN / TEST_STEPS**
1. Navigate to issue list page
2. Identify reusable components (IssueCard, FilterControl, SearchBox)
3. Verify IssueCard component displays multiple issues consistently
4. Click on different IssueCards
5. Verify each IssueCard maintains independent state
6. Navigate to create issue page
7. Identify form components (FormField, Button, Dropdown)
8. Verify form fields use consistent form components
9. Navigate to issue detail page
10. Verify CommentList and CommentForm components are displayed
11. Add comment and verify CommentForm behavior
12. Navigate to login page
13. Verify login form uses same form components (reusability)
14. Verify component hierarchy is maintained (nested parent-child)
15. Verify component composition builds complex interfaces from simple components

**THEN / EXPECTED_RESULT**
- UI components are reusable and composable building blocks
- Component hierarchy exists as nested parent-child relationships
- Component state is encapsulated within components
- Same components are reused across different pages (FormField, Button)
- Component composition combines simple components into complex interfaces
- Components maintain independent state
- Component encapsulation improves maintainability
- Reusable components reduce duplication
- Component composition provides flexibility
- UI is maintainable and testable
- Rich interactive experiences are supported

**TRACE**
- CIS: DC-UI-001, DC-UI-003
- SRS: FR-ISSUE-001, FR-ISSUE-002, FR-COMMENT-001, NFR-USA-001
- SDS: SDS-DES-FE-001, SDS-DES-FE-002, SDS-DES-FE-003, SDS-DES-FE-004

---

## Appendix A. Traceability Policy (Informative)

> This appendix defines how this STS participates in
> traceability, verification, and reporting pipelines.
>
> It does not define test content.

### A.1 Trace Enablement

This STS enables complete traceability through:
- Unique Trace IDs for all test cases (STS-TC-UNIT-*, STS-TC-INT-*, STS-TC-E2E-*)
- References to SRS functional requirements (FR-*)
- References to SRS non-functional requirements (NFR-*)
- References to SRS business rules (BR-*)
- References to SDS design components (SDS-DES-*, SDS-FLW-*, SDS-INT-*, SDS-XCUT-*, SDS-ERR-*)

### A.2 Trace Scope

**Traceability Coverage**:
- 100% of test cases have unique Trace IDs
- 100% of test cases trace to SRS requirements
- 100% of test cases trace to SDS design components
- All SDS design components are covered by at least one test case
- All SRS functional requirements are covered by at least one test case

**Layer-Specific Traceability**:
- Unit tests trace to SDS design components and SRS requirements
- Integration tests trace to SDS flows and SRS requirements
- E2E tests trace to SDS interfaces and SRS requirements

### A.3 Partial Trace and Exceptions

**No Exceptions**:
- All test cases must have complete traceability
- No test cases without trace to SRS and SDS
- Traceability is verified before STS is considered complete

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
- STS-TC-UNIT-001: Test `Issue.validateStatus()` function
- STS-TC-INT-001: Test Issue Controller → Model → Database flow
- STS-TC-E2E-001: Test login → create issue → logout workflow

---

## Appendix C. Methodology Compatibility Notes (Informative)

- This STS structure is compatible with TDD, BDD, and ATDD workflows.
- Given / When / Then semantics are supported through structured fields.
- Methodology usage does not alter document authority or governance.

---

## Appendix D. Notes

This STS document follows the Contract Coding Skill methodology with:
- Trace ID format: STS-TC-<LAYER>-<ID> where LAYER ∈ {UNIT, INT, E2E}
- All test scenarios traceable to SRS requirements and SDS design components
- Single source of truth maintained in task.md and boundary.md
- Compliance with base.md and spec.md rules
- Language: English (as configured in project.language.specs)
- Path: specs/sts.md (as configured in project.paths.specs_dir)
