---
id: r05-sts
document: Software Test Specification (STS)
version: 1.7
status: Draft
author: Spark Tsai
created: 2026-05-17
updated: 2026-05-23
sds_version: 2.1
sds_id: r02-sds
css_version: 2.1
css_id: r04-css
cas_version: 2.1
cas_id: r02-cas
cis_version: 2.1
cis_id: r03-cis
---

# Software Test Specification (STS)

> This document defines a **structural test specification**.
>
> It specifies **externally observable behaviors and acceptance conditions**
> without assuming any test framework, tooling, or implementation strategy.

---

## Change History

| Version | Date       | Author     | Description                                                                                                                           |
| ------- | ---------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| 1.7     | 2026-05-23 | Spark Tsai | Enhanced user management E2E tests with CIS v2.1 traceability, covering implementation guidance and conceptual decisions              |
| 1.6     | 2026-05-23 | Spark Tsai | Enhanced user management integration tests with CAS v2.1 traceability, covering authorization separation and architecture constraints |
| 1.5     | 2026-05-23 | Spark Tsai | Added 18 comprehensive unit tests for user management based on CSS v2.1, covering frontend and backend user functionality             |
| 1.4     | 2026-05-23 | Spark Tsai | Added 21 user management tests and enhanced authentication tests with account status validation                                       |
| 1.3     | 2026-05-17 | Spark Tsai | Added 6 new E2E tests based on CIS (s05-cis)                                                                                          |
| 1.2     | 2026-05-17 | Spark Tsai | Added 10 new integration tests based on CAS (s04-cas)                                                                                 |
| 1.1     | 2026-05-17 | Spark Tsai | Added 26 new unit tests based on CSS (s06-css)                                                                                        |
| 1.0     | 2026-05-17 | Spark Tsai | Initial STS for Issue System                                                                                                          |

---

## 1. Introduction

### 1.1 Purpose

This Software Test Specification (STS) document defines the test strategy and test cases for the Issue Management System. It specifies three layers of testing—Unit, Integration, and End-to-End—to ensure comprehensive coverage of all functional and non-functional requirements defined in the SRS (s01-srs) and designed in the SDS (s02-sds).

### 1.2 Scope

The STS covers:
- **Unit Tests**: Verification of individual functions, methods, and classes in isolation with mocked dependencies
- **Integration Tests**: Verification of component interactions and data flow with real dependencies within application boundaries
- **E2E Tests**: Verification of complete user workflows through the UI with real browser, server, and database

**Test Coverage Areas**:
- Issue management (CRUD operations, filtering, searching)
- User authentication (registration, login, session management, logout)
- Comment system (add and display comments)
- Cross-cutting concerns (security, validation, error handling)

### 1.3 Definitions, Acronyms, Abbreviations

| Term             | Description                                               |
| ---------------- | --------------------------------------------------------- |
| STS              | Software Test Specification                               |
| SRS              | Software Requirements Specification                       |
| SDS              | Software Design Specification                             |
| FR               | Functional Requirement                                    |
| NFR              | Non-Functional Requirement                                |
| Unit Test        | Tests isolated function behavior with mocked dependencies |
| Integration Test | Tests component interactions with real dependencies       |
| E2E Test         | Tests complete user workflows through UI                  |
| BDD              | Behavior-Driven Development                               |
| TDD              | Test-Driven Development                                   |

### 1.4 References

| Document               | Location                           |
| ---------------------- | ---------------------------------- |
| SRS v1.1               | specs/srs.md                       |
| SDS v2.1               | specs/sds.md                       |
| CSS v2.1               | specs/css.md                       |
| CAS v2.1               | specs/cas.md                       |
| CIS v2.1               | specs/cis.md                       |
| Project Initialization | docs/01-init.md                    |
| Configuration          | skills/contract-coding/config.yaml |

### 1.5 Document Overview

This document is organized into seven main sections:
1. Introduction - Purpose, scope, and terminology
2. Overall Test Description - Test perspective, scope, roles, environment
3. Test Specifications - Unit Test Suite with detailed test cases
4. Test Specifications - Integration Test Suite with detailed test cases
5. Test Specifications - E2E Test Suite with detailed test cases
6. Traceability Matrix - Mapping of all test cases to SRS, SDS, CSS, CAS, and CIS
7. Appendices - Traceability policy, authoring constraints, methodology notes

---

## 2. Overall Test Description

### 2.1 Test Perspective

Testing follows a multi-layer approach with distinct strategies for each test type:

**Unit Test Perspective**:
- Verify individual functions, methods, and classes in isolation
- Mock external dependencies (database, file system, network)
- Focus on code logic and edge cases
- Fast execution (milliseconds)
- Test framework: Vitest (frontend), Pytest (backend)

**Integration Test Perspective**:
- Verify interactions between components and data flow
- Use real dependencies within application boundary
- Test database operations, session management, API contracts
- Medium execution time (seconds)
- Test framework: Vitest (frontend), Pytest with test database (backend)

**E2E Test Perspective**:
- Verify complete user workflows from UI to database
- Test through browser automation (Playwright)
- Include session management, page navigation, form submission
- Slower execution (seconds to tens of seconds)
- Test framework: Playwright

### 2.2 Test Scope and Coverage

**Unit Test Coverage**:
- Input validation functions (e.g., password hashing, token generation)
- Business logic functions (e.g., Issue.validateStatus(), Comment.formatTimestamp())
- Utility functions (e.g., query builders, formatters)
- Data transformation functions (e.g., API response mappers)
- Component rendering logic (React components with mocked props)

**Integration Test Coverage**:
- API endpoint to database interactions
- Session management flows (login → session creation → validation)
- Authentication middleware and authorization checks
- Error handling and validation chains
- Service layer to data access layer interactions
- Frontend API client to backend integration

**E2E Test Coverage**:
- Complete user workflows (login → create issue → add comment → logout)
- UI interactions and navigation
- Form submissions and error displays
- Session persistence across pages
- Multi-step operations
- Authorization enforcement at UI level

### 2.3 Test Roles and Responsibilities

| Role            | Responsibilities                                                          |
| --------------- | ------------------------------------------------------------------------- |
| Test Architect  | Define test strategy, select test frameworks, establish testing standards |
| Frontend Tester | Implement and maintain frontend unit and integration tests                |
| Backend Tester  | Implement and maintain backend unit and integration tests                 |
| E2E Tester      | Implement and maintain end-to-end test scenarios                          |
| QA Engineer     | Execute test suites, report defects, verify fixes                         |

### 2.4 Test Environment Assumptions

**Unit Test Environment**:
- Node.js 18+ runtime (frontend)
- Python 3.8+ runtime (backend)
- No database required (in-memory mocks)
- No server required
- Test runner frameworks: Vitest (frontend), Pytest (backend)

**Integration Test Environment**:
- Node.js 18+ runtime (frontend)
- Python 3.8+ runtime (backend)
- Test database (SQLite in-memory or test file)
- FastAPI server running on test port
- No browser required

**E2E Test Environment**:
- Frontend dev server running (Vite)
- Backend API server running (FastAPI)
- Test database (SQLite)
- Headless browser (Playwright)
- Network access for HTTP requests

### 2.5 Test Constraints

- E2E tests require full application stack to be running
- Integration tests require database setup and teardown
- Unit tests must not have external dependencies
- Test data must be isolated between test cases
- Tests must be deterministic and repeatable

### 2.6 Assumptions and Dependencies

**Assumptions**:
- Modern web browser available for E2E tests
- Node.js and Python runtimes installed
- Test data can be created and destroyed safely
- Network latency is minimal in test environment

**Dependencies**:
- Vitest framework for frontend unit/integration tests
- Pytest framework for backend unit/integration tests
- Playwright framework for E2E tests
- SQLite for test database
- Mock libraries for unit tests (vitest/mock, unittest.mock)

---

## 3. Test Specifications - Unit Test Suite

> Unit tests verify individual functions and methods in isolation.
> Dependencies are mocked. Tests execute quickly (milliseconds).

### 3.1 Authentication Unit Tests

#### STS-TC-UNIT-001

**TITLE**
Password Hashing Function

**LAYER**
UNIT - Tests isolated password hashing function with mocked bcrypt

**DESCRIPTION**
Verify that the password hashing function correctly hashes passwords using bcrypt with salt generation and returns a hash that can be verified.

**GIVEN / PREREQUISITES**
- Password hashing function is imported
- Mock bcrypt library is configured
- Test password string is available

**WHEN / TEST_STEPS**
1. Call hash_password() with a plain text password
2. Call verify_password() with the original password and returned hash
3. Call verify_password() with wrong password and returned hash

**THEN / EXPECTED_RESULT**
- hash_password() returns a non-empty string
- The hash is different from the original password
- verify_password() returns true for correct password
- verify_password() returns false for incorrect password

**TRACE**
- SRS: FR-AUTH-001, NFR-SEC-001
- SDS: SDS-XCUT-SEC-001, SDS-DES-BE-005

---

#### STS-TC-UNIT-002

**TITLE**
Session Token Generation

**LAYER**
UNIT - Tests isolated session token generation function

**DESCRIPTION**
Verify that the session token generation function creates cryptographically secure, unique tokens.

**GIVEN / PREREQUISITES**
- Token generation function is imported
- Mock secrets library is configured

**WHEN / TEST_STEPS**
1. Call generate_session_token() once
2. Call generate_session_token() multiple times (e.g., 100)

**THEN / EXPECTED_RESULT**
- Returned token is a non-empty string
- Token length is at least 32 characters
- Multiple calls generate different tokens (no duplicates in 100 calls)
- Token contains only URL-safe characters

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, NFR-SEC-002
- SDS: SDS-XCUT-SEC-001, SDS-DES-BE-005

---

#### STS-TC-UNIT-003

**TITLE**
Username Validation Function

**LAYER**
UNIT - Tests isolated username validation logic

**DESCRIPTION**
Verify that username validation correctly enforces business rules for username format and length.

**GIVEN / PREREQUISITES**
- Username validation function is imported
- Test username strings with various characteristics

**WHEN / TEST_STEPS**
1. Validate a valid username (3-50 alphanumeric characters)
2. Validate a username shorter than 3 characters
3. Validate a username longer than 50 characters
4. Validate a username with special characters
5. Validate an empty username

**THEN / EXPECTED_RESULT**
- Valid username returns no errors
- Username < 3 characters returns length error
- Username > 50 characters returns length error
- Username with special characters returns format error
- Empty username returns required field error

**TRACE**
- SRS: FR-AUTH-001, BR-AUTH-001
- SDS: SDS-XCUT-VAL-001, SDS-DES-BE-005

---

#### STS-TC-UNIT-004

**TITLE**
Password Validation Function

**LAYER**
UNIT - Tests isolated password validation logic

**DESCRIPTION**
Verify that password validation correctly enforces minimum length requirements.

**GIVEN / PREREQUISITES**
- Password validation function is imported
- Test password strings with various lengths

**WHEN / TEST_STEPS**
1. Validate a valid password (8+ characters)
2. Validate a password with 7 characters
3. Validate a password with exactly 8 characters
4. Validate an empty password

**THEN / EXPECTED_RESULT**
- Password >= 8 characters returns no errors
- Password < 8 characters returns minimum length error
- Password with exactly 8 characters returns no errors
- Empty password returns required field error

**TRACE**
- SRS: FR-AUTH-001, BR-AUTH-002
- SDS: SDS-XCUT-VAL-001, SDS-DES-BE-005

---

### 3.2 Issue Management Unit Tests

#### STS-TC-UNIT-005

**TITLE**
Issue Status Validation

**LAYER**
UNIT - Tests isolated issue status validation logic

**DESCRIPTION**
Verify that issue status validation correctly accepts only valid status values (Open, In Progress, Done).

**GIVEN / PREREQUISITES**
- Issue status validation function is imported
- Test status strings with various values

**WHEN / TEST_STEPS**
1. Validate "Open" status
2. Validate "In Progress" status
3. Validate "Done" status
4. Validate "Invalid" status
5. Validate empty string
6. Validate null value with default

**THEN / EXPECTED_RESULT**
- "Open", "In Progress", "Done" are accepted as valid
- "Invalid" status is rejected with error
- Empty string is rejected or defaulted
- Null value returns default "Open"

**TRACE**
- SRS: FR-ISSUE-001, BR-ISSUE-001
- SDS: SDS-XCUT-VAL-001, SDS-DES-BE-003

---

#### STS-TC-UNIT-006

**TITLE**
Issue Priority Validation

**LAYER**
UNIT - Tests isolated issue priority validation logic

**DESCRIPTION**
Verify that issue priority validation correctly accepts only valid priority values (Low, Medium, High).

**GIVEN / PREREQUISITES**
- Issue priority validation function is imported
- Test priority strings with various values

**WHEN / TEST_STEPS**
1. Validate "Low" priority
2. Validate "Medium" priority
3. Validate "High" priority
4. Validate "Invalid" priority
5. Validate null value with default

**THEN / EXPECTED_RESULT**
- "Low", "Medium", "High" are accepted as valid
- "Invalid" priority is rejected with error
- Null value returns default "Medium"

**TRACE**
- SRS: FR-ISSUE-001, BR-ISSUE-003
- SDS: SDS-XCUT-VAL-001, SDS-DES-BE-003

---

#### STS-TC-UNIT-007

**TITLE**
Issue Title Validation

**LAYER**
UNIT - Tests isolated issue title validation logic

**DESCRIPTION**
Verify that issue title validation enforces required field and maximum length constraints.

**GIVEN / PREREQUISITES**
- Issue title validation function is imported
- Test title strings with various lengths

**WHEN / TEST_STEPS**
1. Validate a title with 1 character
2. Validate a title with 200 characters
3. Validate a title with 201 characters
4. Validate a title with only whitespace
5. Validate an empty title

**THEN / EXPECTED_RESULT**
- Title with 1-200 characters is accepted
- Title with 201+ characters is rejected with max length error
- Whitespace-only title is rejected or trimmed
- Empty title is rejected with required field error

**TRACE**
- SRS: FR-ISSUE-001, DATA-ISSUE-001
- SDS: SDS-XCUT-VAL-001, SDS-DES-BE-003

---

#### STS-TC-UNIT-008

**TITLE**
Issue Query Builder - Status Filter

**LAYER**
UNIT - Tests isolated query builder for status filtering

**DESCRIPTION**
Verify that the issue query builder correctly applies status filter when status parameter is provided.

**GIVEN / PREREQUISITES**
- Issue query builder function is imported
- Mock query object is configured
- Status filter value is provided

**WHEN / TEST_STEPS**
1. Call build_issue_query() with status="Open"
2. Call build_issue_query() with status="In Progress"
3. Call build_issue_query() without status parameter

**THEN / EXPECTED_RESULT**
- Query includes WHERE clause for status when parameter provided
- Status filter is correctly applied with equality operator
- Query does not include status filter when parameter not provided

**TRACE**
- SRS: FR-ISSUE-006
- SDS: SDS-DES-BE-003, SDS-DES-DB-002

---

#### STS-TC-UNIT-009

**TITLE**
Issue Query Builder - Search Filter

**LAYER**
UNIT - Tests isolated query builder for title search

**DESCRIPTION**
Verify that the issue query builder correctly applies search filter when search parameter is provided.

**GIVEN / PREREQUISITES**
- Issue query builder function is imported
- Mock query object is configured
- Search term value is provided

**WHEN / TEST_STEPS**
1. Call build_issue_query() with search="bug"
2. Call build_issue_query() with search="Bug" (different case)
3. Call build_issue_query() without search parameter

**THEN / EXPECTED_RESULT**
- Query includes WHERE clause with LIKE operator when search provided
- Search is case-insensitive
- Search uses partial matching (%term%)
- Query does not include search filter when parameter not provided

**TRACE**
- SRS: FR-ISSUE-007
- SDS: SDS-DES-BE-003, SDS-DES-DB-002

---

### 3.3 Comment Unit Tests

#### STS-TC-UNIT-010

**TITLE**
Comment Content Validation

**LAYER**
UNIT - Tests isolated comment content validation logic

**DESCRIPTION**
Verify that comment content validation enforces required field constraint.

**GIVEN / PREREQUISITES**
- Comment content validation function is imported
- Test content strings with various values

**WHEN / TEST_STEPS**
1. Validate a non-empty comment content
2. Validate an empty string content
3. Validate a whitespace-only content
4. Validate null content

**THEN / EXPECTED_RESULT**
- Non-empty content is accepted
- Empty string is rejected with required field error
- Whitespace-only content is rejected or trimmed
- Null content is rejected with required field error

**TRACE**
- SRS: FR-COMMENT-001, DATA-COMMENT-001
- SDS: SDS-XCUT-VAL-001, SDS-DES-BE-003

---

#### STS-TC-UNIT-011

**TITLE**
Timestamp Formatting Function

**LAYER**
UNIT - Tests isolated timestamp formatting function

**DESCRIPTION**
Verify that comment timestamp is correctly formatted for display.

**GIVEN / PREREQUISITES**
- Timestamp formatting function is imported
- Test datetime values are available

**WHEN / TEST_STEPS**
1. Call format_timestamp() with a valid datetime
2. Call format_timestamp() with null value
3. Call format_timestamp() with different timezone

**THEN / EXPECTED_RESULT**
- Returns formatted string in human-readable format
- Null value returns "N/A" or similar placeholder
- Format is consistent across calls

**TRACE**
- SRS: FR-COMMENT-002, UI-ISSUE-002
- SDS: SDS-DES-BE-003

---

### 3.4 Frontend Unit Tests

#### STS-TC-UNIT-012

**TITLE**
Auth State Reducer - Login Success

**LAYER**
UNIT - Tests isolated auth state reducer for login action

**DESCRIPTION**
Verify that the auth state reducer correctly updates state on successful login action.

**GIVEN / PREREQUISITES**
- Auth reducer function is imported
- Initial auth state is defined

**WHEN / TEST_STEPS**
1. Dispatch LOGIN_SUCCESS action with user data
2. Check resulting state

**THEN / EXPECTED_RESULT**
- isAuthenticated is set to true
- user is set to provided user data
- sessionLoading is set to false
- error is null

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003
- SDS: SDS-DES-FE-003

---

#### STS-TC-UNIT-013

**TITLE**
Auth State Reducer - Logout

**LAYER**
UNIT - Tests isolated auth state reducer for logout action

**DESCRIPTION**
Verify that the auth state reducer correctly resets state on logout action.

**GIVEN / PREREQUISITES**
- Auth reducer function is imported
- Authenticated state is set (user logged in)

**WHEN / TEST_STEPS**
1. Dispatch LOGOUT action
2. Check resulting state

**THEN / EXPECTED_RESULT**
- isAuthenticated is set to false
- user is set to null
- sessionLoading is set to false

**TRACE**
- SRS: FR-AUTH-004
- SDS: SDS-DES-FE-003

---

#### STS-TC-UNIT-014

**TITLE**
Issue State Reducer - Filter Update

**LAYER**
UNIT - Tests isolated issue state reducer for filter updates

**DESCRIPTION**
Verify that the issue state reducer correctly updates filter state when filters change.

**GIVEN / PREREQUISITES**
- Issue reducer function is imported
- Initial issue state with filters is defined

**WHEN / TEST_STEPS**
1. Dispatch SET_FILTER action with status="Open"
2. Dispatch SET_FILTER action with search="bug"
3. Check resulting state

**THEN / EXPECTED_RESULT**
- status filter is updated to "Open"
- search filter is updated to "bug"
- Other state remains unchanged

**TRACE**
- SRS: FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-FE-003

---

#### STS-TC-UNIT-015

**TITLE**
API Client - Request Interceptor

**LAYER**
UNIT - Tests isolated API client request interceptor

**DESCRIPTION**
Verify that the API client correctly adds credentials to outgoing requests.

**GIVEN / PREREQUISITES**
- API client is imported
- Mock axios instance is configured

**WHEN / TEST_STEPS**
1. Make a GET request through API client
2. Intercept the request configuration

**THEN / EXPECTED_RESULT**
- withCredentials is set to true
- baseURL is correctly applied
- Request headers are properly set

**TRACE**
- SRS: NFR-SEC-002, FR-AUTH-003
- SDS: SDS-INT-FE-001, SDS-XCUT-CORS-001

---

#### STS-TC-UNIT-016

**TITLE**
API Client - Response Error Handler

**LAYER**
UNIT - Tests isolated API client error interceptor

**DESCRIPTION**
Verify that the API client correctly handles 401 responses and triggers logout.

**GIVEN / PREREQUISITES**
- API client is imported
- Mock axios response with 401 status

**WHEN / TEST_STEPS**
1. Simulate API response with 401 status
2. Check error interceptor behavior

**THEN / EXPECTED_RESULT**
- Error is intercepted
- Logout action is dispatched
- Error is properly rejected

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-003
- SDS: SDS-ERR-FE-001, SDS-INT-FE-001

---

### 3.5 Backend Unit Tests

#### STS-TC-UNIT-017

**TITLE**
Issue Service - Create Issue

**LAYER**
UNIT - Tests isolated issue service create method with mocked database

