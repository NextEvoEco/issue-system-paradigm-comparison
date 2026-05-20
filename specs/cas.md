---
id: s04-cas
document: Coding Architecture Specification (CAS)
version: 1.0
status: Draft
author: Spark Tsai
created: 2026-05-17
updated: 2026-05-17
srs_version: 1.0
srs_id: s01-srs
sds_version: 1.0
sds_id: s02-sds
sts_version: 1.0
sts_id: s03-sts
---

# Coding Architecture Specification (CAS)

> This document defines **structural architecture constraints** for implementation artifacts.
>
> It specifies **architectural rules and constraints** that must be followed during code generation
> and implementation, ensuring consistency with the design specification (SDS) and testable by the test specification (STS).

---

## Change History

| Version | Date       | Author     | Description                  |
| ------- | ---------- | ---------- | ---------------------------- |
| 1.0     | 2026-05-17 | Spark Tsai | Initial CAS for Issue System |

---

## 1. Introduction

### 1.1 Purpose

This Coding Architecture Specification (CAS) document defines the structural architecture constraints that must be followed during implementation of the Issue Management System. It translates the design decisions from the SDS into concrete coding rules and constraints that guide code generation and development.

### 1.2 Scope

The CAS covers:
- **Architecture Constraints**: High-level structural rules for system architecture
- **Design Constraints**: Design patterns and implementation approaches
- **Technology Constraints**: Technology-specific coding standards
- **Integration Constraints**: Rules for component integration
- **Interface Architecture**: API and component interface constraints

### 1.3 Definitions, Acronyms, Abbreviations

| Term | Description                         |
| ---- | ----------------------------------- |
| CAS  | Coding Architecture Specification   |
| SRS  | Software Requirements Specification |
| SDS  | Software Design Specification       |
| STS  | Software Test Specification         |
| AC   | Architecture Constraint             |
| DC   | Design Constraint                   |
| TC   | Technology Constraint               |
| IC   | Integration Constraint              |
| INT  | Interface Architecture              |

### 1.4 References

| Document      | Location                           |
| ------------- | ---------------------------------- |
| SRS v1.0      | specs/srs.md                       |
| SDS v1.0      | specs/sds.md                       |
| STS v1.0      | specs/sts.md                       |
| Configuration | skills/contract-coding/config.yaml |

### 1.5 Document Overview

This document is organized into seven main sections:
1. Introduction - Purpose, scope, and terminology
2. Architecture Constraints - High-level structural rules
3. Design Constraints - Design patterns and approaches
4. Technology Constraints - Technology-specific standards
5. Integration Constraints - Component integration rules
6. Interface Architecture - API and component interfaces
7. Traceability Matrix - Mapping to SRS, SDS, and STS

---

## 2. Architecture Constraints

> Architecture Constraints define high-level structural rules that govern the overall system architecture.

### 2.1 System Architecture

#### CAS-AC-001: Separated Frontend/Backend Architecture

**CONSTRAINT**
The system MUST implement a separated frontend/backend architecture with independent deployment capability.

**RULES**
- Frontend and backend MUST be in separate directories
- Frontend MUST NOT directly access the database
- Backend MUST NOT contain UI rendering logic
- Communication MUST occur only via RESTful API
- Each layer MUST be independently deployable

**ENFORCEMENT**
- Directory structure separation: `src/frontend/` and `src/backend/`
- No direct database imports in frontend code
- No UI components in backend code
- API-based communication only

**TRACE**
- SRS: NFR-PORT-001, SRS Section 2.1
- SDS: SDS-OVW-001, SDS-OVW-003
- STS: All integration and E2E tests

---

#### CAS-AC-002: Layered Architecture

**CONSTRAINT**
Each side (frontend and backend) MUST implement a layered architecture with clear separation of concerns.

**RULES**
- **Frontend layers**: Views → Components → Services → State
- **Backend layers**: API → Services → Data Access → Database
- Each layer MUST only interact with adjacent layers
- Upper layers MUST NOT bypass intermediate layers
- Business logic MUST reside in service layer, not in API routes or components

**ENFORCEMENT**
- Import analysis to verify layer adjacency
- No direct data access from API routes or UI components
- Service layer must contain all business logic
- State management must be isolated in designated layer

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-DES-FE-001, SDS-DES-BE-001, SDS-DES-BE-003
- STS: STS-TC-UNIT-017 to STS-TC-UNIT-021, STS-TC-INT-005 to STS-TC-INT-011

---

#### CAS-AC-003: Stateless Backend Design

**CONSTRAINT**
The backend MUST be stateless except for session management.

**RULES**
- No application-level state storage
- No in-memory user data storage between requests
- All persistent state MUST be in database
- Session data is the only allowed server-side state
- Each request MUST be independently authenticable

**ENFORCEMENT**
- No global mutable state variables
- No in-memory caches of user data
- All user data retrieved from database per request
- Session storage limited to authentication data only

**TRACE**
- SRS: SRS Section 2.5
- SDS: SDS-DES-BE-004, SDS-DES-BE-005
- STS: STS-TC-INT-002, STS-TC-INT-003, STS-TC-E2E-003

---

### 2.2 Frontend Architecture

#### CAS-AC-004: Component-Based Architecture

**CONSTRAINT**
The frontend MUST implement a component-based architecture with reusable, composable components.

**RULES**
- Components MUST be single-purpose
- Components MUST accept data via props
- Components MUST communicate events via callbacks
- Components MUST NOT directly access global state
- Shared components MUST be in `components/common/`

**ENFORCEMENT**
- Component files contain single component definition
- No direct imports of store/state in components (use hooks)
- Props interfaces must be explicitly defined
- Event handlers passed as props only

**TRACE**
- SRS: NFR-MAINT-001, NFR-USB-001
- SDS: SDS-DES-FE-002
- STS: STS-TC-UNIT-012 to STS-TC-UNIT-016

---

#### CAS-AC-005: Single Source of Truth for State

**CONSTRAINT**
Application state MUST have a single source of truth managed by React Context API.

**RULES**
- State MUST be managed through Context + useReducer
- No component-level duplication of global state
- State updates MUST go through defined actions
- No direct state mutation outside reducers
- Async state operations MUST use thunks/action creators

**ENFORCEMENT**
- State accessed via custom hooks only
- Reducers must be pure functions
- No this.state in functional components
- All state updates dispatched as actions

**TRACE**
- SRS: FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-FE-003
- STS: STS-TC-UNIT-012 to STS-TC-UNIT-014, STS-TC-INT-013

---

### 2.3 Backend Architecture

#### CAS-AC-006: Service Layer Pattern

**CONSTRAINT**
Business logic MUST be encapsulated in service layer classes.

**RULES**
- All business operations MUST go through service classes
- API routes MUST delegate to services
- Services MUST handle transaction boundaries
- Services MUST be testable in isolation
- Services MUST NOT depend on HTTP layer

**ENFORCEMENT**
- API routes contain only request/response handling
- Business rules implemented in service methods
- Service classes accept database session as parameter
- Services have no FastAPI-specific imports

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-DES-BE-003
- STS: STS-TC-UNIT-017 to STS-TC-UNIT-021, STS-TC-INT-005 to STS-TC-INT-011

---

#### CAS-AC-007: Repository Pattern for Data Access

**CONSTRAINT**
Data access MUST be abstracted through SQLAlchemy ORM models.

**RULES**
- Database operations MUST use SQLAlchemy models
- No raw SQL queries in service or API layer
- Database session management MUST use dependency injection
- Transactions MUST be managed at service layer
- Cascade rules MUST be defined at model level

**ENFORCEMENT**
- All database operations through SQLAlchemy session
- Model classes define all table relationships
- Foreign keys defined in model, not in queries
- Transaction commit/rollback in service methods

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-BE-004, SDS-DES-DB-001
- STS: STS-TC-INT-017, STS-TC-INT-009

---

## 3. Design Constraints

> Design Constraints define specific design patterns and implementation approaches that must be followed.