**DESCRIPTION**
Verify that the issue service correctly creates an issue with reporter_id set to current user.

**GIVEN / PREREQUISITES**
- IssueService class is imported
- Mock database session is configured
- IssueCreate schema data is provided
- Current user ID is available

**WHEN / TEST_STEPS**
1. Call issue_service.create_issue() with issue data and user_id
2. Check database operations

**THEN / EXPECTED_RESULT**
- Issue object is created with correct field values
- reporter_id is set to provided user_id
- Default status is "Open"
- Default priority is "Medium"
- Database commit is called

**TRACE**
- SRS: FR-ISSUE-001, BR-ISSUE-003
- SDS: SDS-DES-BE-003, SDS-DES-BE-004

---

#### STS-TC-UNIT-018

**TITLE**
Issue Service - List Issues with Filters

**LAYER**
UNIT - Tests isolated issue service list method with mocked database

**DESCRIPTION**
Verify that the issue service correctly applies status and search filters when listing issues.

**GIVEN / PREREQUISITES**
- IssueService class is imported
- Mock database session with query chain is configured
- Filter parameters are provided

**WHEN / TEST_STEPS**
1. Call issue_service.list_issues() with status="Open"
2. Call issue_service.list_issues() with search="bug"
3. Call issue_service.list_issues() with both filters
4. Verify query construction

**THEN / EXPECTED_RESULT**
- Status filter is applied when provided
- Search filter is applied when provided
- Both filters can be applied together
- Pagination (skip/limit) is applied correctly

**TRACE**
- SRS: FR-ISSUE-005, FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-BE-003, SDS-DES-DB-002

---

#### STS-TC-UNIT-019

**TITLE**
Auth Service - Verify Credentials

**LAYER**
UNIT - Tests isolated auth service verify method with mocked database

**DESCRIPTION**
Verify that the auth service correctly verifies user credentials.

**GIVEN / PREREQUISITES**
- AuthService class is imported
- Mock database session is configured
- Mock user with hashed password exists
- Password verification function is mocked

**WHEN / TEST_STEPS**
1. Call auth_service.verify_credentials() with correct username/password
2. Call auth_service.verify_credentials() with wrong password
3. Call auth_service.verify_credentials() with non-existent username

**THEN / EXPECTED_RESULT**
- Correct credentials return user object
- Wrong password returns None or raises exception
- Non-existent username returns None or raises exception
- Password hash verification is called

**TRACE**
- SRS: FR-AUTH-002, NFR-SEC-001
- SDS: SDS-DES-BE-003, SDS-DES-BE-005

---

#### STS-TC-UNIT-020

**TITLE**
Session Manager - Create Session

**LAYER**
UNIT - Tests isolated session creation with mocked dependencies

**DESCRIPTION**
Verify that session manager creates a session with correct expiration time.

**GIVEN / PREREQUISITES**
- SessionManager class is imported
- Mock database session is configured
- Mock token generator is configured

**WHEN / TEST_STEPS**
1. Call session_manager.create_session() with user_id
2. Check created session object

**THEN / EXPECTED_RESULT**
- Session token is generated
- user_id is set correctly
- expires_at is set to current time + session duration
- Session is saved to database

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, NFR-SEC-002
- SDS: SDS-DES-BE-005, SDS-XCUT-SEC-001

---

#### STS-TC-UNIT-021

**TITLE**
Session Manager - Validate Session

**LAYER**
UNIT - Tests isolated session validation with mocked dependencies

**DESCRIPTION**
Verify that session manager correctly validates active and expired sessions.

**GIVEN / PREREQUISITES**
- SessionManager class is imported
- Mock database session is configured
- Mock active and expired sessions exist

**WHEN / TEST_STEPS**
1. Call session_manager.validate_session() with valid token
2. Call session_manager.validate_session() with expired token
3. Call session_manager.validate_session() with invalid token

**THEN / EXPECTED_RESULT**
- Valid token returns associated user
- Expired token returns None or raises exception
- Invalid token returns None or raises exception
- Expiration check compares current time with expires_at

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002
- SDS: SDS-DES-BE-005

---

### 3.6 Error Handling Unit Tests

#### STS-TC-UNIT-022

**TITLE**
Validation Exception - To HTTP Response

**LAYER**
UNIT - Tests isolated validation exception to HTTP response conversion

**DESCRIPTION**
Verify that validation exceptions are correctly converted to HTTP error responses.

**GIVEN / PREREQUISITES**
- ValidationException class is imported
- Mock request object is configured

**WHEN / TEST_STEPS**
1. Raise ValidationException with message
2. Convert exception to HTTP response
3. Check response structure

**THEN / EXPECTED_RESULT**
- HTTP status code is 400
- Response body contains error message
- Response follows standard error format

**TRACE**
- SRS: NFR-USB-001, NFR-REL-001
- SDS: SDS-ERR-BE-001, SDS-INT-API-001

---

#### STS-TC-UNIT-023

**TITLE**
Unauthorized Exception - To HTTP Response

**LAYER**
UNIT - Tests isolated unauthorized exception to HTTP response conversion

**DESCRIPTION**
Verify that unauthorized exceptions are correctly converted to HTTP 401 responses.

**GIVEN / PREREQUISITES**
- UnauthorizedException class is imported
- Mock request object is configured

**WHEN / TEST_STEPS**
1. Raise UnauthorizedException with message
2. Convert exception to HTTP response
3. Check response structure

**THEN / EXPECTED_RESULT**
- HTTP status code is 401
- Response body contains error message
- Response follows standard error format

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-003
- SDS: SDS-ERR-BE-001, SDS-INT-API-001

---

#### STS-TC-UNIT-024

**TITLE**
Database Error Handler - Integrity Error

**LAYER**
UNIT - Tests isolated database integrity error conversion

**DESCRIPTION**
Verify that database integrity errors are correctly converted to application exceptions.

**GIVEN / PREREQUISITES**
- Database error handler function is imported
- Mock SQLAlchemy IntegrityError is configured

**WHEN / TEST_STEPS**
1. Simulate unique constraint violation (e.g., duplicate username)
2. Call error handler with IntegrityError
3. Check resulting exception

**THEN / EXPECTED_RESULT**
- Unique constraint violation returns ValidationException
- Error message indicates duplicate field
- HTTP status code would be 409 Conflict

**TRACE**
- SRS: BR-AUTH-001, NFR-REL-002
- SDS: SDS-ERR-DB-001, SDS-XCUT-VAL-001

---

#### STS-TC-UNIT-025

**TITLE**
Forbidden Exception - To HTTP Response

**LAYER**
UNIT - Tests isolated forbidden exception to HTTP response conversion

**DESCRIPTION**
Verify that forbidden exceptions are correctly converted to HTTP 403 responses.

**GIVEN / PREREQUISITES**
- ForbiddenException class is imported
- Mock request object is configured

**WHEN / TEST_STEPS**
1. Raise ForbiddenException with message
2. Convert exception to HTTP response
3. Check response structure

**THEN / EXPECTED_RESULT**
- HTTP status code is 403
- Response body contains error message
- Response follows standard error format

**TRACE**
- SRS: FR-ISSUE-003, FR-ISSUE-004, NFR-SEC-003
- SDS: SDS-ERR-BE-001, SDS-INT-API-001
- CSS: CL-BE-CORE-003

---

#### STS-TC-UNIT-026

**TITLE**
Not Found Exception - To HTTP Response

**LAYER**
UNIT - Tests isolated not found exception to HTTP response conversion

**DESCRIPTION**
Verify that not found exceptions are correctly converted to HTTP 404 responses.

**GIVEN / PREREQUISITES**
- NotFoundException class is imported
- Mock request object is configured

**WHEN / TEST_STEPS**
1. Raise NotFoundException with resource type
2. Convert exception to HTTP response
3. Check response structure

**THEN / EXPECTED_RESULT**
- HTTP status code is 404
- Response body contains error message with resource type
- Response follows standard error format

**TRACE**
- SRS: FR-ISSUE-002, FR-COMMENT-002
- SDS: SDS-ERR-BE-001, SDS-INT-API-001
- CSS: CL-BE-CORE-004

---

### 3.7 Frontend Component Unit Tests

#### STS-TC-UNIT-027

**TITLE**
Button Component - Renders Variants

**LAYER**
UNIT - Tests isolated Button component rendering

**DESCRIPTION**
Verify that Button component correctly renders with different style variants.

**GIVEN / PREREQUISITES**
- Button component is imported
- Test renderer is configured

**WHEN / TEST_STEPS**
1. Render Button with variant="primary"
2. Render Button with variant="secondary"
3. Render Button with variant="danger"
4. Render Button with disabled=true

**THEN / EXPECTED_RESULT**
- Primary variant renders with primary class
- Secondary variant renders with secondary class
- Danger variant renders with danger class
- Disabled button has disabled attribute
- All variants render button element

**TRACE**
- SRS: NFR-USB-001
- SDS: SDS-DES-FE-002
- CSS: CL-FE-COMMON-001

---

#### STS-TC-UNIT-028

**TITLE**
Button Component - Click Handler

**LAYER**
UNIT - Tests isolated Button component click behavior

**DESCRIPTION**
Verify that Button component correctly calls click handler.

**GIVEN / PREREQUISITES**
- Button component is imported
- Mock click handler is configured

**WHEN / TEST_STEPS**
1. Render Button with onClick handler
2. Simulate button click
3. Verify handler is called

**THEN / EXPECTED_RESULT**
- Click handler is called exactly once
- Handler is not called when button is disabled
- Event object is passed to handler

**TRACE**
- SRS: NFR-USB-001
- SDS: SDS-DES-FE-002
- CSS: CL-FE-COMMON-001

---

#### STS-TC-UNIT-029

**TITLE**
Input Component - Value and Changes

**LAYER**
UNIT - Tests isolated Input component value handling

**DESCRIPTION**
Verify that Input component correctly displays value and calls onChange.

**GIVEN / PREREQUISITES**
- Input component is imported
- Mock change handler is configured

**WHEN / TEST_STEPS**
1. Render Input with initial value
2. Render Input with label
3. Simulate value change
4. Render Input with error message

**THEN / EXPECTED_RESULT**
- Input displays initial value
- Label is rendered with correct htmlFor
- onChange handler is called with new value
- Error message is displayed when provided
- Input has appropriate error styling

**TRACE**
- SRS: NFR-USB-001
- SDS: SDS-DES-FE-002
- CSS: CL-FE-COMMON-002

---

#### STS-TC-UNIT-030

**TITLE**
LoginForm Component - Form Submission

**LAYER**
UNIT - Tests isolated LoginForm component submission

**DESCRIPTION**
Verify that LoginForm component correctly handles form submission.

**GIVEN / PREREQUISITES**
- LoginForm component is imported
- Mock login service is configured
- Mock navigate is configured

**WHEN / TEST_STEPS**
1. Render LoginForm
2. Fill username and password fields
3. Submit form with valid data
4. Submit form with empty fields
5. Submit form with invalid credentials

**THEN / EXPECTED_RESULT**
- Form calls login service with correct credentials
- Successful login triggers navigation
- Validation errors are displayed for empty fields
- Login errors are displayed for invalid credentials
- Loading state is shown during submission

**TRACE**
- SRS: FR-AUTH-002, UI-AUTH-001
- SDS: SDS-DES-FE-002
- CSS: CL-FE-AUTH-001

---

#### STS-TC-UNIT-031

**TITLE**
RegisterForm Component - Password Confirmation

**LAYER**
UNIT - Tests isolated RegisterForm component password confirmation

**DESCRIPTION**
Verify that RegisterForm component validates password confirmation.

**GIVEN / PREREQUISITES**
- RegisterForm component is imported
- Mock register service is configured

**WHEN / TEST_STEPS**
1. Render RegisterForm
2. Submit with mismatched passwords
3. Submit with matching valid passwords
4. Submit with short password

**THEN / EXPECTED_RESULT**
- Mismatched passwords show confirmation error
- Matching passwords proceed to registration
- Short password shows minimum length error
- Registration service is called with correct data on success

**TRACE**
- SRS: FR-AUTH-001, BR-AUTH-002, UI-AUTH-002
- SDS: SDS-DES-FE-002
- CSS: CL-FE-AUTH-002

---

#### STS-TC-UNIT-032

**TITLE**
IssueList Component - Renders Issues

**LAYER**
UNIT - Tests isolated IssueList component rendering

**DESCRIPTION**
Verify that IssueList component correctly renders issue cards.

**GIVEN / PREREQUISITES**
- IssueList component is imported
- Mock issue data is configured

**WHEN / TEST_STEPS**
1. Render IssueList with issues
2. Render IssueList with empty array
3. Render IssueList with loading state
4. Render IssueList with error state

**THEN / EXPECTED_RESULT**
- Each issue renders as IssueCard
- Empty state shows appropriate message
- Loading state shows loading indicator
- Error state shows error message
- Correct number of cards is rendered

**TRACE**
- SRS: FR-ISSUE-005, UI-ISSUE-001
- SDS: SDS-DES-FE-002
- CSS: CL-FE-ISSUE-001

---

#### STS-TC-UNIT-033

**TITLE**
IssueCard Component - Display Issue Data

**LAYER**
UNIT - Tests isolated IssueCard component rendering

**DESCRIPTION**
Verify that IssueCard component correctly displays issue information.

**GIVEN / PREREQUISITES**
- IssueCard component is imported
- Mock issue data is configured

**WHEN / TEST_STEPS**
1. Render IssueCard with issue data
2. Verify issue details are displayed
3. Click on card
4. Verify click handler

**THEN / EXPECTED_RESULT**
- Issue title is displayed
- Status indicator is shown with correct styling
- Priority indicator is shown with correct styling
- Assignee and reporter are displayed
- Click handler is called with issue ID

**TRACE**
- SRS: FR-ISSUE-005, UI-ISSUE-001
- SDS: SDS-DES-FE-002
- CSS: CL-FE-ISSUE-002

---

#### STS-TC-UNIT-034

**TITLE**
IssueDetail Component - Authorization Display

**LAYER**
UNIT - Tests isolated IssueDetail component authorization

**DESCRIPTION**
Verify that IssueDetail component shows edit/delete based on ownership.

**GIVEN / PREREQUISITES**
- IssueDetail component is imported
- Mock issue and user data is configured

**WHEN / TEST_STEPS**
1. Render IssueDetail as reporter
2. Render IssueDetail as assignee
3. Render IssueDetail as other user
4. Verify action buttons visibility

**THEN / EXPECTED_RESULT**
- Reporter sees Edit and Delete buttons
- Assignee sees Edit button only
- Other users see no action buttons
- Comments are displayed for all users

**TRACE**
- SRS: FR-ISSUE-002, FR-ISSUE-003, FR-ISSUE-004, UI-ISSUE-002
- SDS: SDS-DES-FE-002
- CSS: CL-FE-ISSUE-003

---

#### STS-TC-UNIT-035

**TITLE**
IssueForm Component - Create and Edit Modes

**LAYER**
UNIT - Tests isolated IssueForm component modes

**DESCRIPTION**
Verify that IssueForm component works for both create and edit modes.

**GIVEN / PREREQUISITES**
- IssueForm component is imported
- Mock submit handler is configured

**WHEN / TEST_STEPS**
1. Render IssueForm in create mode
2. Render IssueForm in edit mode with existing issue
3. Submit with valid data
4. Submit with invalid data

**THEN / EXPECTED_RESULT**
- Create mode has empty fields
- Edit mode pre-fills with existing data
- Form validates required fields
- Submit handler receives correct data
- Validation errors are displayed

**TRACE**
- SRS: FR-ISSUE-001, FR-ISSUE-003
- SDS: SDS-DES-FE-002
- CSS: CL-FE-ISSUE-004

---

#### STS-TC-UNIT-036

**TITLE**
CommentList Component - Display and Add Comments

**LAYER**
UNIT - Tests isolated CommentList component rendering

**DESCRIPTION**
Verify that CommentList component correctly displays and adds comments.

**GIVEN / PREREQUISITES**
- CommentList component is imported
- Mock comment data and handler are configured

**WHEN / TEST_STEPS**
1. Render CommentList with comments
2. Render CommentList with empty array
3. Submit new comment
4. Verify comment order

**THEN / EXPECTED_RESULT**
- Comments are displayed in chronological order
- Each comment shows author and content
- Empty state shows appropriate message
- New comment is added to list
- Comment submit handler is called

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002, UI-ISSUE-002
- SDS: SDS-DES-FE-002
- CSS: CL-FE-ISSUE-005

---

### 3.8 Frontend Service Unit Tests

#### STS-TC-UNIT-037

**TITLE**
Auth Service - Login API Call

**LAYER**
UNIT - Tests isolated auth service login method

**DESCRIPTION**
Verify that auth service correctly calls login API endpoint.

**GIVEN / PREREQUISITES**
- Auth service is imported
- Mock API client is configured

**WHEN / TEST_STEPS**
1. Call authService.login() with credentials
2. Verify API call is made
3. Simulate successful response
4. Simulate error response

**THEN / EXPECTED_RESULT**
- API POST request is made to /auth/login
- Credentials are sent in request body
- Success returns user data
- Error throws appropriate exception
- withCredentials is enabled

**TRACE**
- SRS: FR-AUTH-002
- SDS: SDS-INT-FE-001
- CSS: FL-FE-004

---

#### STS-TC-UNIT-038

**TITLE**
Issue Service - Create Issue API Call

**LAYER**
UNIT - Tests isolated issue service create method

**DESCRIPTION**
Verify that issue service correctly calls create issue API endpoint.

**GIVEN / PREREQUISITES**
- Issue service is imported
- Mock API client is configured

**WHEN / TEST_STEPS**
1. Call issueService.create() with issue data
2. Verify API call is made
3. Simulate successful response
4. Simulate validation error

**THEN / EXPECTED_RESULT**
- API POST request is made to /issues
- Issue data is sent in request body
- Success returns created issue
- Validation error returns field errors
- Request includes credentials

**TRACE**
- SRS: FR-ISSUE-001
- SDS: SDS-INT-FE-001
- CSS: FL-FE-005

---

#### STS-TC-UNIT-039

**TITLE**
Comment Service - Create Comment API Call

**LAYER**
UNIT - Tests isolated comment service create method

**DESCRIPTION**
Verify that comment service correctly calls create comment API endpoint.

**GIVEN / PREREQUISITES**
- Comment service is imported
- Mock API client is configured

**WHEN / TEST_STEPS**
1. Call commentService.create() with issue ID and content
2. Verify API call is made
3. Simulate successful response
4. Simulate error for non-existent issue

**THEN / EXPECTED_RESULT**
- API POST request is made to /issues/{id}/comments
- Content is sent in request body
- Success returns created comment
- 404 error for non-existent issue
- Request includes credentials

**TRACE**
- SRS: FR-COMMENT-001
- SDS: SDS-INT-FE-001
- CSS: FL-FE-006

---

### 3.9 Custom Hook Unit Tests

#### STS-TC-UNIT-040

**TITLE**
useAuth Hook - Authentication State

**LAYER**
UNIT - Tests isolated useAuth hook behavior

**DESCRIPTION**
Verify that useAuth hook correctly exposes auth state and actions.

**GIVEN / PREREQUISITES**
- useAuth hook is imported
- Test wrapper with auth context is configured

**WHEN / TEST_STEPS**
1. Call useAuth in authenticated state
2. Call useAuth in unauthenticated state
3. Call login action
4. Call logout action

**THEN / EXPECTED_RESULT**
- Returns isAuthenticated boolean
- Returns user object or null
- Returns login function
- Returns logout function
- Actions update state correctly

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, FR-AUTH-004
- SDS: SDS-DES-FE-003
- CSS: FN-FE-HOOK-001

---

#### STS-TC-UNIT-041

**TITLE**
useIssues Hook - Issue State and Actions

**LAYER**
UNIT - Tests isolated useIssues hook behavior

**DESCRIPTION**
Verify that useIssues hook correctly exposes issue state and actions.

**GIVEN / PREREQUISITES**
- useIssues hook is imported
- Test wrapper with issue context is configured

**WHEN / TEST_STEPS**
1. Call useIssues hook
2. Verify returned state
3. Call fetchIssues action
4. Call setFilter action

**THEN / EXPECTED_RESULT**
- Returns issues array
- Returns loading state
- Returns error state
- Returns fetchIssues function
- Returns setFilter function
- Actions update state correctly

**TRACE**
- SRS: FR-ISSUE-001 to FR-ISSUE-007
- SDS: SDS-DES-FE-003
- CSS: FN-FE-HOOK-002

---

#### STS-TC-UNIT-042

**TITLE**
useComments Hook - Comment State and Actions

**LAYER**
UNIT - Tests isolated useComments hook behavior

**DESCRIPTION**
Verify that useComments hook correctly exposes comment state and actions.

**GIVEN / PREREQUISITES**
- useComments hook is imported
- Test wrapper with comment context is configured
- Issue ID is provided

**WHEN / TEST_STEPS**
1. Call useComments with issue ID
2. Verify returned state
3. Call fetchComments action
4. Call addComment action

**THEN / EXPECTED_RESULT**
- Returns comments array
- Returns loading state
- Returns fetchComments function
- Returns addComment function
- Comments are filtered by issue ID
- Actions update state correctly

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002
- SDS: SDS-DES-FE-003
- CSS: FN-FE-HOOK-003

---

### 3.10 Backend Model Unit Tests

#### STS-TC-UNIT-043

**TITLE**
User Model - Password Hashing

**LAYER**
UNIT - Tests isolated User model password hashing

**DESCRIPTION**
Verify that User model correctly hashes passwords on set.

**GIVEN / PREREQUISITES**
- User model is imported
- Mock password hasher is configured

**WHEN / TEST_STEPS**
1. Create User with plain password
2. Verify password is hashed
3. Call verify_password with correct password
4. Call verify_password with wrong password

**THEN / EXPECTED_RESULT**
- Password is automatically hashed on set
- Hash differs from original password
- verify_password returns true for correct password
- verify_password returns false for wrong password

**TRACE**
- SRS: FR-AUTH-001, NFR-SEC-001
- SDS: SDS-DES-DB-001, SDS-XCUT-SEC-001
- CSS: CL-BE-MODEL-001

---

#### STS-TC-UNIT-044

**TITLE**
Issue Model - Default Values

**LAYER**
UNIT - Tests isolated Issue model default values

**DESCRIPTION**
Verify that Issue model correctly sets default values.

**GIVEN / PREREQUISITES**
- Issue model is imported
- Database session is mocked

**WHEN / TEST_STEPS**
1. Create Issue with minimal data
2. Verify default status
3. Verify default priority
4. Verify timestamps are set

**THEN / EXPECTED_RESULT**
- Default status is "Open"
- Default priority is "Medium"
- created_at is set to current time
- updated_at is set to current time

**TRACE**
- SRS: FR-ISSUE-001, BR-ISSUE-003
- SDS: SDS-DES-DB-001
- CSS: CL-BE-MODEL-002

---

#### STS-TC-UNIT-045

**TITLE**
Comment Model - Issue Relationship

**LAYER**
UNIT - Tests isolated Comment model relationship

**DESCRIPTION**
Verify that Comment model correctly links to issue.

**GIVEN / PREREQUISITES**
- Comment model is imported
- Mock issue and user are configured

**WHEN / TEST_STEPS**
1. Create Comment with issue_id and author_id
2. Verify issue relationship
3. Verify author relationship
4. Verify cascade behavior

**THEN / EXPECTED_RESULT**
- Comment is linked to correct issue
- Comment is linked to correct author
- Relationship can be accessed
- Cascade is configured for issue deletion

**TRACE**
- SRS: FR-COMMENT-001, DATA-COMMENT-001
- SDS: SDS-DES-DB-001
- CSS: CL-BE-MODEL-003

---

#### STS-TC-UNIT-046

**TITLE**
Session Model - Expiration Validation

**LAYER**
UNIT - Tests isolated Session model expiration

**DESCRIPTION**
Verify that Session model correctly checks expiration.

**GIVEN / PREREQUISITES**
- Session model is imported
- Mock user is configured

**WHEN / TEST_STEPS**
1. Create Session with future expiration
2. Create Session with past expiration
3. Check is_valid property
4. Verify user relationship

**THEN / EXPECTED_RESULT**
- Future session returns valid
- Expired session returns invalid
- is_valid compares current time to expires_at
- Session is linked to correct user

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, NFR-SEC-002
- SDS: SDS-DES-DB-001, SDS-DES-BE-005
- CSS: CL-BE-MODEL-004

---

### 3.11 Backend Service Unit Tests

#### STS-TC-UNIT-047

**TITLE**
Base Service - Generic CRUD Operations

**LAYER**
UNIT - Tests isolated BaseService generic methods

**DESCRIPTION**
Verify that BaseService correctly implements generic CRUD operations.

**GIVEN / PREREQUISITES**
- BaseService class is imported
- Mock model and database session are configured

**WHEN / TEST_STEPS**
1. Call BaseService.get() with valid ID
2. Call BaseService.get() with invalid ID
3. Call BaseService.list() with filters
4. Call BaseService.delete() with valid ID

**THEN / EXPECTED_RESULT**
- get() returns entity for valid ID
- get() returns None for invalid ID
- list() applies query filters
- delete() removes entity
- All methods use database session

**TRACE**
- SRS: All CRUD FRs
- SDS: SDS-DES-BE-003
- CSS: CL-BE-SERVICE-001

---

#### STS-TC-UNIT-048

**TITLE**
Comment Service - List Comments

**LAYER**
UNIT - Tests isolated comment service list method with mocked database

**DESCRIPTION**
Verify that comment service correctly lists comments for an issue in chronological order.

**GIVEN / PREREQUISITES**
- CommentService class is imported
- Mock database session is configured
- Mock comments exist for issue

**WHEN / TEST_STEPS**
1. Call comment_service.list_comments() with issue_id
2. Verify query construction
3. Verify ordering

**THEN / EXPECTED_RESULT**
- Comments are filtered by issue_id
- Results are ordered by created_at ascending
- Query includes author relationship
- Pagination is applied correctly

**TRACE**
- SRS: FR-COMMENT-002
- SDS: SDS-DES-BE-003
- CSS: CL-BE-SERVICE-004

---

### 3.12 Database Dependency Unit Tests

#### STS-TC-UNIT-049

**TITLE**
get_db Dependency - Session Lifecycle

**LAYER**
UNIT - Tests isolated get_db dependency function

**DESCRIPTION**
Verify that get_db correctly manages database session lifecycle.

**GIVEN / PREREQUISITES**
- get_db function is imported
- Mock database engine is configured

**WHEN / TEST_STEPS**
1. Call get_db() in dependency context
2. Use returned session
3. Exit dependency context
4. Verify session cleanup

**THEN / EXPECTED_RESULT**
- Returns valid Session object
- Session is created from SessionLocal
- Session is closed after use
- Multiple calls get different sessions

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-BE-004, SDS-INT-DB-001
- CSS: FN-BE-DB-001

---

#### STS-TC-UNIT-050

**TITLE**
get_current_user Dependency - Session Validation

**LAYER**
UNIT - Tests isolated get_current_user dependency function

**DESCRIPTION**
Verify that get_current_user correctly validates session and returns user.

**GIVEN / PREREQUISITES**
- get_current_user function is imported
- Mock database session and session validation are configured

**WHEN / TEST_STEPS**
1. Call get_current_user() with valid session token
2. Call get_current_user() with expired token
3. Call get_current_user() with invalid token
4. Call get_current_user() without token

**THEN / EXPECTED_RESULT**
- Valid token returns associated user
- Expired token raises UnauthorizedException
- Invalid token raises UnauthorizedException
- Missing token raises UnauthorizedException

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002, NFR-SEC-003
- SDS: SDS-DES-BE-005
- CSS: FN-BE-CORE-001

---

### 3.13 User Management Unit Tests

#### STS-TC-UNIT-051

**TITLE**
User Model - Email Validation

**LAYER**
UNIT - Tests isolated user email validation logic

**DESCRIPTION**
Verify that user email validation correctly enforces email format and uniqueness constraints.

**GIVEN / PREREQUISITES**
- User model is imported
- Test email strings with various formats
- Mock database session is configured

**WHEN / TEST_STEPS**
1. Validate a valid email format
2. Validate an invalid email format (missing @)
3. Validate an invalid email format (missing domain)
4. Validate duplicate email (existing in database)
5. Validate empty/optional email field

**THEN / EXPECTED_RESULT**
- Valid email format passes validation
- Invalid email format returns validation error
- Duplicate email returns uniqueness violation
- Empty email is accepted (optional field)
- Email uniqueness check queries database

**TRACE**
- SRS: FR-USER-001, BR-USER-001
- SDS: SDS-DES-APP-005, SDS-XCUT-VAL-001

---

#### STS-TC-UNIT-052

**TITLE**
User Model - Account Status Validation

**LAYER**
UNIT - Tests isolated user account status validation logic

**DESCRIPTION**
Verify that user account status validation correctly enforces valid status values (active/inactive) and handles transitions.

**GIVEN / PREREQUISITES**
- User model is imported
- Mock database session is configured

**WHEN / TEST_STEPS**
1. Create user with default status
2. Validate "active" status
3. Validate "inactive" status
4. Validate invalid status value
5. Test status transition from active to inactive
6. Test status transition from inactive to active

**THEN / EXPECTED_RESULT**
- Default status is "active"
- "active" and "inactive" are valid statuses
- Invalid status returns validation error
- Status transitions update database correctly
- Status field is required

**TRACE**
- SRS: FR-USER-005, BR-USER-001
- SDS: SDS-DES-APP-005, SDS-XCUT-VAL-001

---

#### STS-TC-UNIT-053

**TITLE**
User Service - Create User with Validation

**LAYER**
UNIT - Tests isolated user service create method with mocked database

**DESCRIPTION**
Verify that user service correctly creates users with validation, password hashing, and business rule enforcement.

**GIVEN / PREREQUISITES**
- UserService class is imported
- Mock database session is configured
- UserCreate schema data is provided

**WHEN / TEST_STEPS**
1. Call user_service.create_user() with valid data
2. Call create_user() with duplicate username
3. Call create_user() with invalid email format
4. Call create_user() with short password
5. Verify password hashing is called
6. Verify default status is set

**THEN / EXPECTED_RESULT**
- Valid user is created with hashed password
- Duplicate username returns validation error
- Invalid email returns format error
- Short password returns length validation error
- Password is hashed before storage
- Default status "active" is set
- Database commit is called

**TRACE**
- SRS: FR-USER-001, BR-USER-001, BR-USER-002
- SDS: SDS-DES-APP-005, SDS-XCUT-SEC-001

---

#### STS-TC-UNIT-054

**TITLE**
User Service - Update User Profile

**LAYER**
UNIT - Tests isolated user service update profile method with mocked database

**DESCRIPTION**
Verify that user service correctly handles profile updates with authorization checks and business rule validation.

**GIVEN / PREREQUISITES**
- UserService class is imported
- Mock database session is configured
- Mock authorization manager is configured
- User profile update data is provided

**WHEN / TEST_STEPS**
1. Call user_service.update_profile() as self-user with valid data
2. Call update_profile() with duplicate username (different user)
3. Call update_profile() with duplicate email
4. Call update_profile() without authorization (different user)
5. Verify business rules are enforced

**THEN / EXPECTED_RESULT**
- Self-user update succeeds with valid data
- Duplicate username returns uniqueness violation
- Duplicate email returns uniqueness violation
- Unauthorized update returns permission error
- Authorization manager is called for permission check
- Database transaction is committed on success

**TRACE**
- SRS: FR-USER-004, FR-USER-005, BR-USER-001, BR-USER-002
- SDS: SDS-DES-APP-005, SDS-DES-APP-006

---

#### STS-TC-UNIT-055

**TITLE**
User Service - Change Password

**LAYER**
UNIT - Tests isolated user service change password method with mocked database

**DESCRIPTION**
Verify that user service correctly handles password changes with current password verification and authorization checks.

**GIVEN / PREREQUISITES**
- UserService class is imported
- Mock database session is configured
- Mock password verification is configured
- User exists with known password

**WHEN / TEST_STEPS**
1. Call user_service.change_password() with correct current password
2. Call change_password() with wrong current password
3. Call change_password() with invalid new password (too short)
4. Call change_password() without authorization
5. Verify password hashing is called

**THEN / EXPECTED_RESULT**
- Correct current password updates to new password
- Wrong current password returns verification error
- Short new password returns validation error
- Unauthorized change returns permission error
- New password is hashed before storage
- Password verification function is called

**TRACE**
- SRS: FR-USER-005, BR-USER-001
- SDS: SDS-DES-APP-005, SDS-XCUT-SEC-001

---

#### STS-TC-UNIT-056

**TITLE**
Authorization Manager - Check Permission

**LAYER**
UNIT - Tests isolated authorization manager permission check

**DESCRIPTION**
Verify that authorization manager correctly evaluates user permissions for operations based on roles and resource ownership.

**GIVEN / PREREQUISITES**
- AuthorizationManager class is imported
- Mock user repository is configured
- Mock user and resource data are available

**WHEN / TEST_STEPS**
1. Call check_permission() for admin user
2. Call check_permission() for self-user operation
3. Call check_permission() for other-user operation
4. Call check_permission() with inactive account
5. Call check_permission() with invalid session

**THEN / EXPECTED_RESULT**
- Admin user returns permission granted
- Self-user returns permission granted for own resources
- Other-user returns permission denied
- Inactive account returns permission denied
- Invalid session returns permission denied
- Account status is verified independently

**TRACE**
- SRS: FR-AUTH-003, FR-USER-004, NFR-SEC-003
- SDS: SDS-DES-APP-006, SDS-XCUT-SEC-001

---

#### STS-TC-UNIT-057

**TITLE**
Authorization Manager - Verify Resource Ownership

**LAYER**
UNIT - Tests isolated authorization manager ownership verification

**DESCRIPTION**
Verify that authorization manager correctly validates resource ownership for protected operations.

**GIVEN / PREREQUISITES**
- AuthorizationManager class is imported
- Mock resource repository is configured
- Mock user data is available

**WHEN / TEST_STEPS**
1. Call verify_ownership() for resource owned by user
2. Call verify_ownership() for resource owned by different user
3. Call verify_ownership() for non-existent resource
4. Call verify_ownership() for admin user override
5. Verify ownership check logic

**THEN / EXPECTED_RESULT**
- Owned resource returns ownership verified
- Different user resource returns ownership denied
- Non-existent resource returns not found
- Admin user bypasses ownership check
- Resource ID is compared to user ID
- Ownership logic is consistent across resources

**TRACE**
- SRS: FR-USER-004, FR-USER-006, NFR-SEC-003
- SDS: SDS-DES-APP-006, SDS-XCUT-SEC-001

---

#### STS-TC-UNIT-058

**TITLE**
User Service - List Users with Filtering

**LAYER**
UNIT - Tests isolated user service list method with mocked database

**DESCRIPTION**
Verify that user service correctly lists users with filtering, pagination, and admin authorization checks.

**GIVEN / PREREQUISITES**
- UserService class is imported
- Mock database session is configured
- Mock authorization manager is configured
- Multiple users exist in database

**WHEN / TEST_STEPS**
1. Call user_service.list_users() as admin without filters
2. Call list_users() with status filter "active"
3. Call list_users() with status filter "inactive"
4. Call list_users() with search term matching username
5. Call list_users() as non-admin user
6. Call list_users() with pagination parameters

**THEN / EXPECTED_RESULT**
- Admin can list all users without filters
- Status filter returns only matching users
- Search filter performs case-insensitive username matching
- Non-admin user receives permission denied error
- Pagination parameters correctly limit results
- Authorization manager is called for permission check
- Query excludes password field from results

**TRACE**
- SRS: FR-USER-006, FR-USER-007, NFR-SEC-003
- SDS: SDS-DES-APP-005, SDS-DES-APP-006

---

#### STS-TC-UNIT-059

**TITLE**
User Service - Update User Status

**LAYER**
UNIT - Tests isolated user service status update method with mocked database

**DESCRIPTION**
Verify that user service correctly handles account status updates with authorization checks and business rule validation.

**GIVEN / PREREQUISITES**
- UserService class is imported
- Mock database session is configured
- Mock authorization manager is configured
- User exists with known status

**WHEN / TEST_STEPS**
1. Call user_service.update_status() as admin with valid status
2. Call update_status() with invalid status value
3. Call update_status() without authorization (non-admin)
4. Call update_status() for non-existent user
5. Verify status transition validation

**THEN / EXPECTED_RESULT**
- Admin can update user status successfully
- Invalid status returns validation error
- Non-admin receives permission denied error
- Non-existent user returns not found error
- Status transitions follow business rules (active ↔ inactive)
- Database transaction is committed on success
- Authorization manager is called for permission check

**TRACE**
- SRS: FR-USER-007, BR-USER-003, NFR-SEC-003
- SDS: SDS-DES-APP-005, SDS-DES-APP-006

---

#### STS-TC-UNIT-060

**TITLE**
User Service - Delete User Account (Soft Delete)

**LAYER**
UNIT - Tests isolated user service delete method with mocked database

**DESCRIPTION**
Verify that user service correctly handles account deletion with soft delete, authorization checks, and data integrity preservation.

**GIVEN / PREREQUISITES**
- UserService class is imported
- Mock database session is configured
- Mock authorization manager is configured
- User exists with associated data (issues, comments)

**WHEN / TEST_STEPS**
1. Call user_service.delete_user() as admin for valid user
2. Call delete_user() without authorization (non-admin)
3. Call delete_user() for non-existent user
4. Verify soft delete is performed (not hard delete)
5. Verify associated data is preserved

**THEN / EXPECTED_RESULT**
- Admin can delete user successfully with soft delete
- User status is set to "deleted" (or similar)
- Non-admin receives permission denied error
- Non-existent user returns not found error
- User record remains in database (soft delete)
- Associated issues and comments are preserved
- Database transaction is committed on success
- Authorization manager is called for permission check

**TRACE**
- SRS: FR-USER-007, BR-USER-003, NFR-SEC-003
- SDS: SDS-DES-APP-005, SDS-FLW-004

---

#### STS-TC-UNIT-061

**TITLE**
Authorization Service - Verify Account Status

**LAYER**
UNIT - Tests isolated authorization service account status verification

**DESCRIPTION**
Verify that authorization service correctly validates account status independently from authentication checks.

**GIVEN / PREREQUISITES**
- AuthorizationService class is imported
- Mock user repository is configured
- Users exist with various statuses (active, inactive, deleted)

**WHEN / TEST_STEPS**
1. Call verify_account_status() for active user
2. Call verify_account_status() for inactive user
3. Call verify_account_status() for deleted user
4. Call verify_account_status() for non-existent user
5. Verify status check is independent from authentication

**THEN / EXPECTED_RESULT**
- Active user returns status valid
- Inactive user returns permission denied
- Deleted user returns permission denied
- Non-existent user returns not found
- Status check is performed separately from session validation
- Account status validation is called for all protected operations

**TRACE**
- SRS: FR-AUTH-003, FR-USER-005, NFR-SEC-003
- SDS: SDS-DES-APP-006, SDS-ERR-AUTH-001

---

#### STS-TC-UNIT-062

**TITLE**
Authorization Service - Check Permission for User Operations

**LAYER**
UNIT - Tests isolated authorization service permission check for user management

**DESCRIPTION**
Verify that authorization service correctly evaluates permissions for user profile operations based on ownership and admin role.

**GIVEN / PREREQUISITES**
- AuthorizationService class is imported
- Mock user repository is configured
- Mock users with different roles (admin, regular user)

**WHEN / TEST_STEPS**
1. Call check_permission() for admin viewing any user profile
2. Call check_permission() for user viewing own profile
3. Call check_permission() for user viewing another user's profile
4. Call check_permission() for user updating own profile
5. Call check_permission() for user updating another user's profile
6. Call check_permission() for user deleting account

**THEN / EXPECTED_RESULT**
- Admin can view any user profile
- User can view own profile
- User cannot view another user's profile (permission denied)
- User can update own profile
- User cannot update another user's profile (permission denied)
- User can delete own account (with confirmation)
- Permission checks follow CAS-INT-API-03 contract

**TRACE**
- SRS: FR-USER-004, FR-USER-005, FR-USER-007, NFR-SEC-003
- SDS: SDS-DES-APP-006, CAS-INT-API-003

---

#### STS-TC-UNIT-063

**TITLE**
Frontend - UserProfilePage Component Rendering

**LAYER**
UNIT - Tests isolated UserProfilePage component rendering with mocked data

**DESCRIPTION**
Verify that UserProfilePage component correctly displays user profile information and handles loading/error states.

**GIVEN / PREREQUISITES**
- UserProfilePage component is imported
- Mock user service is configured
- Mock authentication context is configured

**WHEN / TEST_STEPS**
1. Render UserProfilePage for self-user with valid data
2. Render UserProfilePage for another user (admin view)
3. Render UserProfilePage with loading state
4. Render UserProfilePage with error state
5. Verify profile information display
6. Verify action buttons visibility based on ownership

**THEN / EXPECTED_RESULT**
- Component displays user profile information (username, email, created date)
- Self-user sees Edit Profile and Change Password buttons
- Admin sees all user information when viewing other users
- Loading state shows loading indicator
- Error state shows error message
- Action buttons are conditionally rendered based on ownership
- Component follows CL-FE-USER-001 responsibilities

**TRACE**
- SRS: FR-USER-004, FR-USER-005, UI-USER-001
- SDS: SDS-DES-APP-005, CSS: CL-FE-USER-001

---

#### STS-TC-UNIT-064

**TITLE**
Frontend - UserListPage Component Rendering

**LAYER**
UNIT - Tests isolated UserListPage component rendering with mocked data

**DESCRIPTION**
Verify that UserListPage component correctly displays user list with filtering and pagination for admin users.