### 3.1 Authentication Design

#### CAS-DC-001: Session-Based Authentication

**CONSTRAINT**
Authentication MUST use session-based approach with HttpOnly cookies.

**RULES**
- Session tokens stored in HttpOnly cookies
- No JWT or token-based authentication
- Session data stored in database
- Session validation on every protected request
- Session expiry MUST be enforced

**ENFORCEMENT**
- Cookie configuration: HttpOnly=True, Secure=True (production)
- Session model with token and expiration
- get_current_user dependency on all protected routes
- Session validation returns User or raises exception

**TRACE**
- SRS: FR-AUTH-001 to FR-AUTH-004, NFR-SEC-002
- SDS: SDS-DES-BE-005, SDS-XCUT-SEC-001
- STS: STS-TC-INT-001 to STS-TC-INT-004, STS-TC-E2E-001 to STS-TC-E2E-004

---

#### CAS-DC-002: Password Hashing Requirement

**CONSTRAINT**
Passwords MUST be hashed using bcrypt with salt before storage.

**RULES**
- Plain text passwords MUST NEVER be stored
- Hashing MUST use bcrypt with automatic salt generation
- Password verification MUST use constant-time comparison
- Password length MUST be validated before hashing

**ENFORCEMENT**
- password_hash column in users table
- hash_password() function using bcrypt
- verify_password() function using bcrypt
- Validation before hashing (min 8 characters)

**TRACE**
- SRS: FR-AUTH-001, NFR-SEC-001
- SDS: SDS-XCUT-SEC-001
- STS: STS-TC-UNIT-001, STS-TC-INT-001

---

### 3.2 Error Handling Design

#### CAS-DC-003: Exception-Based Error Handling

**CONSTRAINT**
Errors MUST be handled through custom exception classes with HTTP status mapping.

**RULES**
- Custom exceptions for each error type
- Global exception handler for all exceptions
- Consistent error response format
- HTTP status codes mapped to exception types
- Detailed errors logged, safe messages returned to client

**ENFORCEMENT**
- Exception base class with status_code field
- Specific exceptions: Validation, Unauthorized, Forbidden, NotFound
- Global handler converts exceptions to JSON responses
- Error messages sanitized for client consumption

**TRACE**
- SRS: NFR-USB-001, NFR-REL-001
- SDS: SDS-ERR-FE-001, SDS-ERR-BE-001, SDS-ERR-DB-001
- STS: STS-TC-UNIT-022 to STS-TC-UNIT-024, STS-TC-INT-016, STS-TC-E2E-013

---

### 3.3 Validation Design

#### CAS-DC-004: Schema-Based Validation

**CONSTRAINT**
Input validation MUST use declarative schemas on both frontend and backend.

**RULES**
- **Backend**: Pydantic schemas for all API inputs
- **Frontend**: TypeScript interfaces and validation functions
- Validation MUST occur before business logic
- Validation errors MUST return specific field-level messages
- No SQL injection possible through validated inputs

**ENFORCEMENT**
- All API endpoints use Pydantic request models
- All form fields have validation rules
- Database queries use parameterized queries only
- User inputs never concatenated into SQL

**TRACE**
- SRS: BR-ISSUE-001 to BR-ISSUE-003, BR-AUTH-001, BR-AUTH-002
- SDS: SDS-XCUT-VAL-001
- STS: STS-TC-UNIT-003 to STS-TC-UNIT-010, STS-TC-INT-001, STS-TC-E2E-013

---

### 3.4 State Management Design

#### CAS-DC-005: Reducer Pattern for State Updates

**CONSTRAINT**
All state updates MUST follow the reducer pattern with immutable updates.

**RULES**
- State updates MUST return new state objects
- No direct mutation of existing state
- Reducers MUST be pure functions
- Each action MUST have a type and optional payload
- State shape MUST be predictable and traceable

**ENFORCEMENT**
- Reducers use spread operator for updates
- No Array.push(), Object.assign() in reducers
- Reducers have no side effects
- State changes logged via middleware (optional)