**GIVEN / PREREQUISITES**
- UserListPage component is imported
- Mock user service is configured
- Mock authentication context with admin user

**WHEN / TEST_STEPS**
1. Render UserListPage with list of users
2. Render UserListPage with empty user list
3. Render UserListPage with loading state
4. Render UserListPage with error state
5. Apply status filter (active/inactive)
6. Search for user by username
7. Navigate pagination

**THEN / EXPECTED_RESULT**
- Component displays list of users in table or card format
- Each user shows username, email, status, created date
- Admin can see action buttons (Edit, Delete, Change Status)
- Empty state shows appropriate message
- Loading state shows loading indicator
- Error state shows error message
- Status filter correctly filters user list
- Search correctly filters by username
- Pagination controls work correctly
- Component follows CL-FE-USER-002 responsibilities

**TRACE**
- SRS: FR-USER-006, FR-USER-007, UI-USER-002
- SDS: SDS-DES-APP-005, CSS: CL-FE-USER-002

---

#### STS-TC-UNIT-065

**TITLE**
Frontend - UserForm Component Validation and Submission

**LAYER**
UNIT - Tests isolated UserForm component validation and submission with mocked services

**DESCRIPTION**
Verify that UserForm component correctly validates user input and submits user creation/update requests.

**GIVEN / PREREQUISITES**
- UserForm component is imported
- Mock user service is configured
- Mock submit handler is configured

**WHEN / TEST_STEPS**
1. Render UserForm in create mode
2. Render UserForm in edit mode with existing user data
3. Submit with valid data
4. Submit with invalid email format
5. Submit with mismatched passwords (create mode)
6. Submit with short password
7. Verify form validation and error display
8. Verify submission handler is called

**THEN / EXPECTED_RESULT**
- Create mode has empty fields
- Edit mode pre-fills with existing user data
- Valid data submits successfully
- Invalid email shows format error
- Mismatched passwords show confirmation error
- Short password shows minimum length error
- Validation errors are displayed inline
- Submit handler is called with correct data on success
- Form follows CL-FE-USER-003 responsibilities

**TRACE**
- SRS: FR-USER-001, FR-USER-004, BR-USER-001, BR-USER-002
- SDS: SDS-DES-APP-005, CSS: CL-FE-USER-003

---

#### STS-TC-UNIT-066

**TITLE**
Frontend - ChangePasswordForm Component Validation and Submission

**LAYER**
UNIT - Tests isolated ChangePasswordForm component validation and submission with mocked services

**DESCRIPTION**
Verify that ChangePasswordForm component correctly validates password input and submits password change requests.

**GIVEN / PREREQUISITES**
- ChangePasswordForm component is imported
- Mock user service is configured
- Mock submit handler is configured

**WHEN / TEST_STEPS**
1. Render ChangePasswordForm
2. Submit with valid current password and matching new passwords
3. Submit with incorrect current password
4. Submit with mismatched new password and confirmation
5. Submit with short new password
6. Verify form validation and error display
7. Verify success callback is called

**THEN / EXPECTED_RESULT**
- Form has fields for current password, new password, confirm password
- Valid submission calls submit handler with password data
- Incorrect current password shows verification error
- Mismatched passwords show confirmation error
- Short new password shows minimum length error
- Success callback is called on successful password change
- Form follows CL-FE-USER-004 responsibilities

**TRACE**
- SRS: FR-USER-005, BR-USER-001
- SDS: SDS-DES-APP-005, CSS: CL-FE-USER-004

---

#### STS-TC-UNIT-067

**TITLE**
Frontend - UserAdminPanel Component Authorization and Actions

**LAYER**
UNIT - Tests isolated UserAdminPanel component authorization and action handling with mocked services

**DESCRIPTION**
Verify that UserAdminPanel component correctly displays admin controls and handles user management actions.

**GIVEN / PREREQUISITES**
- UserAdminPanel component is imported
- Mock user service is configured
- Mock authentication context with admin user

**WHEN / TEST_STEPS**
1. Render UserAdminPanel for admin user
2. Attempt to render UserAdminPanel for non-admin user
3. Click "Create User" button
4. Click "Edit User" button for existing user
5. Click "Change Status" button
6. Click "Delete User" button
7. Verify confirmation dialogs

**THEN / EXPECTED_RESULT**
- Admin user can see UserAdminPanel with all controls
- Non-admin user is redirected or sees access denied
- "Create User" button opens UserForm in create mode
- "Edit User" button opens UserForm in edit mode with user data
- "Change Status" button opens status change dialog
- "Delete User" button shows confirmation dialog before deletion
- All actions call appropriate service methods
- Component follows CL-FE-USER-005 responsibilities

**TRACE**
- SRS: FR-USER-006, FR-USER-007, NFR-SEC-003
- SDS: SDS-DES-APP-005, CSS: CL-FE-USER-005

---

#### STS-TC-UNIT-068

**TITLE**
Frontend - useUsers Hook State and Actions

**LAYER**
UNIT - Tests isolated useUsers hook behavior with mocked services

**DESCRIPTION**
Verify that useUsers hook correctly exposes user state and management actions.

**GIVEN / PREREQUISITES**
- useUsers hook is imported
- Test wrapper with user context is configured
- Mock user service is configured

**WHEN / TEST_STEPS**
1. Call useUsers hook
2. Verify returned state (users, loading, error)
3. Call fetchUsers() action
4. Call createUser() action
5. Call updateUser() action
6. Call deleteUser() action
7. Call updateStatus() action
8. Apply filters and pagination

**THEN / EXPECTED_RESULT**
- Returns users array
- Returns loading state
- Returns error state
- Returns fetchUsers function
- Returns createUser function
- Returns updateUser function
- Returns deleteUser function
- Returns updateStatus function
- Actions correctly update state
- Actions call appropriate user service methods
- Hook follows FN-FE-HOOK-004 responsibilities

**TRACE**
- SRS: FR-USER-001, FR-USER-004, FR-USER-006, FR-USER-007
- SDS: SDS-DES-APP-005, CSS: FN-FE-HOOK-004

---

#### STS-TC-UNIT-069

**TITLE**
Frontend - User Service API Calls

**LAYER**
UNIT - Tests isolated frontend user service API methods with mocked backend

**DESCRIPTION**
Verify that frontend user service correctly calls backend API endpoints for user management operations.

**GIVEN / PREREQUISITES**
- Frontend user service is imported
- Mock API client is configured
- Mock authentication context is configured

**WHEN / TEST_STEPS**
1. Call getUserProfile() with user ID
2. Call updateUserProfile() with user ID and update data
3. Call changePassword() with password data
4. Call listUsers() with filters (admin only)
5. Call deleteUserAccount() with user ID
6. Simulate successful responses
7. Simulate error responses

**THEN / EXPECTED_RESULT**
- getUserProfile() makes GET request to /api/users/{id}
- updateUserProfile() makes PUT request to /api/users/{id}
- changePassword() makes POST request to /api/users/{id}/password
- listUsers() makes GET request to /api/users with query params
- deleteUserAccount() makes DELETE request to /api/users/{id}
- All requests include authentication credentials
- Successful responses return parsed data
- Error responses throw appropriate exceptions
- Service follows FN-FE-SERVICE-001 to FN-FE-SERVICE-005 responsibilities

**TRACE**
- SRS: FR-USER-004, FR-USER-005, FR-USER-006, FR-USER-007, API-USER-001
- SDS: SDS-INT-FE-001, CSS: FN-FE-SERVICE-001 to FN-FE-SERVICE-005

---

#### STS-TC-UNIT-070

**TITLE**
Frontend - ProtectedRoute Authorization Component

**LAYER**
UNIT - Tests isolated ProtectedRoute component authorization behavior

**DESCRIPTION**
Verify that ProtectedRoute component correctly controls access to protected routes based on authentication and authorization.

**GIVEN / PREREQUISITES**
- ProtectedRoute component is imported
- Mock authentication context is configured
- Mock authorization service is configured

**WHEN / TEST_STEPS**
1. Render ProtectedRoute with authenticated user
2. Render ProtectedRoute with unauthenticated user
3. Render ProtectedRoute with authorized user (admin)
4. Render ProtectedRoute with unauthorized user (non-admin)
5. Render ProtectedRoute with permission check
6. Verify redirection behavior

**THEN / EXPECTED_RESULT**
- Authenticated user can access protected route
- Unauthenticated user is redirected to login
- Authorized user can access route
- Unauthorized user sees access denied or redirect
- Permission check correctly evaluates user permissions
- Component follows CL-FE-AUTHZ-001 responsibilities

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-003
- SDS: SDS-DES-APP-006, CSS: CL-FE-AUTHZ-001

---

#### STS-TC-UNIT-071

**TITLE**
Backend - User Profile API Endpoint

**LAYER**
UNIT - Tests isolated get_user_profile API endpoint function with mocked dependencies

**DESCRIPTION**
Verify that get_user_profile endpoint correctly retrieves and returns user profile data with authorization checks.

**GIVEN / PREREQUISITES**
- get_user_profile function is imported
- Mock database session is configured
- Mock authentication dependency is configured
- Mock authorization manager is configured
- User exists with known ID

**WHEN / TEST_STEPS**
1. GET /api/users/{id} as self-user with valid session
2. GET /api/users/{id} as admin user
3. GET /api/users/{id} as other unauthorized user
4. GET /api/users/{id} without authentication
5. GET /api/users/{non_existent_id}
6. Verify response structure

**THEN / EXPECTED_RESULT**
- Self-user request returns 200 with own profile data
- Admin request returns 200 with requested user profile
- Unauthorized user request returns 403 Forbidden
- Unauthenticated request returns 401 Unauthorized
- Non-existent user returns 404 Not Found
- Response excludes password field
- Authorization manager is called for permission check
- Function follows FN-BE-API-010 responsibilities

**TRACE**
- SRS: FR-USER-004, NFR-SEC-003, API-USER-001
- SDS: SDS-INT-API-001, SDS-DES-APP-005, CSS: FN-BE-API-010

---

#### STS-TC-UNIT-072

**TITLE**
Backend - Update User Profile API Endpoint

**LAYER**
UNIT - Tests isolated update_user_profile API endpoint function with mocked dependencies

**DESCRIPTION**
Verify that update_user_profile endpoint correctly handles profile update requests with validation and authorization.

**GIVEN / PREREQUISITES**
- update_user_profile function is imported
- Mock database session is configured
- Mock authentication dependency is configured
- Mock authorization manager is configured
- User exists with known ID

**WHEN / TEST_STEPS**
1. PUT /api/users/{id} as self-user with valid data
2. PUT /api/users/{id} as admin with valid data
3. PUT /api/users/{id} with duplicate username
4. PUT /api/users/{id} with duplicate email
5. PUT /api/users/{id} with invalid email format
6. PUT /api/users/{id} as unauthorized user

**THEN / EXPECTED_RESULT**
- Self-user valid update returns 200 with updated profile
- Admin valid update returns 200 with updated profile
- Duplicate username returns 409 Conflict
- Duplicate email returns 409 Conflict
- Invalid email returns 400 Bad Request with validation errors
- Unauthorized user returns 403 Forbidden
- Database transaction is committed on success
- Authorization manager is called for permission check
- Function follows FN-BE-API-011 responsibilities

**TRACE**
- SRS: FR-USER-004, BR-USER-001, BR-USER-002, NFR-SEC-003, API-USER-001
- SDS: SDS-INT-API-001, SDS-DES-APP-005, CSS: FN-BE-API-011

---

#### STS-TC-UNIT-073

**TITLE**
Backend - Change Password API Endpoint

**LAYER**
UNIT - Tests isolated change_password API endpoint function with mocked dependencies

**DESCRIPTION**
Verify that change_password endpoint correctly handles password change requests with current password verification.

**GIVEN / PREREQUISITES**
- change_password function is imported
- Mock database session is configured
- Mock authentication dependency is configured
- Mock password verification is configured
- User exists with known password

**WHEN / TEST_STEPS**
1. POST /api/users/{id}/password with correct current password
2. POST /api/users/{id}/password with incorrect current password
3. POST /api/users/{id}/password with short new password
4. POST /api/users/{id}/password as unauthorized user
5. Verify password hashing is called

**THEN / EXPECTED_RESULT**
- Correct current password returns 200 with success message
- Incorrect current password returns 400 with verification error
- Short new password returns 400 with validation error
- Unauthorized user returns 403 Forbidden
- New password is hashed before storage
- Database transaction is committed on success
- Password verification function is called
- Function follows FN-BE-API-012 responsibilities

**TRACE**
- SRS: FR-USER-005, BR-USER-001, NFR-SEC-001, NFR-SEC-003, API-USER-001
- SDS: SDS-INT-API-001, SDS-DES-APP-005, SDS-XCUT-SEC-001, CSS: FN-BE-API-012

---

#### STS-TC-UNIT-074

**TITLE**
Backend - List Users API Endpoint

**LAYER**
UNIT - Tests isolated list_users API endpoint function with mocked dependencies

**DESCRIPTION**
Verify that list_users endpoint correctly handles user listing requests with filtering, pagination, and admin authorization.

**GIVEN / PREREQUISITES**
- list_users function is imported
- Mock database session is configured
- Mock authentication dependency is configured
- Mock authorization manager is configured
- Multiple users exist in database

**WHEN / TEST_STEPS**
1. GET /api/users as admin without filters
2. GET /api/users with status="active" filter
3. GET /api/users with status="inactive" filter
4. GET /api/users with search term
5. GET /api/users with pagination parameters
6. GET /api/users as non-admin user

**THEN / EXPECTED_RESULT**
- Admin without filters returns 200 with paginated user list
- Status filter returns only matching users
- Search filter performs case-insensitive matching
- Pagination parameters correctly limit and offset results
- Non-admin user returns 403 Forbidden
- Response excludes password field
- Authorization manager is called for permission check
- Function follows FN-BE-API-013 responsibilities

**TRACE**
- SRS: FR-USER-006, FR-USER-007, NFR-SEC-003, API-USER-001
- SDS: SDS-INT-API-001, SDS-DES-APP-005, CSS: FN-BE-API-013

---

#### STS-TC-UNIT-075

**TITLE**
Backend - Update User Status API Endpoint

**LAYER**
UNIT - Tests isolated update_user_status API endpoint function with mocked dependencies

**DESCRIPTION**
Verify that update_user_status endpoint correctly handles status update requests with validation and admin authorization.

**GIVEN / PREREQUISITES**
- update_user_status function is imported
- Mock database session is configured
- Mock authentication dependency is configured
- Mock authorization manager is configured
- User exists with known status

**WHEN / TEST_STEPS**
1. PATCH /api/users/{id}/status as admin with valid status
2. PATCH /api/users/{id}/status with invalid status value
3. PATCH /api/users/{id}/status for non-existent user
4. PATCH /api/users/{id}/status as non-admin user
5. Verify status transition validation

**THEN / EXPECTED_RESULT**
- Valid status returns 200 with updated user
- Invalid status returns 400 with validation error
- Non-existent user returns 404 Not Found
- Non-admin user returns 403 Forbidden
- Status transitions follow business rules
- Database transaction is committed on success
- Authorization manager is called for permission check
- Function follows FN-BE-API-014 responsibilities

**TRACE**
- SRS: FR-USER-007, BR-USER-003, NFR-SEC-003, API-USER-001
- SDS: SDS-INT-API-001, SDS-DES-APP-005, CSS: FN-BE-API-014

---

#### STS-TC-UNIT-076

**TITLE**
Backend - Delete User API Endpoint

**LAYER**
UNIT - Tests isolated delete_user API endpoint function with mocked dependencies

**DESCRIPTION**
Verify that delete_user endpoint correctly handles user deletion requests with soft delete and admin authorization.

**GIVEN / PREREQUISITES**
- delete_user function is imported
- Mock database session is configured
- Mock authentication dependency is configured
- Mock authorization manager is configured
- User exists with associated data

**WHEN / TEST_STEPS**
1. DELETE /api/users/{id} as admin for valid user
2. DELETE /api/users/{id} for non-existent user
3. DELETE /api/users/{id} as non-admin user
4. Verify soft delete is performed
5. Verify associated data preservation

**THEN / EXPECTED_RESULT**
- Valid user returns 200 with success message
- User status is set to "deleted" (soft delete)
- User record remains in database
- Associated issues and comments are preserved
- Non-existent user returns 404 Not Found
- Non-admin user returns 403 Forbidden
- Database transaction is committed on success
- Authorization manager is called for permission check
- Function follows FN-BE-API-015 responsibilities

**TRACE**
- SRS: FR-USER-007, BR-USER-003, NFR-SEC-003, API-USER-001
- SDS: SDS-INT-API-001, SDS-DES-APP-005, SDS-FLW-004, CSS: FN-BE-API-015

---

---

## 4. Test Specifications - Integration Test Suite

> Integration tests verify component interactions and data flow.
> Real dependencies are used within application boundary.
> Tests execute at medium speed (seconds).

### 4.1 Authentication Integration Tests

#### STS-TC-INT-001

**TITLE**
User Registration End-to-End Flow

**LAYER**
INTEGRATION - Tests registration API endpoint to database flow

**DESCRIPTION**
Verify that user registration correctly creates a user record with hashed password and returns user data.

**GIVEN / PREREQUISITES**
- Test database is empty
- API server is running
- Registration endpoint is accessible

**WHEN / TEST_STEPS**
1. POST /api/auth/register with {username, password}
2. Query database for created user
3. Attempt to register same username again

**THEN / EXPECTED_RESULT**
- API returns 201 status with user object (excluding password)
- Database contains user record with provided username
- Password in database is hashed (not plaintext)
- Duplicate registration returns 409 Conflict

**TRACE**
- SRS: FR-AUTH-001, BR-AUTH-001, BR-AUTH-002
- SDS: SDS-DES-BE-002, SDS-DES-BE-005, SDS-XCUT-SEC-001

---

#### STS-TC-INT-002

**TITLE**
User Login and Session Creation

**LAYER**
INTEGRATION - Tests login API endpoint to session database flow

**DESCRIPTION**
Verify that user login correctly validates credentials and creates a session record.

**GIVEN / PREREQUISITES**
- Test database contains user with known credentials
- API server is running
- Login endpoint is accessible

**WHEN / TEST_STEPS**
1. POST /api/auth/login with correct username and password
2. Check response for session cookie
3. Query sessions table for new session
4. POST /api/auth/login with wrong password

**THEN / EXPECTED_RESULT**
- Correct credentials return 200 with user object
- Response includes Set-Cookie header with session token
- Database contains session record with user_id and expires_at
- Wrong password returns 401 Unauthorized
- No session is created for failed login

**TRACE**
- SRS: FR-AUTH-002, NFR-SEC-001, NFR-SEC-002
- SDS: SDS-DES-BE-002, SDS-DES-BE-005, SDS-XCUT-SEC-001

---

#### STS-TC-INT-003

**TITLE**
Session Validation on Protected Endpoint

**LAYER**
INTEGRATION - Tests session middleware to database validation flow

**DESCRIPTION**
Verify that session validation middleware correctly validates sessions and authorizes requests.

**GIVEN / PREREQUISITES**
- Test database contains active session for user
- API server is running
- Protected endpoint requires authentication

**WHEN / TEST_STEPS**
1. GET /api/auth/me with valid session cookie
2. GET /api/auth/me with expired session cookie
3. GET /api/auth/me with invalid session cookie
4. GET /api/auth/me without session cookie

**THEN / EXPECTED_RESULT**
- Valid session returns 200 with current user data
- Expired session returns 401 Unauthorized
- Invalid session returns 401 Unauthorized
- No session cookie returns 401 Unauthorized

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002, NFR-SEC-003
- SDS: SDS-DES-BE-002, SDS-DES-BE-005

---

#### STS-TC-INT-004

**TITLE**
User Logout and Session Termination

**LAYER**
INTEGRATION - Tests logout API endpoint to session database flow

**DESCRIPTION**
Verify that user logout correctly terminates the session and clears the session cookie.

**GIVEN / PREREQUISITES**
- Test database contains active session for user
- API server is running
- Session cookie is available

**WHEN / TEST_STEPS**
1. POST /api/auth/logout with valid session cookie
2. Check response for cookie clearing
3. Query sessions table for terminated session
4. Attempt to use terminated session for protected request

**THEN / EXPECTED_RESULT**
- Logout returns 200 with success message
- Response includes Set-Cookie header clearing session
- Database session is deleted or marked invalid
- Terminated session cannot access protected endpoints

**TRACE**
- SRS: FR-AUTH-004, NFR-SEC-002
- SDS: SDS-DES-BE-002, SDS-DES-BE-005

---

### 4.2 Issue Management Integration Tests

#### STS-TC-INT-005

**TITLE**
Create Issue with Authorization

**LAYER**
INTEGRATION - Tests create issue API endpoint with authorization

**DESCRIPTION**
Verify that issue creation correctly validates authentication and creates issue with reporter set to current user.

**GIVEN / PREREQUISITES**
- Test database contains authenticated user
- API server is running
- Valid session cookie is available

**WHEN / TEST_STEPS**
1. POST /api/issues with issue data and valid session
2. Query issues table for created issue
3. POST /api/issues without session cookie
4. POST /api/issues with invalid session

**THEN / EXPECTED_RESULT**
- Valid session returns 201 with issue object
- Issue is created in database with correct field values
- reporter_id is set to authenticated user's ID
- Default status is "Open", default priority is "Medium"
- Requests without/invalid session return 401

**TRACE**
- SRS: FR-ISSUE-001, NFR-SEC-003
- SDS: SDS-DES-BE-002, SDS-DES-BE-003

---

#### STS-TC-INT-006

**TITLE**
List Issues with Filtering

**LAYER**
INTEGRATION - Tests list issues API endpoint with filter parameters

**DESCRIPTION**
Verify that issue listing correctly applies status and search filters and returns paginated results.

**GIVEN / PREREQUISITES**
- Test database contains multiple issues with various statuses and titles
- API server is running
- Valid session cookie is available

**WHEN / TEST_STEPS**
1. GET /api/issues without filters
2. GET /api/issues with status="Open"
3. GET /api/issues with search="bug"
4. GET /api/issues with status="Open" and search="bug"
5. GET /api/issues with limit parameter

**THEN / EXPECTED_RESULT**
- Unfiltered request returns all issues
- Status filter returns only matching issues
- Search filter returns issues with matching title (case-insensitive)
- Combined filters apply both conditions
- Limit parameter restricts result count

**TRACE**
- SRS: FR-ISSUE-005, FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-BE-002, SDS-DES-DB-002

---

#### STS-TC-INT-007

**TITLE**
Get Issue Details

**LAYER**
INTEGRATION - Tests get issue API endpoint

**DESCRIPTION**
Verify that issue details endpoint returns complete issue information including associated comments.

**GIVEN / PREREQUISITES**
- Test database contains issue with known ID
- Issue has associated comments
- API server is running
- Valid session cookie is available

**WHEN / TEST_STEPS**
1. GET /api/issues/{id} with valid session
2. GET /api/issues/{non_existent_id}
3. GET /api/issues/{id} without session

**THEN / EXPECTED_RESULT**
- Valid ID returns 200 with issue object including all fields
- Response includes associated comments array
- Non-existent ID returns 404 Not Found
- Request without session returns 401

**TRACE**
- SRS: FR-ISSUE-002, NFR-SEC-003
- SDS: SDS-DES-BE-002, SDS-INT-API-001

---

#### STS-TC-INT-008

**TITLE**
Update Issue with Authorization

**LAYER**
INTEGRATION - Tests update issue API endpoint with authorization check

**DESCRIPTION**
Verify that issue update correctly validates ownership (reporter or assignee) and updates issue.

**GIVEN / PREREQUISITES**
- Test database contains issue created by user A
- User B is different authenticated user
- API server is running
- Valid session cookies for both users

**WHEN / TEST_STEPS**
1. PUT /api/issues/{id} with user A's session (reporter)
2. PUT /api/issues/{id} with user B's session (not reporter/assignee)
3. Assign issue to user B, then update with user B's session
4. Verify updated_at timestamp is updated

**THEN / EXPECTED_RESULT**
- Reporter can update issue (200 with updated issue)
- Non-reporter/non-assignee cannot update (403 Forbidden)
- Assignee can update issue (200 with updated issue)
- updated_at timestamp is automatically updated

**TRACE**
- SRS: FR-ISSUE-003, BR-ISSUE-002, NFR-SEC-003
- SDS: SDS-DES-BE-002, SDS-DES-BE-003

---

#### STS-TC-INT-009

**TITLE**
Delete Issue with Authorization

**LAYER**
INTEGRATION - Tests delete issue API endpoint with authorization check

**DESCRIPTION**
Verify that issue deletion correctly validates reporter ownership and deletes issue with cascade to comments.

**GIVEN / PREREQUISITES**
- Test database contains issue created by user A with associated comments
- User B is different authenticated user
- API server is running
- Valid session cookies for both users

**WHEN / TEST_STEPS**
1. DELETE /api/issues/{id} with user B's session (not reporter)
2. DELETE /api/issues/{id} with user A's session (reporter)
3. Query issues table for deleted issue
4. Query comments table for orphaned comments

**THEN / EXPECTED_RESULT**
- Non-reporter cannot delete (403 Forbidden)
- Reporter can delete (200 with success message)
- Issue is removed from database
- Associated comments are cascade deleted

**TRACE**
- SRS: FR-ISSUE-004, BR-ISSUE-002, NFR-SEC-003
- SDS: SDS-DES-BE-002, SDS-DES-DB-001

---

### 4.3 Comment Integration Tests

#### STS-TC-INT-010

**TITLE**
Add Comment to Issue

**LAYER**
INTEGRATION - Tests add comment API endpoint

**DESCRIPTION**
Verify that comment creation correctly links comment to issue and sets author to current user.

**GIVEN / PREREQUISITES**
- Test database contains issue with known ID
- Authenticated user has valid session
- API server is running

**WHEN / TEST_STEPS**
1. POST /api/issues/{id}/comments with content and valid session
2. Query comments table for created comment
3. POST /api/issues/{id}/comments without content
4. POST /api/issues/{non_existent_id}/comments

**THEN / EXPECTED_RESULT**
- Valid comment returns 201 with comment object
- Comment is linked to correct issue (issue_id)
- author_id is set to authenticated user's ID
- created_at timestamp is set automatically
- Empty content returns 400 validation error
- Non-existent issue returns 404

**TRACE**
- SRS: FR-COMMENT-001, DATA-COMMENT-001
- SDS: SDS-DES-BE-002, SDS-DES-BE-003

---

#### STS-TC-INT-011

**TITLE**
Get Comments for Issue

**LAYER**
INTEGRATION - Tests get comments API endpoint

**DESCRIPTION**
Verify that comments endpoint returns all comments for an issue in chronological order.

**GIVEN / PREREQUISITES**
- Test database contains issue with multiple comments
- Comments have different timestamps
- API server is running
- Valid session is available

**WHEN / TEST_STEPS**
1. GET /api/issues/{id}/comments with valid session
2. Verify comment order in response
3. GET /api/issues/{non_existent_id}/comments

**THEN / EXPECTED_RESULT**
- Returns 200 with array of comments
- All comments for the issue are included
- Comments are ordered by created_at ascending (oldest first)
- Each comment includes author username and content
- Non-existent issue returns 404

**TRACE**
- SRS: FR-COMMENT-002
- SDS: SDS-DES-BE-002, SDS-INT-API-001

---

### 4.4 Frontend Integration Tests

#### STS-TC-INT-012

**TITLE**
Login Page API Integration

**LAYER**
INTEGRATION - Tests login form submission to API

**DESCRIPTION**
Verify that login page correctly submits credentials to API and handles responses.

**GIVEN / PREREQUISITES**
- Frontend app is running
- API server is running
- Test user exists in database

**WHEN / TEST_STEPS**
1. Navigate to login page
2. Submit form with correct credentials
3. Submit form with wrong credentials
4. Verify session cookie is set
5. Verify redirection after successful login

**THEN / EXPECTED_RESULT**
- Correct credentials redirect to issue list
- Session cookie is set in browser
- Wrong credentials show error message
- No redirection on failed login
- Loading state is shown during request

**TRACE**
- SRS: FR-AUTH-002, UI-AUTH-001, NFR-USB-001
- SDS: SDS-INT-FE-001, SDS-INT-API-001

---

#### STS-TC-INT-013

**TITLE**
Issue List Page Data Loading

**LAYER**
INTEGRATION - Tests issue list API integration

**DESCRIPTION**
Verify that issue list page correctly loads and displays issues from API.

**GIVEN / PREREQUISITES**
- Frontend app is running
- API server is running
- Database contains test issues
- User is authenticated

**WHEN / TEST_STEPS**
1. Navigate to issue list page
2. Verify issues are displayed
3. Apply status filter
4. Enter search term
5. Verify API calls are made correctly

**THEN / EXPECTED_RESULT**
- Issues are fetched and displayed
- Loading state is shown during fetch
- Status filter updates displayed issues
- Search term updates displayed issues
- Error handling works for failed requests

**TRACE**
- SRS: FR-ISSUE-005, FR-ISSUE-006, FR-ISSUE-007, UI-ISSUE-001
- SDS: SDS-INT-FE-001, SDS-INT-API-001

---

#### STS-TC-INT-014

**TITLE**
Create Issue Form Submission

**LAYER**
INTEGRATION - Tests create issue form to API integration

**DESCRIPTION**
Verify that create issue form correctly submits data to API and handles responses.

**GIVEN / PREREQUISITES**
- Frontend app is running
- API server is running
- User is authenticated

**WHEN / TEST_STEPS**
1. Navigate to issue creation page
2. Fill form with valid data
3. Submit form
4. Submit form with invalid data
5. Verify redirection and error handling

**THEN / EXPECTED_RESULT**
- Valid data redirects to issue detail page
- New issue appears in issue list
- Validation errors are displayed for invalid data
- Form shows loading state during submission
- Success notification is shown

**TRACE**
- SRS: FR-ISSUE-001, NFR-USB-001
- SDS: SDS-INT-FE-001, SDS-INT-API-001

---

#### STS-TC-INT-015

**TITLE**
Session Expiry Handling

**LAYER**
INTEGRATION - Tests frontend handling of expired sessions

**DESCRIPTION**
Verify that frontend correctly handles 401 responses and redirects to login.

**GIVEN / PRREQUISITES**
- Frontend app is running
- API server is running
- User has expired session

**WHEN / TEST_STEPS**
1. Attempt to access protected page with expired session
2. API returns 401
3. Verify frontend behavior

**THEN / EXPECTED_RESULT**
- User is redirected to login page
- Auth state is cleared
- Error message is displayed
- Current location is saved for post-login redirect

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002
- SDS: SDS-ERR-FE-001, SDS-DES-FE-004

---

### 4.5 Error Handling Integration Tests

#### STS-TC-INT-016

**TITLE**
API Error Response Handling

**LAYER**
INTEGRATION - Tests frontend handling of various API error responses

**DESCRIPTION**
Verify that frontend correctly displays appropriate error messages for different error types.

**GIVEN / PREREQUISITES**
- Frontend app is running
- API server is running
- Various error conditions can be simulated

**WHEN / TEST_STEPS**
1. Trigger 400 validation error
2. Trigger 401 unauthorized error
3. Trigger 403 forbidden error
4. Trigger 404 not found error
5. Trigger 409 conflict error
6. Trigger 500 server error
7. Verify error display for each

**THEN / EXPECTED_RESULT**
- Each error type shows appropriate message
- Error messages are user-friendly
- Technical details are hidden from users
- Errors can be dismissed
- Multiple errors are handled correctly

**TRACE**
- SRS: NFR-USB-001, NFR-REL-001
- SDS: SDS-ERR-FE-001, SDS-INT-API-001

---

#### STS-TC-INT-017

**TITLE**
Database Transaction Rollback

**LAYER**
INTEGRATION - Tests database transaction rollback on error

**DESCRIPTION**
Verify that database operations are rolled back on error to maintain data integrity.

**GIVEN / PREREQUISITES**
- API server is running
- Test database is available
- Error can be simulated during transaction

**WHEN / TEST_STEPS**
1. Initiate operation that requires multiple database writes
2. Simulate error during operation
3. Query database for partial writes

**THEN / EXPECTED_RESULT**
- No partial data is written to database
- Transaction is completely rolled back
- Error is returned to client
- Database remains in consistent state

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-ERR-DB-001, SDS-DES-BE-004

---

#### STS-TC-INT-018

**TITLE**
CORS Headers Configuration

**LAYER**
INTEGRATION - Tests CORS middleware configuration

**DESCRIPTION**
Verify that CORS headers are correctly configured for cross-origin requests.

**GIVEN / PREREQUISITES**
- API server is running
- Frontend origin is configured in allowed origins
- CORS middleware is enabled

**WHEN / TEST_STEPS**
1. Send OPTIONS preflight request from frontend origin
2. Send GET request with Origin header from frontend
3. Send request from unauthorized origin
4. Verify CORS headers in responses
5. Attempt request with credentials

**THEN / EXPECTED_RESULT**
- Preflight request returns 200/204 with correct CORS headers
- Access-Control-Allow-Origin contains frontend origin
- Access-Control-Allow-Methods includes GET, POST, PUT, DELETE
- Access-Control-Allow-Credentials is true
- Unauthorized origin is rejected or restricted
- Credentials (cookies) are allowed in requests

**TRACE**
- SRS: NFR-PORT-001
- SDS: SDS-XCUT-CORS-001
- CAS: CAS-IC-002

---

#### STS-TC-INT-019

**TITLE**
Stateless Backend Request Independence

**LAYER**
INTEGRATION - Tests stateless backend design

**DESCRIPTION**
Verify that backend processes each request independently without storing application state between requests.

**GIVEN / PREREQUISITES**
- API server is running
- Multiple authenticated users exist
- Test can make concurrent requests

**WHEN / TEST_STEPS**
1. User A makes request that would modify server state if stateful
2. User B makes same request immediately after
3. Verify results are independent
4. Simulate server restart (if applicable in test environment)
5. Verify requests work correctly after restart

**THEN / EXPECTED_RESULT**
- Each request returns result based only on its inputs and database state
- No request affects another request's outcome
- No application-level state persists between requests
- All persistent state is in database only
- Server restart does not affect request processing (except active sessions)

**TRACE**
- SRS: SRS Section 2.5
- SDS: SDS-DES-BE-004, SDS-DES-BE-005
- CAS: CAS-AC-003

---

#### STS-TC-INT-020

**TITLE**
Standard API Response Format

**LAYER**
INTEGRATION - Tests standardized API response structure

**DESCRIPTION**
Verify that all API responses follow consistent format for success and error cases.

**GIVEN / PREREQUISITES**
- API server is running
- Various endpoints can be called
- Valid authentication is available

**WHEN / TEST_STEPS**
1. Call successful endpoint (GET /api/issues)
2. Call endpoint returning single item (GET /api/issues/{id})
3. Call endpoint with validation error (POST with invalid data)
4. Call endpoint with not found error
5. Call endpoint with unauthorized error
6. Verify response structure for each

**THEN / EXPECTED_RESULT**
- Success responses contain data field and status field
- Single item responses have data as object
- List responses have data as array
- Error responses contain error object with code, message fields
- Error responses contain status field set to "error"
- All responses are parseable JSON
- Response format is consistent across all endpoints

**TRACE**
- SRS: NFR-USB-001
- SDS: SDS-INT-API-001
- CAS: CAS-INT-001

---

#### STS-TC-INT-021

**TITLE**
Request Schema Validation - Field Level

**LAYER**
INTEGRATION - Tests request schema validation with detailed field errors

**DESCRIPTION**
Verify that API endpoints return field-specific validation errors for invalid inputs.

**GIVEN / PREREQUISITES**
- API server is running
- Pydantic schemas are configured for all endpoints
- Valid session is available

**WHEN / TEST_STEPS**
1. POST /api/issues with missing required fields
2. POST /api/issues with invalid status value
3. POST /api/issues with invalid priority value
4. POST /api/issues with title exceeding max length
5. POST /api/auth/register with invalid username format
6. Verify error responses

**THEN / EXPECTED_RESULT**
- Returns 400 status code for validation errors
- Error response includes field names
- Each field error has specific message
- Multiple field errors are returned together
- Error format allows frontend to display field-level errors
- No SQL injection is possible through validated inputs

**TRACE**
- SRS: BR-ISSUE-001, BR-ISSUE-003, BR-AUTH-001, BR-AUTH-002
- SDS: SDS-XCUT-VAL-001
- CAS: CAS-DC-004, CAS-INT-002

---

#### STS-TC-INT-022

**TITLE**
Layered Architecture - Service Layer Isolation

**LAYER**
INTEGRATION - Tests that business logic resides in service layer

**DESCRIPTION**
Verify that API routes delegate to services and business logic is not in route handlers.

**GIVEN / PREREQUISITES**
- API server is running
- Test database is available
- Valid session exists

**WHEN / TEST_STEPS**
1. Call API endpoint that requires business logic
2. Verify service method is called
3. Attempt direct database access from API layer (should fail)
4. Verify API routes only handle request/response

**THEN / EXPECTED_RESULT**
- API route delegates to service method
- Business logic (validation, rules) is in service
- API route contains no database queries
- Service is testable without HTTP layer
- Service accepts database session as parameter
- No business logic in route handlers

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-DES-BE-003
- CAS: CAS-AC-002, CAS-AC-006

---

#### STS-TC-INT-023

**TITLE**
ORM Cascade Delete - Issue with Comments

**LAYER**
INTEGRATION - Tests ORM cascade behavior for related entities

**DESCRIPTION**
Verify that deleting an issue cascades to associated comments as defined in ORM models.

**GIVEN / PREREQUISITES**
- API server is running
- Test database is available
- Issue exists with multiple comments
- User is authenticated as issue reporter

**WHEN / TEST_STEPS**
1. Create issue with multiple comments
2. Verify comments exist in database
3. Delete the issue
4. Query database for deleted issue
5. Query database for associated comments

**THEN / EXPECTED_RESULT**
- Issue is successfully deleted
- Associated comments are cascade deleted
- No orphaned comments remain in database
- Cascade is defined at ORM model level
- No manual deletion of comments required
- Foreign key constraints are maintained

**TRACE**
- SRS: FR-ISSUE-004, DATA-COMMENT-001
- SDS: SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005

---

#### STS-TC-INT-024

**TITLE**
Database Session Lifecycle Management

**LAYER**
INTEGRATION - Tests database session lifecycle through multiple operations

**DESCRIPTION**
Verify that database sessions are properly created, used, and closed for each request.

**GIVEN / PREREQUISITES**
- API server is running
- Test database is available
- Valid session exists

**WHEN / TEST_STEPS**
1. Make API request that queries database
2. Make API request that writes to database
3. Make API request that causes error
4. Verify no session leaks
5. Verify transaction handling

**THEN / EXPECTED_RESULT**
- New session is created for each request
- Session is properly injected via dependency
- Session is closed after request completes
- No manual session.close() in route handlers
- Session scope is limited to single request
- Transaction commit/rollback handled by service layer

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-BE-004, SDS-INT-DB-001
- CAS: CAS-INT-006, CAS-IC-005

---

#### STS-TC-INT-025

**TITLE**
RESTful API - HTTP Method Semantics

**LAYER**
INTEGRATION - Tests RESTful API method compliance

**DESCRIPTION**
Verify that API endpoints follow RESTful conventions for HTTP methods.

**GIVEN / PREREQUISITES**
- API server is running
- Valid session is available
- Test data exists

**WHEN / TEST_STEPS**
1. Use GET for retrieval (verify no side effects)
2. Use POST for creation
3. Use PUT/PATCH for updates
4. Use DELETE for deletion
5. Verify idempotency of safe methods (GET, PUT, DELETE)
6. Verify non-idempotency of POST

**THEN / EXPECTED_RESULT**
- GET requests return data without modification
- POST requests create new resources
- PUT/PATCH requests update existing resources
- DELETE requests remove resources
- Multiple identical GET requests return same result
- Multiple identical POST requests create multiple resources
- HTTP status codes follow semantic meaning (200, 201, 204, 404, etc.)

**TRACE**
- SRS: API-AUTH-001, API-ISSUE-001, API-COMMENT-001
- SDS: SDS-INT-API-001
- CAS: CAS-IC-001

---

#### STS-TC-INT-026

**TITLE**
Session Expiration Enforcement

**LAYER**
INTEGRATION - Tests session expiration time enforcement

**DESCRIPTION**
Verify that sessions expire based on configured expiration time and are rejected after expiry.

**GIVEN / PREREQUISITES**
- API server is running
- Session expiration time is configured
- Database can be manipulated to set expiration times

**WHEN / TEST_STEPS**
1. Create session with current timestamp
2. Use session immediately (should work)
3. Manually set session expires_at to past time
4. Attempt to use expired session
5. Verify session is rejected

**THEN / EXPECTED_RESULT**
- Valid session returns user data
- Session contains expires_at field
- Expired session returns 401 Unauthorized
- Session validation compares current time to expires_at
- Expired session cannot access protected endpoints
- Session expiration is enforced on every protected request

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002
- SDS: SDS-DES-BE-005, SDS-XCUT-SEC-001
- CAS: CAS-DC-001

---

#### STS-TC-INT-027

**TITLE**
Frontend State Synchronization with Backend

**LAYER**
INTEGRATION - Tests frontend state updates after backend operations

**DESCRIPTION**
Verify that frontend state correctly synchronizes with backend state after mutations.

**GIVEN / PREREQUISITES**
- Frontend app is running
- API server is running
- User is authenticated
- Issue list page is displayed

**WHEN / TEST_STEPS**
1. Load issue list (capture initial state)
2. Create new issue via form
3. Verify state updates without full page reload
4. Update existing issue
5. Verify state reflects changes
6. Delete issue
7. Verify state updates correctly