**TRACE**
- SRS: FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-FE-003
- STS: STS-TC-UNIT-012 to STS-TC-UNIT-014

---

## 4. Technology Constraints

> Technology Constraints define technology-specific coding standards and conventions.

### 4.1 Frontend Technology Constraints

#### CAS-TC-001: TypeScript Strict Mode

**CONSTRAINT**
TypeScript MUST be configured with strict mode enabled.

**RULES**
- strict: true in tsconfig.json
- No implicit any types
- All function parameters must have explicit types
- All function return types must be explicit or inferred
- No type assertions unless absolutely necessary

**ENFORCEMENT**
- tsconfig.json contains `"strict": true`
- All component props have interfaces
- All API service methods have typed signatures
- TSC compilation fails on type errors

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-OVW-002, SDS-DES-FE-001
- STS: All frontend unit tests

---

#### CAS-TC-002: React Functional Components

**CONSTRAINT**
All React components MUST be functional components with hooks.

**RULES**
- No class components
- Hooks for state and side effects
- Custom hooks for reusable logic
- Props destructured in parameters
- Early returns for conditional rendering

**ENFORCEMENT**
- All components defined as functions
- No this keyword in components
- useState, useEffect, useContext hooks used
- Custom hooks in hooks/ directory

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-DES-FE-002
- STS: STS-TC-UNIT-012 to STS-TC-UNIT-016

---

#### CAS-TC-003: CSS Through Tailwind

**CONSTRAINT**
All styling MUST use Tailwind CSS utility classes.

**RULES**
- No custom CSS files except global overrides
- No inline styles except for dynamic values
- Component styling via Tailwind classes
- Responsive design using Tailwind breakpoints
- Dark mode support via Tailwind (optional)

**ENFORCEMENT**
- Tailwind classes in className props
- No <style> tags in components
- Global CSS limited to base styles
- Tailwind configuration in tailwind.config.js

**TRACE**
- SRS: NFR-USB-002
- SDS: SDS-OVW-002
- STS: STS-TC-E2E-005 to STS-TC-E2E-012

---

### 4.2 Backend Technology Constraints

#### CAS-TC-004: Python Type Hints

**CONSTRAINT**
All Python functions MUST use type hints.

**RULES**
- All function parameters have type hints
- All function return types are specified
- Complex types use typing module (List, Optional, etc.)
- Pydantic models for API schemas
- Type checking with mypy (optional)

**ENFORCEMENT**
- All service methods have type hints
- All API route parameters have type hints
- Pydantic models define request/response schemas
- No untyped function signatures

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-DES-BE-001, SDS-DES-BE-003
- STS: All backend unit tests

---

#### CAS-TC-005: FastAPI Dependency Injection

**CONSTRAINT**
All dependencies MUST be injected using FastAPI's dependency system.

**RULES**
- Database session via Depends(get_db)
- Current user via Depends(get_current_user)
- No global database sessions
- No global user state
- Dependencies are testable and mockable

**ENFORCEMENT**
- API routes use Depends() for all dependencies
- get_db() yields database session
- get_current_user() validates session and returns User
- No direct SessionLocal() calls in route handlers

**TRACE**
- SRS: NFR-SEC-003, NFR-REL-002
- SDS: SDS-DES-BE-002, SDS-DES-BE-004
- STS: STS-TC-INT-005 to STS-TC-INT-011

---

#### CAS-TC-006: SQLAlchemy ORM

**CONSTRAINT**
All database operations MUST use SQLAlchemy ORM models.

**RULES**
- Tables defined as SQLAlchemy model classes
- Relationships defined as SQLAlchemy relationships
- Queries built using ORM query API
- No raw SQL except for complex queries (documented)
- Database session managed via context manager

**ENFORCEMENT**
- Models inherit from Base
- All columns have type and constraints
- Foreign keys defined as relationships
- Queries use session.query(Model) syntax

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-BE-004, SDS-DES-DB-001
- STS: STS-TC-INT-017

---

## 5. Integration Constraints

> Integration Constraints define rules for how components interact and integrate with each other.