**THEN / EXPECTED_RESULT**
- Initial state is loaded from API
- After create, new issue appears in list without reload
- State update triggers re-render
- After update, modified data is reflected
- After delete, item is removed from state
- State remains consistent with backend
- No duplicate entries in state

**TRACE**
- SRS: FR-ISSUE-001, FR-ISSUE-003, FR-ISSUE-004
- SDS: SDS-DES-FE-003, SDS-INT-FE-001
- CAS: CAS-AC-005, CAS-DC-005

---

### 4.6 User Management Integration Tests

#### STS-TC-INT-026

**TITLE**
User Profile Update with Authorization

**LAYER**
INTEGRATION - Tests user profile update API with authorization checks

**DESCRIPTION**
Verify that user profile updates correctly validate permissions and enforce business rules.

**GIVEN / PREREQUISITES**
- Test database contains users A and B
- API server is running
- Valid session cookies for both users

**WHEN / TEST_STEPS**
1. PUT /api/users/{id} with user A's session (self-update)
2. PUT /api/users/{id} with user B's session (update other user)
3. PUT /api/users/{id} with admin session
4. Attempt to update username to duplicate of existing user
5. Attempt to update email to duplicate of existing user

**THEN / EXPECTED_RESULT**
- Self-user update succeeds (200 with updated user)
- Other-user update fails (403 Forbidden)
- Admin update succeeds
- Duplicate username returns 409 Conflict
- Duplicate email returns 409 Conflict
- Business rules are enforced

**TRACE**
- SRS: FR-USER-004, FR-USER-005, BR-USER-001, BR-USER-002
- SDS: SDS-DES-APP-005, SDS-DES-APP-006

---

#### STS-TC-INT-027

**TITLE**
Password Change with Verification

**LAYER**
INTEGRATION - Tests password change API with current password verification

**DESCRIPTION**
Verify that password changes correctly validate current password and enforce password requirements.

**GIVEN / PREREQUISITES**
- Test database contains user with known password
- API server is running
- Valid session cookie is available

**WHEN / TEST_STEPS**
1. POST /api/users/{id}/change-password with correct current password
2. POST with wrong current password
3. POST with new password that's too short
4. POST without authentication
5. Verify password is hashed in database
6. Attempt login with new password

**THEN / EXPECTED_RESULT**
- Correct current password updates to new password (200)
- Wrong current password returns 400 verification error
- Short new password returns 400 validation error
- Unauthenticated request returns 401
- New password is hashed in database
- Login succeeds with new password

**TRACE**
- SRS: FR-USER-005, BR-USER-001
- SDS: SDS-DES-APP-005, SDS-XCUT-SEC-001
- CAS: CAS-IC-005, CAS-INT-API-003, CAS-MOD-APP-005

---

#### STS-TC-INT-028

**TITLE**
User Account Deletion with Data Handling

**LAYER**
INTEGRATION - Tests user deletion API with data retention policies

**DESCRIPTION**
Verify that user deletion correctly handles associated issues and comments per retention policies.

**GIVEN / PREREQUISITES**
- Test database contains user with associated issues and comments
- API server is running
- Valid session cookies for user and admin

**WHEN / TEST_STEPS**
1. DELETE /api/users/{id} with user's own session (self-delete)
2. Query database for deleted user
3. Query associated issues and comments
4. DELETE /api/users/{id} with admin session
5. Verify data retention policy is applied

**THEN / EXPECTED_RESULT**
- Self-delete succeeds with confirmation (200)
- User is removed or marked as deleted
- Associated data is handled per retention policy
- Admin deletion succeeds
- Cascade or soft delete is properly implemented
- No orphaned data remains

**TRACE**
- SRS: FR-USER-007, BR-USER-003
- SDS: SDS-DES-APP-005, SDS-DES-DATA-001
- CAS: CAS-IC-005, CAS-INT-API-003, CAS-MOD-APP-005

---

#### STS-TC-INT-029

**TITLE**
User Listing and Search

**LAYER**
INTEGRATION - Tests user listing API with search and filtering

**DESCRIPTION**
Verify that user listing correctly supports search, filtering, and pagination.

**GIVEN / PREREQUISITES**
- Test database contains multiple users with various attributes
- API server is running
- Valid admin session is available

**WHEN / TEST_STEPS**
1. GET /api/users without filters
2. GET /api/users with search parameter (username)
3. GET /api/users with search parameter (email)
4. GET /api/users with status filter
5. GET /api/users with pagination (limit/offset)
6. Verify non-admin cannot access user list

**THEN / EXPECTED_RESULT**
- Unfiltered request returns all users (paginated)
- Search filters by username (case-insensitive)
- Search filters by email (case-insensitive)
- Status filter returns only matching users
- Pagination correctly limits result set
- Non-admin users cannot access list (403)

**TRACE**
- SRS: FR-USER-002, FR-USER-003
- SDS: SDS-DES-APP-005, SDS-INT-API-001
- CAS: CAS-IC-005, CAS-MOD-APP-005, CAS-MOD-APP-006

---

#### STS-TC-INT-030

**TITLE**
Account Status Enforcement

**LAYER**
INTEGRATION - Tests account status validation during operations

**DESCRIPTION**
Verify that inactive accounts are properly restricted from system access.

**GIVEN / PREREQUISITES**
- Test database contains active and inactive users
- API server is running
- Session cookies exist for both account types

**WHEN / TEST_STEPS**
1. Login with active user credentials
2. Login with inactive user credentials
3. Access protected endpoint with active user session
4. Access protected endpoint with inactive user session
5. Attempt to update profile of inactive user
6. Reactivate account (if supported)

**THEN / EXPECTED_RESULT**
- Active user login succeeds (200)
- Inactive user login fails (403 Forbidden)
- Active session can access protected endpoints
- Inactive session cannot access protected endpoints
- Inactive user operations return account inactive error
- Account reactivation enables access

**TRACE**
- SRS: FR-AUTH-002, FR-USER-005, BR-AUTH-003
- SDS: SDS-DES-APP-004, SDS-DES-APP-006, SDS-ERR-AUTH-001
- CAS: CAS-TC-007, CAS-DC-006, CAS-MOD-APP-006

---

#### STS-TC-INT-031

**TITLE**
Enhanced Authentication with Account Status

**LAYER**
INTEGRATION - Tests authentication flow with account status validation

**DESCRIPTION**
Verify that authentication process validates both credentials and account status independently.

**GIVEN / PREREQUISITES**
- Test database contains users with various account statuses
- API server is running

**WHEN / TEST_STEPS**
1. POST /api/auth/login with active user credentials
2. POST /api/auth/login with inactive user credentials
3. POST /api/auth/login with valid credentials but inactive account
4. Verify error messages distinguish between wrong credentials and inactive account
5. Check session validation for account status changes

**THEN / EXPECTED_RESULT**
- Active user login succeeds with session creation
- Inactive user login fails with 403 account inactive message
- Valid credentials with inactive account returns account-specific error
- Error messages do not reveal whether username exists
- Session validation checks both validity and account status
- Account status change affects existing sessions

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, BR-AUTH-003
- SDS: SDS-DES-APP-004, SDS-DES-APP-006, SDS-FLW-002
- CAS: CAS-TC-007, CAS-DC-006, CAS-MOD-APP-001, CAS-MOD-APP-006

---

---

## 5. Test Specifications - E2E Test Suite

> E2E tests verify complete user workflows through the UI.
> Real browser, server, and database are used.
> Tests execute slowly (seconds to tens of seconds).

### 5.1 Authentication E2E Tests

#### STS-TC-E2E-001

**TITLE**
Complete User Registration and Login Flow

**LAYER**
E2E - Tests complete registration workflow through UI

**DESCRIPTION**
Verify that a new user can register, automatically log in, and access the application.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running at localhost
- Database is empty (no existing users)

**WHEN / TEST_STEPS**
1. Navigate to application URL
2. Redirected to login page (not authenticated)
3. Click "Register" link
4. Fill registration form with valid username and password
5. Submit registration form
6. Verify redirection to issue list
7. Verify user is logged in
8. Verify session cookie is set

**THEN / EXPECTED_RESULT**
- Registration form is accessible
- Successful registration redirects to issue list
- User is automatically logged in
- Username is displayed in UI
- Issue list page is loaded
- Session cookie is present in browser

**TRACE**
- SRS: FR-AUTH-001, UI-AUTH-001, UI-AUTH-002
- SDS: SDS-DES-FE-002, SDS-DES-FE-004

---

#### STS-TC-E2E-002

**TITLE**
Complete Login and Logout Flow

**LAYER**
E2E - Tests complete login/logout workflow through UI

**DESCRIPTION**
Verify that a user can log in, access protected pages, and log out securely.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- Test user exists in database

**WHEN / TEST_STEPS**
1. Navigate to application URL (not authenticated)
2. Enter valid username and password
3. Click login button
4. Verify redirection to issue list
5. Navigate to issue detail page
6. Click logout button
7. Verify redirection to login page
8. Attempt to access issue list (not authenticated)

**THEN / EXPECTED_RESULT**
- Login form is displayed
- Successful login redirects to issue list
- All pages are accessible while logged in
- Logout button is visible in UI
- Logout redirects to login page
- Protected pages redirect to login after logout
- Session cookie is cleared

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-004, UI-AUTH-001
- SDS: SDS-DES-FE-002, SDS-DES-FE-004

---

#### STS-TC-E2E-003

**TITLE**
Session Persistence Across Navigation

**LAYER**
E2E - Tests session persistence during user navigation

**DESCRIPTION**
Verify that user session persists across page navigation and browser refresh.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in

**WHEN / TEST_STEPS**
1. Navigate to issue list page
2. Refresh browser page
3. Navigate to issue detail page
4. Navigate back to issue list
5. Open new tab and navigate to application
6. Verify session is maintained

**THEN / EXPECTED_RESULT**
- User remains authenticated after refresh
- User data is displayed correctly
- Session cookie is persistent
- Session works across browser tabs
- No re-authentication is required

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002
- SDS: SDS-DES-BE-005, SDS-XCUT-SEC-001

---

#### STS-TC-E2E-004

**TITLE**
Unauthenticated Access Control

**LAYER**
E2E - Tests access control for unauthenticated users

**DESCRIPTION**
Verify that unauthenticated users are redirected to login and cannot access protected pages.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- No user is logged in

**WHEN / TEST_STEPS**
1. Navigate directly to issue list URL
2. Navigate directly to issue detail URL
3. Attempt to access any protected route
4. Verify redirection to login

**THEN / EXPECTED_RESULT**
- All protected routes redirect to login
- Login page is displayed
- Original URL is saved for redirect after login
- No protected content is visible

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-003
- SDS: SDS-DES-FE-004, SDS-XCUT-SEC-001

---

### 5.2 Issue Management E2E Tests

#### STS-TC-E2E-005

**TITLE**
Create Issue Workflow

**LAYER**
E2E - Tests complete issue creation workflow

**DESCRIPTION**
Verify that authenticated user can create new issues through the UI.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in
- Issue list page is displayed

**WHEN / TEST_STEPS**
1. Click "New Issue" or "Create Issue" button
2. Fill issue form with title, description, status, priority
3. Submit form
4. Verify redirection to issue detail page
5. Verify issue data is displayed
6. Navigate back to issue list
7. Verify new issue appears in list

**THEN / EXPECTED_RESULT**
- Issue creation form is displayed
- All form fields are accessible
- Required fields are validated
- Successful creation redirects to detail page
- All issue fields are displayed correctly
- Issue appears in list with correct data
- Success notification is shown

**TRACE**
- SRS: FR-ISSUE-001, UI-ISSUE-001, UI-ISSUE-002
- SDS: SDS-DES-FE-002, SDS-INT-FE-001

---

#### STS-TC-E2E-006

**TITLE**
View and Navigate Issues

**LAYER**
E2E - Tests issue viewing and navigation workflow

**DESCRIPTION**
Verify that users can view issue details and navigate between issues.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in
- Multiple issues exist in database

**WHEN / TEST_STEPS**
1. Navigate to issue list page
2. Click on an issue card/row
3. Verify issue detail page is displayed
4. Navigate back to issue list
5. Click on a different issue
6. Verify detail page shows correct issue
7. Use browser back/forward buttons

**THEN / EXPECTED_RESULT**
- Issue list displays all issues
- Clicking issue navigates to detail page
- Detail page shows all issue fields
- Navigation maintains application state
- Browser history works correctly
- Each issue displays correct data

**TRACE**
- SRS: FR-ISSUE-002, FR-ISSUE-005, UI-ISSUE-001, UI-ISSUE-002
- SDS: SDS-DES-FE-002, SDS-DES-FE-004

---

#### STS-TC-E2E-007

**TITLE**
Edit Issue Workflow

**LAYER**
E2E - Tests complete issue editing workflow

**DESCRIPTION**
Verify that issue reporter or assignee can edit issues through the UI.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in as issue reporter
- Issue detail page is displayed

**WHEN / TEST_STEPS**
1. Click "Edit" button on issue detail page
2. Modify issue title, description, status, priority
3. Submit changes
4. Verify updated data is displayed
5. Verify updated_at timestamp changed
6. Navigate to issue list
7. Verify changes are reflected in list

**THEN / EXPECTED_RESULT**
- Edit form is displayed with current values
- All editable fields are accessible
- Changes are saved successfully
- Detail page shows updated values
- updated_at timestamp is updated
- List view shows updated values
- Success notification is shown

**TRACE**
- SRS: FR-ISSUE-003, UI-ISSUE-002, BR-ISSUE-002
- SDS: SDS-DES-FE-002, SDS-INT-FE-001

---

#### STS-TC-E2E-008

**TITLE**
Delete Issue Workflow

**LAYER**
E2E - Tests complete issue deletion workflow

**DESCRIPTION**
Verify that issue reporter can delete issues through the UI with confirmation.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in as issue reporter
- Issue detail page is displayed

**WHEN / TEST_STEPS**
1. Click "Delete" button on issue detail page
2. Confirm deletion in modal/dialog
3. Verify redirection to issue list
4. Verify issue is removed from list
5. Attempt to navigate to deleted issue URL

**THEN / EXPECTED_RESULT**
- Confirmation dialog is displayed
- Confirmed deletion proceeds
- User is redirected to issue list
- Deleted issue does not appear in list
- Attempting to access deleted issue shows 404 or redirects
- Success notification is shown

**TRACE**
- SRS: FR-ISSUE-004, UI-ISSUE-002, BR-ISSUE-002
- SDS: SDS-DES-FE-002, SDS-INT-FE-001

---

#### STS-TC-E2E-009

**TITLE**
Filter Issues by Status

**LAYER**
E2E - Tests issue filtering workflow through UI

**DESCRIPTION**
Verify that users can filter issues by status and the filter updates the displayed issues.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in
- Issue list page contains issues with various statuses
- Issue list page is displayed

**WHEN / TEST_STEPS**
1. Note initial issue count
2. Select "Open" status filter
3. Verify only Open issues are displayed
4. Select "In Progress" status filter
5. Verify only In Progress issues are displayed
6. Select "Done" status filter
7. Clear all filters
8. Verify all issues are displayed

**THEN / EXPECTED_RESULT**
- Status filter control is visible
- Selecting filter updates displayed issues
- Filter indicator shows active filter
- Issue count updates to reflect filter
- Clearing filter shows all issues
- Filter state persists across navigation

**TRACE**
- SRS: FR-ISSUE-006, UI-ISSUE-001
- SDS: SDS-DES-FE-003, SDS-INT-FE-001

---

#### STS-TC-E2E-010

**TITLE**
Search Issues by Title

**LAYER**
E2E - Tests issue search workflow through UI

**DESCRIPTION**
Verify that users can search for issues by title and results update dynamically.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in
- Issue list page contains issues with various titles
- Issue list page is displayed

**WHEN / TEST_STEPS**
1. Note initial issue count
2. Enter search term in search box
3. Verify results update (debounced)
4. Clear search term
5. Verify all issues are displayed
6. Enter non-matching search term
7. Verify "no results" message

**THEN / EXPECTED_RESULT**
- Search input is visible and accessible
- Results update after debounce period
- Search is case-insensitive
- Partial matches are included
- Clearing search shows all issues
- No matching results shows appropriate message
- Search term is displayed in UI

**TRACE**
- SRS: FR-ISSUE-007, UI-ISSUE-001
- SDS: SDS-DES-FE-003, SDS-INT-FE-001

---

### 5.3 Comment E2E Tests

#### STS-TC-E2E-011

**TITLE**
Add Comment to Issue Workflow

**LAYER**
E2E - Tests complete comment addition workflow

**DESCRIPTION**
Verify that authenticated users can add comments to issues through the UI.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in
- Issue detail page is displayed

**WHEN / TEST_STEPS**
1. Scroll to comments section
2. Enter comment text in comment form
3. Submit comment
4. Verify comment appears in comment list
5. Verify comment shows author and timestamp
6. Add another comment
7. Verify comments are in chronological order

**THEN / EXPECTED_RESULT**
- Comment form is visible
- Comment input is accessible
- Successful submission adds comment to list
- Comment shows current user as author
- Timestamp is displayed
- Comments are ordered oldest to newest
- Success notification is shown

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002, UI-ISSUE-002
- SDS: SDS-DES-FE-002, SDS-INT-FE-001

---

#### STS-TC-E2E-012

**TITLE**
View Comments on Issue

**LAYER**
E2E - Tests comment viewing workflow

**DESCRIPTION**
Verify that all comments for an issue are displayed correctly with author information.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in
- Issue has multiple comments from different users
- Issue detail page is displayed

**WHEN / TEST_STEPS**
1. Scroll to comments section
2. Verify all comments are displayed
3. Verify each comment shows author username
4. Verify each comment shows timestamp
5. Verify comments are in chronological order

**THEN / EXPECTED_RESULT**
- All comments are visible
- Each comment has author username
- Each comment has creation timestamp
- Comments are ordered oldest to newest
- Comment content is fully displayed

**TRACE**
- SRS: FR-COMMENT-002, UI-ISSUE-002
- SDS: SDS-DES-FE-002

---

### 5.4 User Management E2E Tests

#### STS-TC-E2E-007

**TITLE**
User Registration with Email Validation

**LAYER**
E2E - Tests complete user registration workflow with email validation

**DESCRIPTION**
Verify that new users can register with valid email addresses and receive appropriate validation feedback.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- Registration page is accessible

**WHEN / TEST_STEPS**
1. Navigate to registration page
2. Submit form with valid username, password, and email
3. Submit form with duplicate username
4. Submit form with invalid email format
5. Submit form with duplicate email
6. Verify successful registration and login

**THEN / EXPECTED_RESULT**
- Valid registration creates account and redirects to issue list
- Duplicate username shows username exists error
- Invalid email shows format error
- Duplicate email shows email exists error
- Successful registration auto-logs in user
- User appears in user list (for admin)
- Email uniqueness is enforced

**TRACE**
- SRS: FR-USER-001, FR-AUTH-001, BR-USER-001
- SDS: SDS-DES-APP-005, SDS-FLW-002
- CIS: DC-AUTH-001, DC-AUTH-002, DC-USER-001

---

#### STS-TC-E2E-008

**TITLE**
User Profile Update Workflow

**LAYER**
E2E - Tests complete user profile update workflow

**DESCRIPTION**
Verify that users can update their own profiles and that authorization is enforced.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User A and User B accounts exist
- User A is logged in

**WHEN / TEST_STEPS**
1. Navigate to profile settings page
2. Update username with valid unique name
3. Update email with valid unique email
4. Attempt to update username to duplicate of User B
5. Attempt to update email to duplicate of User B
6. Logout User A, login as User B
7. Attempt to access User A's profile settings

**THEN / EXPECTED_RESULT**
- Valid username update succeeds
- Valid email update succeeds
- Duplicate username shows conflict error
- Duplicate email shows conflict error
- User B cannot access User A's profile (403/redirect)
- Profile changes persist across login sessions
- Success notification is shown

**TRACE**
- SRS: FR-USER-004, FR-USER-005, BR-USER-001, BR-USER-002
- SDS: SDS-DES-APP-005, SDS-DES-APP-006, SDS-FLW-003
- CIS: DC-USER-002, DC-AUTH-003, DC-ERROR-002

---

#### STS-TC-E2E-009

**TITLE**
Password Change Workflow

**LAYER**
E2E - Tests complete password change workflow

**DESCRIPTION**
Verify that users can change passwords with current password verification and security validation.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in with known password

**WHEN / TEST_STEPS**
1. Navigate to password change page
2. Submit with wrong current password
3. Submit with new password that's too short
4. Submit with valid current password and new password
5. Logout and login with new password
6. Attempt login with old password

**THEN / EXPECTED_RESULT**
- Wrong current password shows verification error
- Short new password shows validation error
- Valid password change succeeds with confirmation
- New password works for login
- Old password no longer works
- Password change requires current password verification
- All active sessions remain valid (or policy-based invalidation)

**TRACE**
- SRS: FR-USER-005, BR-USER-001
- SDS: SDS-DES-APP-005, SDS-XCUT-SEC-001
- CIS: DC-USER-003, DC-AUTH-002, DC-ERROR-003

---