### 5.1 API Integration

#### CAS-IC-001: RESTful API Conventions

**CONSTRAINT**
All API endpoints MUST follow RESTful conventions.

**RULES**
- GET for retrieval (no side effects)
- POST for creation
- PUT/PATCH for updates
- DELETE for deletion
- Noun-based resource paths (/api/issues, /api/auth)
- Plural nouns for collections
- HTTP status codes follow semantic meaning

**ENFORCEMENT**
- Route definitions follow pattern
- No GET requests for state changes
- No POST requests for retrieval
- Appropriate status codes (200, 201, 204, 400, 401, 403, 404, 409, 500)

**TRACE**
- SRS: API-AUTH-001, API-ISSUE-001, API-COMMENT-001
- SDS: SDS-INT-API-001
- STS: STS-TC-INT-005 to STS-TC-INT-011

---

#### CAS-IC-002: CORS Configuration

**CONSTRAINT**
CORS MUST be properly configured for cross-origin requests.

**RULES**
- Frontend origin explicitly allowed
- Credentials (cookies) enabled
- Specific HTTP methods allowed
- Specific headers allowed
- No wildcard (*) in production when credentials enabled

**ENFORCEMENT**
- CORSMiddleware configured with specific origins
- allow_credentials=True
- allow_methods=["GET", "POST", "PUT", "DELETE"]
- Frontend URL in allowed origins list

**TRACE**
- SRS: NFR-PORT-001
- SDS: SDS-XCUT-CORS-001
- STS: STS-TC-INT-012 to STS-TC-INT-015

---

### 5.2 Frontend-Backend Integration

#### CAS-IC-003: Axios Client Configuration

**CONSTRAINT**
Frontend MUST use configured Axios client for all API requests.

**RULES**
- Single axios instance for all requests
- Base URL configured from environment
- Credentials (cookies) enabled
- Request/response interceptors for auth and errors
- Automatic 401 handling with redirect to login

**ENFORCEMENT**
- api.ts exports configured axios instance
- withCredentials: true in axios config
- API_BASE_URL from environment variable
- Interceptors handle auth headers and errors

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002
- SDS: SDS-INT-FE-001, SDS-ERR-FE-001
- STS: STS-TC-UNIT-015, STS-TC-UNIT-016, STS-TC-INT-012 to STS-TC-INT-015

---

#### CAS-IC-004: Error Response Handling

**CONSTRAINT**
Frontend MUST handle all API error responses consistently.

**RULES**
- 401 responses trigger logout and redirect
- 403 responses show permission error
- 404 responses show not found error
- Validation errors (400) show field-level messages
- 500 responses show generic error message
- Network errors show retry message

**ENFORCEMENT**
- Error interceptor in axios client
- Error state in global store
- Error components for display
- User-friendly error messages

**TRACE**
- SRS: NFR-USB-001, NFR-REL-001
- SDS: SDS-ERR-FE-001, SDS-INT-API-001
- STS: STS-TC-INT-016, STS-TC-E2E-013, STS-TC-E2E-015

---

### 5.3 Database Integration

#### CAS-IC-005: Database Transaction Management

**CONSTRAINT**
All multi-step operations MUST be wrapped in database transactions.

**RULES**
- Service methods manage transaction boundaries
- Successful operations commit transaction
- Failed operations rollback transaction
- No partial updates allowed
- Database session lifetime scoped to request

**ENFORCEMENT**
- get_db() dependency manages session lifecycle
- try/except/finally blocks in service methods
- db.commit() on success, db.rollback() on failure
- No automatic commit mode

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-BE-004, SDS-ERR-DB-001
- STS: STS-TC-INT-017

---

## 6. Interface Architecture

> Interface Architecture defines the structure and constraints of API and component interfaces.

### 6.1 API Interface Architecture

#### CAS-INT-001: Standardized Response Format

**CONSTRAINT**
All API responses MUST follow a consistent format.

**RULES**
- Success responses contain data and status
- Error responses contain error object and status
- Response format is predictable and parseable
- Metadata (pagination, etc.) included in response