#### STS-TC-E2E-010

**TITLE**
User Account Deletion Workflow

**LAYER**
E2E - Tests complete user account deletion workflow

**DESCRIPTION**
Verify that users can delete their accounts with confirmation and data handling.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User has account with associated issues and comments
- User is logged in

**WHEN / TEST_STEPS**
1. Navigate to account deletion page
2. Initiate deletion without confirmation
3. Initiate deletion with confirmation
4. Verify account deletion completes
5. Attempt to login with deleted credentials
6. Check for data retention policy enforcement

**THEN / EXPECTED_RESULT**
- Deletion requires confirmation dialog
- Confirmed deletion processes successfully
- User is logged out and redirected to home
- Deleted account cannot login
- Associated data is handled per retention policy
- User no longer appears in searches/listings
- Success/error messages are appropriate

**TRACE**
- SRS: FR-USER-007, BR-USER-003
- SDS: SDS-DES-APP-005, SDS-FLW-004
- CIS: DC-USER-005, DC-DATA-002, DC-ERROR-001

---

#### STS-TC-E2E-011

**TITLE**
Account Status Management

**LAYER**
E2E - Tests account status enforcement and management workflow

**DESCRIPTION**
Verify that account status (active/inactive) properly affects system access and can be managed.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- Admin user and regular user accounts exist
- Regular user account can be set to inactive

**WHEN / TEST_STEPS**
1. Login as regular user (account is active)
2. Verify access to all features
3. Logout
4. Login as admin
5. Change regular user status to inactive
6. Logout admin
7. Attempt login as regular user (now inactive)
8. Verify access denial and appropriate error message

**THEN / EXPECTED_RESULT**
- Active user can login and access features
- Admin can change user account status
- Inactive user login is denied with 403
- Error message indicates account is inactive (not wrong credentials)
- Existing sessions for deactivated user are invalidated
- Account status change is immediate
- UI reflects account status appropriately

**TRACE**
- SRS: FR-AUTH-002, FR-USER-005, BR-AUTH-003
- SDS: SDS-DES-APP-004, SDS-DES-APP-006, SDS-ERR-AUTH-001
- CIS: DC-USER-004, DC-AUTH-003, DC-STATE-002

---

### 5.5 Error Handling E2E Tests

#### STS-TC-E2E-013

**TITLE**
Validation Error Display

**LAYER**
E2E - Tests form validation error display

**DESCRIPTION**
Verify that form validation errors are displayed clearly to users.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in
- Issue creation page is displayed

**WHEN / TEST_STEPS**
1. Submit form with empty title
2. Submit form with title > 200 characters
3. Submit form with invalid status value
4. Verify error messages for each case

**THEN / EXPECTED_RESULT**
- Form does not submit on validation error
- Error messages are displayed inline
- Required field errors are clear
- Constraint errors explain the requirement
- Invalid fields are highlighted
- User can correct and resubmit

**TRACE**
- SRS: NFR-USB-001, BR-ISSUE-001, BR-ISSUE-003
- SDS: SDS-XCUT-VAL-001, SDS-ERR-FE-001

---

#### STS-TC-E2E-014

**TITLE**
Session Expiry During Active Use

**LAYER**
E2E - Tests session expiry handling during user activity

**DESCRIPTION**
Verify that users are properly redirected when session expires during active use.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in
- Session is set to expire soon

**WHEN / TEST_STEPS**
1. Navigate to issue list page
2. Wait for session to expire
3. Attempt to navigate to issue detail
4. Verify redirect to login
5. Log in again
6. Verify redirect to intended page

**THEN / EXPECTED_RESULT**
- Expired session triggers redirect to login
- Session expiry message is displayed
- Original destination is saved
- After login, user is redirected to intended page
- New session is established

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002
- SDS: SDS-ERR-FE-001, SDS-DES-BE-005

---

#### STS-TC-E2E-015

**TITLE**
Network Error Handling

**LAYER**
E2E - Tests application behavior when network errors occur

**DESCRIPTION**
Verify that network errors are handled gracefully with user-friendly error messages.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in
- Network can be simulated as offline

**WHEN / TEST_STEPS**
1. Navigate to issue list page
2. Simulate network disconnection
3. Attempt to create new issue
4. Verify error message
5. Restore network connection
6. Retry operation

**THEN / EXPECTED_RESULT**
- Network error shows user-friendly message
- Application does not crash
- User can retry the operation
- Recovery is possible when network returns
- Loading state is cleared

**TRACE**
- SRS: NFR-REL-001, NFR-USB-001
- SDS: SDS-ERR-FE-001, SDS-ERR-BE-001

---

### 5.5 Ownership and Authorization E2E Tests

#### STS-TC-E2E-016

**TITLE**
Assignee Can Edit Issue Workflow

**LAYER**
E2E - Tests assignee edit permission workflow

**DESCRIPTION**
Verify that issue assignee (not reporter) can edit issues through the UI, confirming DC-ISSUE-003 ownership model.

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User A (reporter) is logged in
- Issue exists with User B as assignee
- User A logs out

**WHEN / TEST_STEPS**
1. User B logs in
2. Navigates to issue detail page (created by User A)
3. Click "Edit" button
4. Modify issue title, description, status, priority
5. Submit changes
6. Verify updated data is displayed
7. Verify updated_at timestamp changed

**THEN / EXPECTED_RESULT**
- Edit form is displayed for assignee
- All editable fields are accessible
- Changes are saved successfully
- Detail page shows updated values
- updated_at timestamp is updated
- Success notification is shown
- Assignee (non-reporter) has edit permission

**TRACE**
- SRS: FR-ISSUE-003, UI-ISSUE-002, BR-ISSUE-002
- SDS: SDS-DES-FE-002, SDS-DES-BE-005
- CIS: DC-ISSUE-003

---

### 5.6 Filtering and State E2E Tests

#### STS-TC-E2E-017

**TITLE**
Combined Filter OR Logic

**LAYER**
E2E - Tests disjunctive (OR) filter logic workflow

**DESCRIPTION**
Verify that when multiple filters are applied (status and search), issues matching ANY condition are returned (DC-ISSUE-004).

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in
- Issue list contains:
  - Open issue with "bug" in title
  - In Progress issue with "feature" in title
  - Done issue with "bug" in title

**WHEN / TEST_STEPS**
1. Note total issue count
2. Select "Open" status filter only (note count)
3. Clear filter, select "Done" status only (note count)
4. Enter "bug" in search (note count - should return 2 issues)
5. Apply both "Open" status AND "bug" search
6. Verify result includes issues matching EITHER condition

**THEN / EXPECTED_RESULT**
- Individual filters work correctly
- Combined filters use OR logic (not AND)
- Result includes Open issues OR issues with "bug" in title
- Result count reflects OR logic (sum of matching issues, minus duplicates)
- Filter indicators show both active filters
- OR behavior is consistent with DC-ISSUE-004

**TRACE**
- SRS: FR-ISSUE-006, FR-ISSUE-007, UI-ISSUE-001
- SDS: SDS-DES-BE-003, SDS-DES-FE-003
- CIS: DC-ISSUE-004

---

#### STS-TC-E2E-018

**TITLE**
Frontend Cache Invalidation

**LAYER**
E2E - Tests frontend state cache invalidation workflow

**DESCRIPTION**
Verify that frontend cache is invalidated and synchronized with backend after mutation operations (DC-STATE-001).

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in
- Issue list is loaded (cached in frontend state)
- Issue detail page is displayed

**WHEN / TEST_STEPS**
1. Note current issue data in UI
2. Open new tab, log in as different user
3. Modify the same issue (change title/status)
4. Return to first tab
5. Navigate to issue list
6. Navigate back to issue detail
7. Verify data reflects changes from second user

**THEN / EXPECTED_RESULT**
- Initial data is displayed from cache
- Cache is invalidated on navigation/reload
- Updated data is fetched from backend
- UI shows current state from backend
- Stale cache is not displayed after mutation
- Frontend state synchronizes with backend state
- Confirms DC-STATE-001 caching behavior

**TRACE**
- SRS: FR-ISSUE-003, FR-ISSUE-005, NFR-REL-001
- SDS: SDS-DES-FE-003, SDS-INT-FE-001
- CIS: DC-STATE-001

---

#### STS-TC-E2E-019

**TITLE**
Authentication State Route Protection

**LAYER**
E2E - Tests authentication state-based route accessibility

**DESCRIPTION**
Verify that protected routes redirect to login when not authenticated, and login/register routes redirect when authenticated (DC-STATE-002).

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- No user is logged in

**WHEN / TEST_STEPS**
1. Navigate to login URL (while not authenticated)
2. Verify login page is displayed
3. Log in successfully
4. Navigate to login URL again (while authenticated)
5. Verify redirect to home/issue list
6. Navigate to register URL (while authenticated)
7. Verify redirect to home/issue list
8. Logout
9. Navigate to issue list URL
10. Verify redirect to login

**THEN / EXPECTED_RESULT**
- Login page accessible when not authenticated
- Login/register redirect to home when authenticated
- Protected routes redirect to login when not authenticated
- Original destination is saved for post-login redirect
- Route accessibility changes with auth state
- Confirms DC-STATE-002 route protection

**TRACE**
- SRS: FR-AUTH-003, FR-AUTH-004, UI-AUTH-001
- SDS: SDS-DES-FE-004, SDS-XCUT-SEC-001
- CIS: DC-STATE-002

---

### 5.7 Cascade Deletion E2E Tests

#### STS-TC-E2E-020

**TITLE**
Issue Deletion Cascades to Comments

**LAYER**
E2E - Tests cascade deletion of comments when issue is deleted

**DESCRIPTION**
Verify that when an issue is deleted, all associated comments are automatically deleted (DC-COMMENT-001, DC-DATA-002).

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User is logged in as issue reporter
- Issue exists with multiple comments
- Comment count is noted before deletion

**WHEN / TEST_STEPS**
1. Navigate to issue detail page
2. Count visible comments (note the number)
3. Click "Delete" button on issue
4. Confirm deletion in modal/dialog
5. Verify redirection to issue list
6. Verify issue is removed from list
7. (Database check) Verify comments are deleted

**THEN / EXPECTED_RESULT**
- All comments are visible before deletion
- Confirmation dialog is displayed
- Confirmed deletion proceeds
- Issue is removed from list
- Attempting to access deleted issue shows 404
- Comments associated with deleted issue are removed
- No orphaned comments remain in database
- Confirms DC-COMMENT-001 and DC-DATA-002 cascade behavior

**TRACE**
- SRS: FR-ISSUE-004, FR-COMMENT-001, DATA-COMMENT-001
- SDS: SDS-DES-DB-001, SDS-INT-DB-001
- CIS: DC-COMMENT-001, DC-DATA-002

---

#### STS-TC-E2E-021

**TITLE**
Cross-User Comment Visibility

**LAYER**
E2E - Tests comment visibility for all authenticated users

**DESCRIPTION**
Verify that all authenticated users can view comments on any issue, regardless of user relationship (DC-COMMENT-002).

**GIVEN / PREREQUISITES**
- Browser is open
- Application is running
- User A is logged in
- Issue exists created by User A
- Issue has comments from User B and User C
- Comment count and authors are noted

**WHEN / TEST_STEPS**
1. User A views issue detail page
2. Note all visible comments and authors
3. User A logs out
4. User B logs in (not the issue reporter)
5. User B navigates to same issue detail
6. Verify all comments are visible
7. User B logs out
8. User C logs in (different user)
9. User C navigates to same issue detail
10. Verify all comments are visible

**THEN / EXPECTED_RESULT**
- All authenticated users see all comments
- Comment visibility is not restricted by ownership
- Comments show correct author information
- All comments display in chronological order
- No private/hidden comments exist
- Confirms DC-COMMENT-002 open visibility model

**TRACE**
- SRS: FR-COMMENT-002, UI-ISSUE-002
- SDS: SDS-DES-BE-005, SDS-DES-FE-002
- CIS: DC-COMMENT-002

---

---

## 6. Traceability Matrix

### 6.1 STS to SRS Traceability

| STS ID          | Title                             | Satisfied SRS IDs                                      |
| --------------- | --------------------------------- | ------------------------------------------------------ |
| STS-TC-UNIT-001 | Password Hashing Function         | FR-AUTH-001, NFR-SEC-001                               |
| STS-TC-UNIT-002 | Session Token Generation          | FR-AUTH-002, FR-AUTH-003, NFR-SEC-002                  |
| STS-TC-UNIT-003 | Username Validation               | FR-AUTH-001, BR-AUTH-001                               |
| STS-TC-UNIT-004 | Password Validation               | FR-AUTH-001, BR-AUTH-002                               |
| STS-TC-UNIT-005 | Issue Status Validation           | FR-ISSUE-001, BR-ISSUE-001                             |
| STS-TC-UNIT-006 | Issue Priority Validation         | FR-ISSUE-001, BR-ISSUE-003                             |
| STS-TC-UNIT-007 | Issue Title Validation            | FR-ISSUE-001, DATA-ISSUE-001                           |
| STS-TC-UNIT-008 | Query Builder - Status            | FR-ISSUE-006                                           |
| STS-TC-UNIT-009 | Query Builder - Search            | FR-ISSUE-007                                           |
| STS-TC-UNIT-010 | Comment Content Validation        | FR-COMMENT-001, DATA-COMMENT-001                       |
| STS-TC-UNIT-011 | Timestamp Formatting              | FR-COMMENT-002, UI-ISSUE-002                           |
| STS-TC-UNIT-012 | Auth Reducer - Login              | FR-AUTH-002, FR-AUTH-003                               |
| STS-TC-UNIT-013 | Auth Reducer - Logout             | FR-AUTH-004                                            |
| STS-TC-UNIT-014 | Issue Reducer - Filters           | FR-ISSUE-006, FR-ISSUE-007                             |
| STS-TC-UNIT-015 | API Client - Request              | NFR-SEC-002, FR-AUTH-003                               |
| STS-TC-UNIT-016 | API Client - Error Handler        | FR-AUTH-003, NFR-SEC-003                               |
| STS-TC-UNIT-017 | Issue Service - Create            | FR-ISSUE-001, BR-ISSUE-003                             |
| STS-TC-UNIT-018 | Issue Service - List              | FR-ISSUE-005, FR-ISSUE-006, FR-ISSUE-007               |
| STS-TC-UNIT-019 | Auth Service - Verify             | FR-AUTH-002, NFR-SEC-001                               |
| STS-TC-UNIT-020 | Session Manager - Create          | FR-AUTH-002, FR-AUTH-003, NFR-SEC-002                  |
| STS-TC-UNIT-021 | Session Manager - Validate        | FR-AUTH-003, NFR-SEC-002                               |
| STS-TC-UNIT-022 | Validation Exception              | NFR-USB-001, NFR-REL-001                               |
| STS-TC-UNIT-023 | Unauthorized Exception            | FR-AUTH-003, NFR-SEC-003                               |
| STS-TC-UNIT-024 | Database Error Handler            | BR-AUTH-001, NFR-REL-002                               |
| STS-TC-UNIT-025 | Forbidden Exception               | FR-ISSUE-003, FR-ISSUE-004, NFR-SEC-003                |
| STS-TC-UNIT-026 | Not Found Exception               | FR-ISSUE-002, FR-COMMENT-002                           |
| STS-TC-UNIT-027 | Button - Renders Variants         | NFR-USB-001                                            |
| STS-TC-UNIT-028 | Button - Click Handler            | NFR-USB-001                                            |
| STS-TC-UNIT-029 | Input - Value and Changes         | NFR-USB-001                                            |
| STS-TC-UNIT-030 | LoginForm - Submission            | FR-AUTH-002, UI-AUTH-001                               |
| STS-TC-UNIT-031 | RegisterForm - Password           | FR-AUTH-001, BR-AUTH-002, UI-AUTH-002                  |
| STS-TC-UNIT-032 | IssueList - Renders Issues        | FR-ISSUE-005, UI-ISSUE-001                             |
| STS-TC-UNIT-033 | IssueCard - Display Data          | FR-ISSUE-005, UI-ISSUE-001                             |
| STS-TC-UNIT-034 | IssueDetail - Authorization       | FR-ISSUE-002~004, UI-ISSUE-002                         |
| STS-TC-UNIT-035 | IssueForm - Modes                 | FR-ISSUE-001, FR-ISSUE-003                             |
| STS-TC-UNIT-036 | CommentList - Display             | FR-COMMENT-001~002, UI-ISSUE-002                       |
| STS-TC-UNIT-037 | Auth Service - Login API          | FR-AUTH-002                                            |
| STS-TC-UNIT-038 | Issue Service - Create API        | FR-ISSUE-001                                           |
| STS-TC-UNIT-039 | Comment Service - Create          | FR-COMMENT-001                                         |
| STS-TC-UNIT-040 | useAuth Hook                      | FR-AUTH-002~004                                        |
| STS-TC-UNIT-041 | useIssues Hook                    | FR-ISSUE-001~007                                       |
| STS-TC-UNIT-042 | useComments Hook                  | FR-COMMENT-001~002                                     |
| STS-TC-UNIT-043 | User Model - Password             | FR-AUTH-001, NFR-SEC-001                               |
| STS-TC-UNIT-044 | Issue Model - Defaults            | FR-ISSUE-001, BR-ISSUE-003                             |
| STS-TC-UNIT-045 | Comment Model - Relations         | FR-COMMENT-001, DATA-COMMENT-001                       |
| STS-TC-UNIT-046 | Session Model - Expiration        | FR-AUTH-002~003, NFR-SEC-002                           |
| STS-TC-UNIT-047 | Base Service - CRUD               | All CRUD FRs                                           |
| STS-TC-UNIT-048 | Comment Service - List            | FR-COMMENT-002                                         |
| STS-TC-UNIT-049 | get_db Dependency                 | NFR-REL-002                                            |
| STS-TC-UNIT-050 | get_current_user Dependency       | FR-AUTH-003, NFR-SEC-002~003                           |
| STS-TC-INT-001  | User Registration Flow            | FR-AUTH-001, BR-AUTH-001, BR-AUTH-002                  |
| STS-TC-INT-002  | User Login Flow                   | FR-AUTH-002, NFR-SEC-001, NFR-SEC-002                  |
| STS-TC-INT-003  | Session Validation                | FR-AUTH-003, NFR-SEC-002, NFR-SEC-003                  |
| STS-TC-INT-004  | User Logout Flow                  | FR-AUTH-004, NFR-SEC-002                               |
| STS-TC-INT-005  | Create Issue Authorization        | FR-ISSUE-001, NFR-SEC-003                              |
| STS-TC-INT-006  | List Issues Filters               | FR-ISSUE-005, FR-ISSUE-006, FR-ISSUE-007               |
| STS-TC-INT-007  | Get Issue Details                 | FR-ISSUE-002, NFR-SEC-003                              |
| STS-TC-INT-008  | Update Issue Authorization        | FR-ISSUE-003, BR-ISSUE-002, NFR-SEC-003                |
| STS-TC-INT-009  | Delete Issue Authorization        | FR-ISSUE-004, BR-ISSUE-002, NFR-SEC-003                |
| STS-TC-INT-010  | Add Comment                       | FR-COMMENT-001, DATA-COMMENT-001                       |
| STS-TC-INT-011  | Get Comments                      | FR-COMMENT-002                                         |
| STS-TC-INT-012  | Login Page Integration            | FR-AUTH-002, UI-AUTH-001, NFR-USB-001                  |
| STS-TC-INT-013  | Issue List Integration            | FR-ISSUE-005, FR-ISSUE-006, FR-ISSUE-007, UI-ISSUE-001 |
| STS-TC-INT-014  | Create Issue Integration          | FR-ISSUE-001, NFR-USB-001                              |
| STS-TC-INT-015  | Session Expiry Handling           | FR-AUTH-003, NFR-SEC-002                               |
| STS-TC-INT-016  | API Error Handling                | NFR-USB-001, NFR-REL-001                               |
| STS-TC-INT-017  | Transaction Rollback              | NFR-REL-002                                            |
| STS-TC-INT-018  | CORS Headers                      | NFR-PORT-001                                           |
| STS-TC-INT-019  | Stateless Backend                 | NFR-REL-002, NFR-SCAL-001                              |
| STS-TC-INT-020  | Standard Response Format          | NFR-USB-001                                            |
| STS-TC-INT-021  | Schema Validation                 | BR-ISSUE-001~003, BR-AUTH-001~002                      |
| STS-TC-INT-022  | Service Layer Isolation           | NFR-MAINT-001                                          |
| STS-TC-INT-023  | ORM Cascade Delete                | FR-ISSUE-004, DATA-COMMENT-001                         |
| STS-TC-INT-024  | Session Lifecycle                 | NFR-REL-002                                            |
| STS-TC-INT-025  | RESTful Methods                   | API-AUTH-001, API-ISSUE-001, API-COMMENT-001           |
| STS-TC-INT-026  | Session Expiration                | FR-AUTH-003, NFR-SEC-002                               |
| STS-TC-INT-027  | State Synchronization             | FR-ISSUE-001, FR-ISSUE-003, FR-ISSUE-004               |
| STS-TC-E2E-001  | Registration and Login Flow       | FR-AUTH-001, UI-AUTH-001, UI-AUTH-002                  |
| STS-TC-E2E-002  | Login and Logout Flow             | FR-AUTH-002, FR-AUTH-004, UI-AUTH-001                  |
| STS-TC-E2E-003  | Session Persistence               | FR-AUTH-003, NFR-SEC-002                               |
| STS-TC-E2E-004  | Unauthenticated Access            | FR-AUTH-003, NFR-SEC-003                               |
| STS-TC-E2E-005  | Create Issue Workflow             | FR-ISSUE-001, UI-ISSUE-001, UI-ISSUE-002               |
| STS-TC-E2E-006  | View and Navigate Issues          | FR-ISSUE-002, FR-ISSUE-005, UI-ISSUE-001, UI-ISSUE-002 |
| STS-TC-E2E-007  | Edit Issue Workflow               | FR-ISSUE-003, UI-ISSUE-002, BR-ISSUE-002               |
| STS-TC-E2E-008  | Delete Issue Workflow             | FR-ISSUE-004, UI-ISSUE-002, BR-ISSUE-002               |
| STS-TC-E2E-009  | Filter Issues Workflow            | FR-ISSUE-006, UI-ISSUE-001                             |
| STS-TC-E2E-010  | Search Issues Workflow            | FR-ISSUE-007, UI-ISSUE-001                             |
| STS-TC-E2E-011  | Add Comment Workflow              | FR-COMMENT-001, FR-COMMENT-002, UI-ISSUE-002           |
| STS-TC-E2E-012  | View Comments Workflow            | FR-COMMENT-002, UI-ISSUE-002                           |
| STS-TC-E2E-013  | Validation Error Display          | NFR-USB-001, BR-ISSUE-001, BR-ISSUE-003                |
| STS-TC-E2E-014  | Session Expiry Handling           | FR-AUTH-003, NFR-SEC-002                               |
| STS-TC-E2E-015  | Network Error Handling            | NFR-REL-001, NFR-USB-001                               |
| STS-TC-E2E-016  | Assignee Edit Workflow            | FR-ISSUE-003, UI-ISSUE-002, BR-ISSUE-002               |
| STS-TC-E2E-017  | Combined Filter OR Logic          | FR-ISSUE-006, FR-ISSUE-007, UI-ISSUE-001               |
| STS-TC-E2E-018  | Frontend Cache Invalidation       | FR-ISSUE-003, FR-ISSUE-005, NFR-REL-001                |
| STS-TC-E2E-019  | Auth State Route Protection       | FR-AUTH-003, FR-AUTH-004, UI-AUTH-001                  |
| STS-TC-E2E-020  | Issue Delete Cascade              | FR-ISSUE-004, FR-COMMENT-001, DATA-COMMENT-001         |
| STS-TC-E2E-021  | Cross-User Comment Visibility     | FR-COMMENT-002, UI-ISSUE-002                           |
| STS-TC-UNIT-051 | User Email Validation             | FR-USER-001, BR-USER-001                               |
| STS-TC-UNIT-052 | User Account Status               | FR-USER-005, BR-USER-001                               |
| STS-TC-UNIT-053 | User Service - Create             | FR-USER-001, BR-USER-001, BR-USER-002                  |
| STS-TC-UNIT-054 | User Service - Update Profile     | FR-USER-004, FR-USER-005, BR-USER-001, BR-USER-002     |
| STS-TC-UNIT-055 | User Service - Change Password    | FR-USER-005, BR-USER-001                               |
| STS-TC-UNIT-056 | Authorization Manager - Check     | FR-AUTH-003, FR-USER-004, NFR-SEC-003                  |
| STS-TC-UNIT-057 | Authorization Manager - Ownership | FR-USER-004, FR-USER-006, NFR-SEC-003                  |
| STS-TC-INT-026  | User Profile Update               | FR-USER-004, FR-USER-005, BR-USER-001, BR-USER-002     |
| STS-TC-INT-027  | Password Change                   | FR-USER-005, BR-USER-001                               |
| STS-TC-INT-028  | User Account Deletion             | FR-USER-007, BR-USER-003                               |
| STS-TC-INT-029  | User Listing and Search           | FR-USER-002, FR-USER-003                               |
| STS-TC-INT-030  | Account Status Enforcement        | FR-AUTH-002, FR-USER-005, BR-AUTH-003                  |
| STS-TC-INT-031  | Enhanced Authentication           | FR-AUTH-002, FR-AUTH-003, BR-AUTH-003                  |
| STS-TC-E2E-007  | User Registration with Email      | FR-USER-001, FR-AUTH-001, BR-USER-001                  |
| STS-TC-E2E-008  | User Profile Update Workflow      | FR-USER-004, FR-USER-005, BR-USER-001, BR-USER-002     |
| STS-TC-E2E-009  | Password Change Workflow          | FR-USER-005, BR-USER-001                               |
| STS-TC-E2E-010  | User Account Deletion Workflow    | FR-USER-007, BR-USER-003                               |
| STS-TC-E2E-011  | Account Status Management         | FR-AUTH-002, FR-USER-005, BR-AUTH-003                  |