**RESPONSE_FORMATS**:
```typescript
// Success Response
{
  "data": <response_data>,
  "status": "success"
}

// Error Response
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human readable message",
    "details": <optional_additional_info>
  },
  "status": "error"
}
```

**ENFORCEMENT**
- All endpoints return consistent structure
- Response models defined in Pydantic schemas
- Error handler enforces error format

**TRACE**
- SRS: NFR-USB-001
- SDS: SDS-INT-API-001
- STS: STS-TC-INT-016

---

#### CAS-INT-002: Request Schema Definition

**CONSTRAINT**
All API request bodies MUST be defined in Pydantic schemas.

**RULES**
- Create schemas for POST requests
- Update schemas for PUT/PATCH requests
- Field validation in schema definitions
- Optional vs required fields explicit
- Default values defined in schemas

**ENFORCEMENT**
- All endpoints use Pydantic models for request bodies
- Field validators for custom validation
- Type coercion handled by Pydantic
- Validation errors returned with field names

**TRACE**
- SRS: BR-ISSUE-001 to BR-ISSUE-003, BR-AUTH-001, BR-AUTH-002
- SDS: SDS-XCUT-VAL-001
- STS: STS-TC-UNIT-003 to STS-TC-UNIT-010, STS-TC-INT-001

---

### 6.2 Frontend Component Interface Architecture

#### CAS-INT-003: Component Props Interface

**CONSTRAINT**
All React components MUST have explicitly defined props interfaces.

**RULES**
- Props defined as TypeScript interface
- Required vs optional props explicit
- Event handlers typed correctly
- Children prop typed if used
- No any types in props

**ENFORCEMENT**
- Each component exports Props interface
- Props destructured with types
- Component function typed with FC<Props>
- Default values for optional props

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-DES-FE-002
- STS: All frontend unit tests

---

#### CAS-INT-004: Service Interface Definition

**CONSTRAINT**
All service modules MUST have explicitly defined interfaces.

**RULES**
- Service functions have typed signatures
- Return types explicitly defined
- Parameter types match API contracts
- Async functions return Promises
- Error types documented

**ENFORCEMENT**
- Service methods typed with parameter and return types
- API response types imported
- Error handling consistent
- No untyped API calls

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-INT-FE-001
- STS: STS-TC-UNIT-015, STS-TC-UNIT-016

---

### 6.3 Database Interface Architecture

#### CAS-INT-005: ORM Model Definition

**CONSTRAINT**
All database tables MUST be defined as SQLAlchemy ORM models.

**RULES**
- Models inherit from declarative base
- All columns have type and constraints
- Relationships defined with foreign keys
- Cascade rules defined on relationships
- Indexes defined for performance

**ENFORCEMENT**
- Model classes in models/ directory
- __tablename__ attribute defined
- Column types match database schema
- Relationships use relationship() function

**TRACE**
- SRS: DATA-ISSUE-001, DATA-USER-001, DATA-COMMENT-001
- SDS: SDS-DES-DB-001, SDS-DES-DB-002
- STS: STS-TC-INT-009, STS-TC-INT-017

---

#### CAS-INT-006: Session Management Interface

**CONSTRAINT**
Database session management MUST use dependency injection pattern.

**RULES**
- get_db() function yields database session
- Session automatically closed after request
- Transaction managed by service layer
- No manual session.close() in routes
- Session scope limited to single request

**ENFORCEMENT**
- get_db() dependency in all routes needing database
- try/finally in get_db() for cleanup
- Services accept db as parameter
- No global session objects

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-BE-004, SDS-INT-DB-001
- STS: STS-TC-INT-017

---

## 7. Traceability Matrix

### 7.1 CAS to SRS Traceability