### 6.2 STS to SDS Traceability

| STS Layer         | Count | Traced SDS Sections                                                                                                              |
| ----------------- | ----- | -------------------------------------------------------------------------------------------------------------------------------- |
| Unit Tests        | 57    | SDS-XCUT-SEC-001, SDS-DES-BE-003/005, SDS-DES-FE-002/003, SDS-ERR-*, SDS-DES-DB-001, SDS-INT-FE-001, SDS-DES-APP-005/006         |
| Integration Tests | 33    | SDS-DES-BE-002, SDS-DES-BE-003, SDS-DES-BE-004, SDS-INT-API-001, SDS-INT-FE-001, SDS-INT-DB-001, SDS-XCUT-*, SDS-DES-APP-005/006 |
| E2E Tests         | 26    | SDS-DES-FE-002, SDS-DES-FE-003, SDS-DES-FE-004, SDS-INT-FE-001, SDS-ERR-*, SDS-XCUT-*, SDS-DES-APP-005/006                       |

### 6.3 Test Coverage Summary

| SRS Category     | Requirements | Unit Tests | Integration Tests | E2E Tests | Total Coverage |
| ---------------- | ------------ | ---------- | ----------------- | --------- | -------------- |
| Authentication   | 4 FRs        | 11         | 7                 | 5         | 100%           |
| Issue Management | 7 FRs        | 17         | 8                 | 9         | 100%           |
| Comments         | 2 FRs        | 8          | 3                 | 4         | 100%           |
| User Management  | 7 FRs        | 7          | 6                 | 5         | 100%           |
| Security         | 4 NFRs       | 8          | 5                 | 3         | 100%           |
| Usability        | 2 NFRs       | 11         | 3                 | 3         | 100%           |
| Reliability      | 2 NFRs       | 3          | 3                 | 3         | 100%           |
| Business Rules   | 8 BRs        | 10         | 7                 | 4         | 100%           |
| Interface Req    | 11 IRs       | 8          | 7                 | 6         | 100%           |

### 6.4 STS to CSS Traceability

This section maps unit tests to CSS structural elements.

| STS ID          | Title                       | CSS Elements Traced |
| --------------- | --------------------------- | ------------------- |
| STS-TC-UNIT-025 | Forbidden Exception         | CL-BE-CORE-003      |
| STS-TC-UNIT-026 | Not Found Exception         | CL-BE-CORE-004      |
| STS-TC-UNIT-027 | Button - Renders Variants   | CL-FE-COMMON-001    |
| STS-TC-UNIT-028 | Button - Click Handler      | CL-FE-COMMON-001    |
| STS-TC-UNIT-029 | Input - Value and Changes   | CL-FE-COMMON-002    |
| STS-TC-UNIT-030 | LoginForm - Submission      | CL-FE-AUTH-001      |
| STS-TC-UNIT-031 | RegisterForm - Password     | CL-FE-AUTH-002      |
| STS-TC-UNIT-032 | IssueList - Renders Issues  | CL-FE-ISSUE-001     |
| STS-TC-UNIT-033 | IssueCard - Display Data    | CL-FE-ISSUE-002     |
| STS-TC-UNIT-034 | IssueDetail - Authorization | CL-FE-ISSUE-003     |
| STS-TC-UNIT-035 | IssueForm - Modes           | CL-FE-ISSUE-004     |
| STS-TC-UNIT-036 | CommentList - Display       | CL-FE-ISSUE-005     |
| STS-TC-UNIT-037 | Auth Service - Login API    | FL-FE-004           |
| STS-TC-UNIT-038 | Issue Service - Create API  | FL-FE-005           |
| STS-TC-UNIT-039 | Comment Service - Create    | FL-FE-006           |
| STS-TC-UNIT-040 | useAuth Hook                | FN-FE-HOOK-001      |
| STS-TC-UNIT-041 | useIssues Hook              | FN-FE-HOOK-002      |
| STS-TC-UNIT-042 | useComments Hook            | FN-FE-HOOK-003      |
| STS-TC-UNIT-043 | User Model - Password       | CL-BE-MODEL-001     |
| STS-TC-UNIT-044 | Issue Model - Defaults      | CL-BE-MODEL-002     |
| STS-TC-UNIT-045 | Comment Model - Relations   | CL-BE-MODEL-003     |
| STS-TC-UNIT-046 | Session Model - Expiration  | CL-BE-MODEL-004     |
| STS-TC-UNIT-047 | Base Service - CRUD         | CL-BE-SERVICE-001   |
| STS-TC-UNIT-048 | Comment Service - List      | CL-BE-SERVICE-004   |
| STS-TC-UNIT-049 | get_db Dependency           | FN-BE-DB-001        |
| STS-TC-UNIT-050 | get_current_user Dependency | FN-BE-CORE-001      |

**CSS Coverage Summary**:

| CSS Category                 | Total Elements | Covered by Unit Tests | Coverage |
| ---------------------------- | -------------- | --------------------- | -------- |
| Frontend Classes (CL-FE-*)   | 9              | 9                     | 100%     |
| Backend Classes (CL-BE-*)    | 9              | 7                     | 78%      |
| Frontend Functions (FN-FE-*) | 7              | 3                     | 43%      |
| Backend Functions (FN-BE-*)  | 9              | 2                     | 22%      |
| Frontend Files (FL-FE-*)     | 8              | 3                     | 38%      |
| Backend Files (FL-BE-*)      | 20             | 0                     | 0%       |

**Note**: Frontend functions and backend files are primarily covered by integration and E2E tests rather than unit tests.

### 6.5 STS to CAS Traceability (Integration Tests)

This section maps integration tests to CAS architecture constraints.

| STS ID         | Title                      | CAS Elements Traced     |
| -------------- | -------------------------- | ----------------------- |
| STS-TC-INT-001 | User Registration Flow     | CAS-DC-001, CAS-DC-002  |
| STS-TC-INT-002 | User Login Flow            | CAS-DC-001, CAS-DC-002  |
| STS-TC-INT-003 | Session Validation         | CAS-DC-001, CAS-INT-006 |
| STS-TC-INT-004 | User Logout Flow           | CAS-DC-001              |
| STS-TC-INT-005 | Create Issue Authorization | CAS-TC-005              |
| STS-TC-INT-006 | List Issues Filters        | CAS-INT-001             |
| STS-TC-INT-007 | Get Issue Details          | CAS-INT-001             |
| STS-TC-INT-008 | Update Issue Authorization | CAS-TC-005              |
| STS-TC-INT-009 | Delete Issue Authorization | CAS-TC-005              |
| STS-TC-INT-010 | Add Comment                | CAS-INT-001             |
| STS-TC-INT-011 | Get Comments               | CAS-INT-001             |
| STS-TC-INT-012 | Login Page Integration     | CAS-IC-003              |
| STS-TC-INT-013 | Issue List Integration     | CAS-IC-003              |
| STS-TC-INT-014 | Create Issue Integration   | CAS-IC-003              |
| STS-TC-INT-015 | Session Expiry Handling    | CAS-IC-004              |
| STS-TC-INT-016 | API Error Handling         | CAS-DC-003, CAS-INT-001 |
| STS-TC-INT-017 | Transaction Rollback       | CAS-IC-005              |
| STS-TC-INT-018 | CORS Headers               | CAS-IC-002              |
| STS-TC-INT-019 | Stateless Backend          | CAS-AC-003              |
| STS-TC-INT-020 | Standard Response Format   | CAS-INT-001             |
| STS-TC-INT-021 | Schema Validation          | CAS-DC-004, CAS-INT-002 |
| STS-TC-INT-022 | Service Layer Isolation    | CAS-AC-002, CAS-AC-006  |
| STS-TC-INT-023 | ORM Cascade Delete         | CAS-AC-007, CAS-INT-005 |
| STS-TC-INT-024 | Session Lifecycle          | CAS-INT-006, CAS-IC-005 |
| STS-TC-INT-025 | RESTful Methods            | CAS-IC-001              |
| STS-TC-INT-026 | Session Expiration         | CAS-DC-001              |
| STS-TC-INT-027 | State Synchronization      | CAS-AC-005, CAS-DC-005  |

**CAS Coverage Summary for Integration Tests**:

| CAS Category             | Total Constraints | Covered by INT Tests | Coverage |
| ------------------------ | ----------------- | -------------------- | -------- |
| Architecture Constraints | 7                 | 4                    | 57%      |
| Design Constraints       | 5                 | 4                    | 80%      |
| Technology Constraints   | 6                 | 1                    | 17%      |
| Integration Constraints  | 5                 | 5                    | 100%     |
| Interface Architecture   | 6                 | 4                    | 67%      |

**Note**: Technology Constraints (CAS-TC-*) are primarily verified through static analysis and unit tests rather than integration tests.

### 6.6 STS to CIS Traceability (E2E Tests)

This section maps E2E tests to CIS conceptual decisions.

| STS ID         | Title                          | CIS Decisions Traced                   |
| -------------- | ------------------------------ | -------------------------------------- |
| STS-TC-E2E-001 | Registration and Login Flow    | DC-AUTH-001, DC-AUTH-002               |
| STS-TC-E2E-002 | Login and Logout Flow          | DC-AUTH-001                            |
| STS-TC-E2E-003 | Session Persistence            | DC-AUTH-001                            |
| STS-TC-E2E-004 | Unauthenticated Access         | DC-STATE-002                           |
| STS-TC-E2E-005 | Create Issue Workflow          | DC-ISSUE-001, DC-ISSUE-002             |
| STS-TC-E2E-006 | View and Navigate Issues       | DC-STATE-001                           |
| STS-TC-E2E-007 | Edit Issue Workflow            | DC-ISSUE-001, DC-ISSUE-003             |
| STS-TC-E2E-008 | Delete Issue Workflow          | DC-ISSUE-003, DC-DATA-002              |
| STS-TC-E2E-009 | Filter Issues Workflow         | DC-ISSUE-001, DC-ISSUE-004             |
| STS-TC-E2E-010 | Search Issues Workflow         | DC-ISSUE-004                           |
| STS-TC-E2E-011 | Add Comment Workflow           | DC-COMMENT-001                         |
| STS-TC-E2E-012 | View Comments Workflow         | DC-COMMENT-001, DC-COMMENT-002         |
| STS-TC-E2E-013 | Validation Error Display       | DC-ERROR-001, DC-ERROR-002             |
| STS-TC-E2E-014 | Session Expiry Handling        | DC-ERROR-003                           |
| STS-TC-E2E-015 | Network Error Handling         | DC-ERROR-001                           |
| STS-TC-E2E-016 | Assignee Edit Workflow         | DC-ISSUE-003                           |
| STS-TC-E2E-017 | Combined Filter OR Logic       | DC-ISSUE-004                           |
| STS-TC-E2E-018 | Frontend Cache Invalidation    | DC-STATE-001                           |
| STS-TC-E2E-019 | Auth State Route Protection    | DC-STATE-002                           |
| STS-TC-E2E-020 | Issue Delete Cascade           | DC-COMMENT-001, DC-DATA-002            |
| STS-TC-E2E-021 | Cross-User Comment Visibility  | DC-COMMENT-002                         |
| STS-TC-E2E-007 | User Registration with Email   | DC-AUTH-001, DC-AUTH-002, DC-USER-001  |
| STS-TC-E2E-008 | User Profile Update Workflow   | DC-USER-002, DC-AUTH-003, DC-ERROR-002 |
| STS-TC-E2E-009 | Password Change Workflow       | DC-USER-003, DC-AUTH-002, DC-ERROR-003 |
| STS-TC-E2E-010 | User Account Deletion Workflow | DC-USER-005, DC-DATA-002, DC-ERROR-001 |
| STS-TC-E2E-011 | Account Status Management      | DC-USER-004, DC-AUTH-003, DC-STATE-002 |

**CIS Coverage Summary for E2E Tests**:

| CIS Category               | Total Decisions | Covered by E2E Tests | Coverage |
| -------------------------- | --------------- | -------------------- | -------- |
| Authentication Decisions   | 3               | 3                    | 100%     |
| Issue Management Decisions | 4               | 4                    | 100%     |
| Comment Decisions          | 2               | 2                    | 100%     |
| User Management Decisions  | 5               | 5                    | 100%     |
| State Management Decisions | 2               | 2                    | 100%     |
| Data Integrity Decisions   | 2               | 2                    | 100%     |
| Error Handling Decisions   | 3               | 3                    | 100%     |

**Note**: All CIS conceptual decisions are now covered by E2E tests, providing complete end-to-end validation of implementation guidance.

---

## Appendix A. Traceability Policy (Informative)

> This appendix defines how this STS participates in
> traceability, verification, and reporting pipelines.

### A.1 Trace Enablement

Each test case includes a **TRACE** section with:
- SRS: References to satisfied Software Requirements Specification items
- SDS: References to satisfied Software Design Specification items
- CSS: References to tested Coding Structure Specification elements (for unit tests)
- CAS: References to verified Coding Architecture Specification constraints (for integration tests)
- CIS: References to validated Conceptual Implementation Specification decisions (for E2E tests)

### A.2 Trace Scope

Traceability is maintained at six levels:
1. **Test Case to SRS**: Each test case traces to specific functional requirements
2. **Test Case to SDS**: Each test case traces to specific design components
3. **Test Case to CSS**: Unit tests trace to specific structural elements (classes, functions, files)
4. **Test Case to CAS**: Integration tests trace to specific architecture constraints
5. **Test Case to CIS**: E2E tests trace to specific conceptual decisions
6. **Test Layer to SDS/CSS/CAS/CIS**: Each test layer traces to relevant specification sections

### A.3 Partial Trace and Exceptions

All test cases maintain 100% traceability to SRS and SDS. Unit tests maintain traceability to CSS structural elements. Integration tests maintain traceability to CAS architecture constraints. E2E tests maintain traceability to CIS conceptual decisions. No exceptions exist.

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
- Same ID number may exist across layers (e.g., STS-TC-UNIT-001, STS-TC-INT-001, STS-TC-E2E-001)

**Examples**:
- STS-TC-UNIT-001: Test password hashing function
- STS-TC-INT-001: Test user registration API flow
- STS-TC-E2E-001: Test complete registration workflow

---

## Appendix C. Methodology Compatibility Notes (Informative)

- This STS structure is compatible with TDD, BDD, and ATDD workflows.
- Given / When / Then semantics are supported through structured fields.
- Methodology usage does not alter document authority or governance.

---

## Appendix D. Notes

**Test Execution Order**:
- Unit tests should run first (fastest)
- Integration tests should run second
- E2E tests should run last (slowest)

**Test Data Management**:
- Each test should create its own test data
- Tests should not depend on execution order
- Test data should be cleaned up after each test

**Test Maintenance**:
- Update tests when requirements change
- Remove tests for deprecated features
- Keep test names descriptive and aligned with functionality

**STS Version History**:
- Version 1.4: Added 21 user management tests (7 unit, 6 integration, 5 E2E) and enhanced authentication tests with account status validation
- Version 1.3: Added 6 new E2E tests based on CIS (s05-cis)
- Version 1.2: Added 10 new integration tests based on CAS (s04-cas)
- Version 1.1: Added 26 new unit tests based on CSS (s06-css)
- Version 1.0: Initial STS for Issue System

**Key Changes from Version 1.3**:
- Added User Management Unit Tests (STS-TC-UNIT-051 through STS-TC-UNIT-057)
- Added User Management Integration Tests (STS-TC-INT-026 through STS-TC-INT-031)
- Added User Management E2E Tests (STS-TC-E2E-007 through STS-TC-E2E-011)
- Enhanced existing authentication tests with account status validation
- Updated test coverage summary to include user management requirements
- Enhanced traceability to SDS v2.1 design components

**User Management Test Coverage**:
- User CRUD operations (Create, Read, Update, Delete)
- Email validation and uniqueness enforcement
- Account status management and enforcement
- Password change with current password verification
- Authorization and permission checks
- Data retention policies for account deletion
- Administrative functions for user management

---

**END OF STS DOCUMENT**

---