| CAS ID      | Description                  | Satisfied SRS IDs                               |
| ----------- | ---------------------------- | ----------------------------------------------- |
| CAS-AC-001  | Separated Architecture       | NFR-PORT-001, SRS 2.1                           |
| CAS-AC-002  | Layered Architecture         | NFR-MAINT-001                                   |
| CAS-AC-003  | Stateless Backend            | SRS 2.5                                         |
| CAS-AC-004  | Component-Based Frontend     | NFR-MAINT-001, NFR-USB-001                      |
| CAS-AC-005  | Single Source of Truth       | FR-ISSUE-006, FR-ISSUE-007                      |
| CAS-AC-006  | Service Layer Pattern        | NFR-MAINT-001                                   |
| CAS-AC-007  | Repository Pattern           | NFR-REL-002                                     |
| CAS-DC-001  | Session-Based Auth           | FR-AUTH-001~004, NFR-SEC-002                    |
| CAS-DC-002  | Password Hashing             | FR-AUTH-001, NFR-SEC-001                        |
| CAS-DC-003  | Exception-Based Errors       | NFR-USB-001, NFR-REL-001                        |
| CAS-DC-004  | Schema-Based Validation      | BR-ISSUE-001~003, BR-AUTH-001~002               |
| CAS-DC-005  | Reducer Pattern              | FR-ISSUE-006, FR-ISSUE-007                      |
| CAS-TC-001  | TypeScript Strict Mode       | NFR-MAINT-001                                   |
| CAS-TC-002  | React Functional Components  | NFR-MAINT-001                                   |
| CAS-TC-003  | Tailwind CSS                 | NFR-USB-002                                     |
| CAS-TC-004  | Python Type Hints            | NFR-MAINT-001                                   |
| CAS-TC-005  | FastAPI Dependencies         | NFR-SEC-003, NFR-REL-002                        |
| CAS-TC-006  | SQLAlchemy ORM               | NFR-REL-002                                     |
| CAS-IC-001  | RESTful API                  | API-AUTH-001, API-ISSUE-001, API-COMMENT-001    |
| CAS-IC-002  | CORS Configuration           | NFR-PORT-001                                    |
| CAS-IC-003  | Axios Client                 | FR-AUTH-003, NFR-SEC-002                        |
| CAS-IC-004  | Error Response Handling      | NFR-USB-001, NFR-REL-001                        |
| CAS-IC-005  | Database Transactions        | NFR-REL-002                                     |
| CAS-INT-001 | Standard Response Format     | NFR-USB-001                                     |
| CAS-INT-002 | Request Schema Definition    | BR-ISSUE-001~003, BR-AUTH-001~002               |
| CAS-INT-003 | Component Props Interface    | NFR-MAINT-001                                   |
| CAS-INT-004 | Service Interface            | NFR-MAINT-001                                   |
| CAS-INT-005 | ORM Model Definition         | DATA-ISSUE-001, DATA-USER-001, DATA-COMMENT-001 |
| CAS-INT-006 | Session Management Interface | NFR-REL-002                                     |

### 7.2 CAS to SDS Traceability

| CAS ID      | Description                  | Satisfied SDS IDs                              |
| ----------- | ---------------------------- | ---------------------------------------------- |
| CAS-AC-001  | Separated Architecture       | SDS-OVW-001, SDS-OVW-003                       |
| CAS-AC-002  | Layered Architecture         | SDS-DES-FE-001, SDS-DES-BE-001, SDS-DES-BE-003 |
| CAS-AC-003  | Stateless Backend            | SDS-DES-BE-004, SDS-DES-BE-005                 |
| CAS-AC-004  | Component-Based Frontend     | SDS-DES-FE-002                                 |
| CAS-AC-005  | Single Source of Truth       | SDS-DES-FE-003                                 |
| CAS-AC-006  | Service Layer Pattern        | SDS-DES-BE-003                                 |
| CAS-AC-007  | Repository Pattern           | SDS-DES-BE-004, SDS-DES-DB-001                 |
| CAS-DC-001  | Session-Based Auth           | SDS-DES-BE-005, SDS-XCUT-SEC-001               |
| CAS-DC-002  | Password Hashing             | SDS-XCUT-SEC-001                               |
| CAS-DC-003  | Exception-Based Errors       | SDS-ERR-FE-001, SDS-ERR-BE-001, SDS-ERR-DB-001 |
| CAS-DC-004  | Schema-Based Validation      | SDS-XCUT-VAL-001                               |
| CAS-DC-005  | Reducer Pattern              | SDS-DES-FE-003                                 |
| CAS-TC-001  | TypeScript Strict Mode       | SDS-OVW-002, SDS-DES-FE-001                    |
| CAS-TC-002  | React Functional Components  | SDS-DES-FE-002                                 |
| CAS-TC-003  | Tailwind CSS                 | SDS-OVW-002                                    |
| CAS-TC-004  | Python Type Hints            | SDS-DES-BE-001, SDS-DES-BE-003                 |
| CAS-TC-005  | FastAPI Dependencies         | SDS-DES-BE-002, SDS-DES-BE-004                 |
| CAS-TC-006  | SQLAlchemy ORM               | SDS-DES-BE-004, SDS-DES-DB-001                 |
| CAS-IC-001  | RESTful API                  | SDS-INT-API-001                                |
| CAS-IC-002  | CORS Configuration           | SDS-XCUT-CORS-001                              |
| CAS-IC-003  | Axios Client                 | SDS-INT-FE-001, SDS-ERR-FE-001                 |
| CAS-IC-004  | Error Response Handling      | SDS-ERR-FE-001, SDS-INT-API-001                |
| CAS-IC-005  | Database Transactions        | SDS-DES-BE-004, SDS-ERR-DB-001                 |
| CAS-INT-001 | Standard Response Format     | SDS-INT-API-001                                |
| CAS-INT-002 | Request Schema Definition    | SDS-XCUT-VAL-001                               |
| CAS-INT-003 | Component Props Interface    | SDS-DES-FE-002                                 |
| CAS-INT-004 | Service Interface            | SDS-INT-FE-001                                 |
| CAS-INT-005 | ORM Model Definition         | SDS-DES-DB-001                                 |
| CAS-INT-006 | Session Management Interface | SDS-DES-BE-004, SDS-INT-DB-001                 |

### 7.3 CAS to STS Traceability

| CAS Category | Count | Traced STS Sections                                   |
| ------------ | ----- | ----------------------------------------------------- |
| Architecture | 7     | All integration and E2E tests                         |
| Design       | 5     | Unit tests for auth, errors, validation, state        |
| Technology   | 6     | All frontend/backend unit tests                       |
| Integration  | 5     | Integration tests for API, frontend-backend, database |
| Interface    | 6     | Integration tests for API contracts                   |

---

## 8. Compliance Verification

### 8.1 Enforcement Mechanisms

**Static Analysis**:
- TypeScript compiler for frontend
- Mypy for Python type checking
- ESLint for frontend code quality
- Pylint for backend code quality

**Runtime Checks**:
- Pydantic validation for API requests
- React prop types in development
- FastAPI automatic validation
- SQLAlchemy constraint enforcement

**Testing**:
- Unit tests verify constraint compliance
- Integration tests verify architectural rules
- E2E tests verify end-to-end compliance

### 8.2 Compliance Metrics

| Metric           | Target | Measurement Method               |
| ---------------- | ------ | -------------------------------- |
| Type Coverage    | 100%   | TypeScript/Mypy analysis         |
| Layer Separation | 100%   | Import analysis                  |
| API Compliance   | 100%   | Integration tests                |
| Test Coverage    | 90%    | Code coverage tools              |
| Traceability     | 100%   | Traceability matrix verification |

---

## 9. Notes

**Implementation Priority**:
1. Architecture Constraints must be addressed first
2. Design Constraints guide implementation details
3. Technology Constraints ensure code quality
4. Integration Constraints enable component interaction
5. Interface Architecture defines contracts

**Evolution Policy**:
- CAS constraints may evolve based on implementation experience
- Changes must maintain traceability to SRS/SDS
- Changes must be reflected in STS updates
- All changes require version update

**Gating Criteria**:
- All constraints must be satisfied before code generation
- Compliance verification must pass for integration
- Traceability must be maintained for all changes

---

**END OF CAS DOCUMENT**

---
