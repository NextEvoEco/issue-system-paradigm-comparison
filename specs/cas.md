---
id: r02-cas
document: Coding Architecture Specification (CAS)
version: 2.1
status: Draft
author: Spark Tsai
created: 2026-05-21
updated: 2026-05-23
srs_version: 1.1
srs_id: s01-srs
sds_version: 2.1
sds_id: s02-sds
---

# Coding Architecture Specification (CAS)

> This document defines the **programming architecture specification** focusing on
> **concrete implementation patterns** and **language-specific architectural decisions**.
>
> **CAS Primary Scope:**
> - **Programming Architecture Constraints** - Language-specific architectural boundaries
> - **Concrete Implementation Patterns** - Framework-specific implementation approaches
> - **Technology Stack Decisions** - Programming languages, frameworks, libraries
> - **Integration Architecture** - Language-level integration patterns and APIs
> - **Module Organization** - Programming-level module structure and dependencies
>
> **Relationship to Other Specifications:**
> - **SDS** provides abstract design concepts → CAS implements them concretely
> - **CIS** provides conceptual reasoning → CAS applies it to specific technologies
> - **CSS** provides detailed code structure → CAS defines the architectural framework
>
> This document **does not define abstract design concepts (SDS), conceptual decisions without
> language context (CIS), or detailed code structure (CSS)**.

---

## Change History

| Version | Date       | Author     | Description                                    |
| ------- | ---------- | ---------- | ---------------------------------------------- |
| 2.1     | 2026-05-23 | Spark Tsai | Added User Management architecture constraints |
| 2.0     | 2026-05-21 | Spark Tsai | Refactored to v2.1 template format             |
| 1.0     | 2026-05-17 | Spark Tsai | Initial CAS for Issue System                   |

---

## 1. Introduction

### 1.1 Purpose

This Coding Architecture Specification (CAS) document defines the programming architecture constraints that must be followed during implementation of the Issue Management System. It translates the abstract design decisions from the SDS into concrete coding rules, language-specific patterns, and framework-level architectural decisions that guide code generation and development.

### 1.2 Scope

The CAS covers:
- **Programming Architecture Constraints** - Language-specific architectural boundaries and rules
- **Concrete Implementation Patterns** - Framework-specific patterns and implementation approaches
- **Technology Stack Decisions** - Programming languages, frameworks, libraries, and tools
- **Integration Architecture** - Language-level integration patterns and APIs
- **Module and Package Organization** - Programming-level module structure and dependencies

The CAS excludes:
- Abstract design concepts (delegated to SDS)
- Conceptual decision structures without language context (delegated to CIS)
- Detailed code structure definitions (delegated to CSS)

### 1.3 Definitions, Acronyms, Abbreviations

| Term | Description                         |
| ---- | ----------------------------------- |
| CAS  | Coding Architecture Specification   |
| SRS  | Software Requirements Specification |
| SDS  | Software Design Specification       |
| AC   | Architecture Constraint             |
| DC   | Design Constraint                   |
| TC   | Technology Constraint               |
| IC   | Integration Constraint              |
| INT  | Interface Architecture              |
| SPA  | Single Page Application             |
| ORM  | Object-Relational Mapping           |

### 1.4 References

| Document      | Location                           |
| ------------- | ---------------------------------- |
| SRS v1.1      | specs/srs.md                       |
| SDS v2.1      | specs/sds.md                       |
| Configuration | skills/contract-coding/config.yaml |

### 1.5 Document Overview

This document is organized into five main sections:
1. Introduction - Purpose, scope, and terminology
2. Architectural Context - Architecture scope, principles, and layers
3. Module Structure - Logical module boundaries and responsibility scopes
4. Architectural Constraints - Programming architecture constraints (AC, DC, TC, IC)
5. Interface Architecture - Boundary-level interaction rules and contracts

---

## 2. Architectural Context

> This section describes **architectural scope and boundaries only**.
> It MUST NOT describe implementation logic, design patterns, or solutions.

### 2.1 Context Overview

The Issue Management System implements a **separated frontend/backend architecture** with TypeScript-based frontend and Python-based backend, enabling independent development, deployment, and scaling. The programming architecture enforces clear boundaries between presentation layer (React SPA), application layer (FastAPI services), and data layer (SQLAlchemy ORM), with RESTful API as the sole communication mechanism between layers.

The architecture enforces **programming language separation** - frontend code exclusively uses TypeScript/JavaScript, while backend code exclusively uses Python. No business logic or data access crosses language boundaries except through well-defined RESTful API endpoints.

### 2.2 Architectural Principles

**Language Separation Principle**:
- Frontend code (TypeScript) and backend code (Python) maintain strict separation
- No direct database access from frontend layer
- No UI rendering logic in backend layer
- All cross-language communication occurs via RESTful API

**Layer Independence Principle**:
- Each architectural layer (Presentation, Application, Data) operates independently
- Upper layers depend only on immediate lower layers
- No bypassing of intermediate layers
- Each layer is independently testable

**Technology Consistency Principle**:
- Frontend uses consistent TypeScript/React patterns
- Backend uses consistent Python/FastAPI patterns
- Data layer uses consistent SQLAlchemy ORM patterns
- Integration points use consistent RESTful patterns

### 2.3 Architectural Layers

**Presentation Layer (TypeScript/React)**:
- **Scope**: User interface rendering and user interaction handling
- **Technology**: React.js, TypeScript, Tailwind CSS, Vite
- **Responsibility**: Display data, capture user input, make API calls, manage UI state
- **Constraints**: No direct database access, no business logic, all data via API

**Application Layer (Python/FastAPI)**:
- **Scope**: Business logic execution and API request/response handling
- **Technology**: FastAPI, Pydantic, Python type hints
- **Responsibility**: Process business rules, validate inputs, coordinate data operations, manage authentication
- **Constraints**: No UI rendering logic, stateless except session management, all data via data layer

**Data Layer (Python/SQLAlchemy)**:
- **Scope**: Data persistence and retrieval operations
- **Technology**: SQLAlchemy ORM, SQLite (development), PostgreSQL (production)
- **Responsibility**: Database schema definition, CRUD operations, transaction management, data integrity enforcement
- **Constraints**: No business logic, no validation beyond database constraints, accessed only by application layer

---

## 3. Module Structure

> This section defines **logical module boundaries** and their
> **responsibility scope** at the architectural level.
>
> It MUST NOT imply implementation structure, programming language,
> deployment model, or physical packaging.

### 3.1 Presentation Layer Modules

#### CAS-MOD-PRES-001

**DESCRIPTION**
The **Issue Management Module** in the presentation layer encompasses all user interface components for issue CRUD operations, issue listing, filtering, and searching. This module provides the visual interface for users to create, view, edit, and delete issues, as well as navigate and search through the issue list.

**DEPENDENCIES**
- Depends on: API Integration Module (CAS-MOD-PRES-003) for backend communication
- Depends on: State Management Module (CAS-MOD-PRES-002) for application state
- Used by: Navigation/Routing Module (not specified here)

**TRACE**
- SRS: FR-ISSUE-001 to FR-ISSUE-007
- SDS: SDS-DES-PRES-001, SDS-DES-PRES-003

---

#### CAS-MOD-PRES-002

**DESCRIPTION**
The **State Management Module** provides centralized state management for the frontend application using React Context API and reducer pattern. This module manages global application state including user authentication state, issue list cache, and UI state, ensuring a single source of truth for all frontend state.

**DEPENDENCIES**
- Depends on: API Integration Module (CAS-MOD-PRES-003) for data fetching
- Used by: All presentation modules requiring shared state

**TRACE**
- SRS: FR-ISSUE-006, FR-ISSUE-007, FR-AUTH-003
- SDS: SDS-DES-PRES-004

---

#### CAS-MOD-PRES-003

**DESCRIPTION**
The **API Integration Module** encapsulates all HTTP communication with the backend API, providing a configured Axios client with interceptors for authentication, error handling, and request/response transformation. This module serves as the sole communication channel between frontend and backend layers.

**DEPENDENCIES**
- Depends on: No other frontend modules
- Used by: All modules requiring backend communication
- Integrates with: Backend API Layer Modules (CAS-MOD-APP-002)

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002, NFR-PORT-001
- SDS: SDS-INT-PRES-001

---

#### CAS-MOD-PRES-004

**DESCRIPTION**
The **User Management Module** in the presentation layer encompasses all user interface components for user profile viewing and editing, password changes, user listing and searching, and user administration. This module provides the visual interface for users to manage their own profiles and for administrators to manage user accounts.

**DEPENDENCIES**
- Depends on: API Integration Module (CAS-MOD-PRES-003) for backend communication
- Depends on: State Management Module (CAS-MOD-PRES-002) for application state
- Used by: Navigation/Routing Module (not specified here)

**TRACE**
- SRS: FR-USER-001 through FR-USER-007
- SDS: SDS-DES-APP-005, SDS-DES-PRES-001, SDS-DES-PRES-003

---

### 3.2 Application Layer Modules

#### CAS-MOD-APP-001

**DESCRIPTION**
The **Authentication Service Module** handles all authentication-related business logic including user registration, login, logout, session validation, and password hashing. This module enforces authentication rules, manages session lifecycle, and coordinates with the data layer for user data persistence.

**DEPENDENCIES**
- Depends on: Data Access Module (CAS-MOD-DATA-001) for user data operations
- Used by: API Layer (CAS-MOD-APP-002) via dependency injection

**TRACE**
- SRS: FR-AUTH-001 to FR-AUTH-004, NFR-SEC-001, NFR-SEC-002
- SDS: SDS-DES-APP-001

---

#### CAS-MOD-APP-002

**DESCRIPTION**
The **Issue Service Module** encapsulates all issue-related business logic including issue CRUD operations, filtering, searching, and validation. This module enforces business rules, manages issue-related transactions, and coordinates with the data layer for issue data persistence and retrieval.

**DEPENDENCIES**
- Depends on: Data Access Module (CAS-MOD-DATA-001) for issue data operations
- Used by: API Layer (CAS-MOD-APP-002) via dependency injection

**TRACE**
- SRS: FR-ISSUE-001 to FR-ISSUE-007
- SDS: SDS-DES-APP-002

---

#### CAS-MOD-APP-003

**DESCRIPTION**
The **Comment Service Module** handles all comment-related business logic including comment creation, retrieval, and validation. This module enforces comment-related business rules and coordinates with the data layer for comment data persistence.

**DEPENDENCIES**
- Depends on: Data Access Module (CAS-MOD-DATA-001) for comment data operations
- Used by: API Layer (CAS-MOD-APP-002) via dependency injection

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002
- SDS: SDS-DES-APP-003

---

#### CAS-MOD-APP-004

**DESCRIPTION**
The **API Layer Module** provides the RESTful API interface for the application, handling HTTP request/response processing, routing, dependency injection, and error response formatting. This layer acts as the entry point for all API requests, delegating business logic to service modules.

**DEPENDENCIES**
- Depends on: Authentication Service Module (CAS-MOD-APP-001)
- Depends on: Issue Service Module (CAS-MOD-APP-002)
- Depends on: Comment Service Module (CAS-MOD-APP-003)
- Depends on: User Management Service Module (CAS-MOD-APP-005)
- Depends on: Authorization Service Module (CAS-MOD-APP-006)
- Integrates with: Frontend API Integration Module (CAS-MOD-PRES-003)

**TRACE**
- SRS: API-AUTH-001, API-ISSUE-001, API-COMMENT-001, API-USER-001, NFR-SEC-003
- SDS: SDS-DES-APP-004, SDS-INT-API-001

---

#### CAS-MOD-APP-005

**DESCRIPTION**
The **User Management Service Module** handles all user profile management and user administration business logic including profile updates, password changes, user listing, searching, and account lifecycle management. This module enforces user-related business rules, coordinates profile operations, and manages user account status transitions.

**DEPENDENCIES**
- Depends on: Data Access Module (CAS-MOD-DATA-001) for user data operations
- Depends on: Authorization Service Module (CAS-MOD-APP-006) for permission checks
- Used by: API Layer (CAS-MOD-APP-004) via dependency injection

**TRACE**
- SRS: FR-USER-001 through FR-USER-007, NFR-SEC-004
- SDS: SDS-DES-APP-005, SDS-FLW-003, SDS-FLW-004, SDS-ERR-USER-001

---

#### CAS-MOD-APP-006

**DESCRIPTION**
The **Authorization Service Module** separates authorization (access control) from authentication (identity verification), implementing centralized permission checks, role-based access control, and resource ownership validation. This module enforces authorization rules independent of session validity and account status.

**DEPENDENCIES**
- Depends on: Authentication Service Module (CAS-MOD-APP-001) for session validation
- Depends on: Data Access Module (CAS-MOD-DATA-001) for user account queries
- Used by: All business logic service modules requiring authorization checks

**TRACE**
- SRS: FR-AUTH-003, FR-USER-004, FR-USER-005, FR-USER-006, FR-USER-007, NFR-SEC-003
- SDS: SDS-DES-APP-006, SDS-ERR-AUTH-001

---

### 3.3 Data Layer Modules

#### CAS-MOD-DATA-001

**DESCRIPTION**
The **Data Access Module** provides database access abstraction through SQLAlchemy ORM models, encapsulating all database operations including CRUD operations, relationship management, and transaction handling. This module defines the database schema and ensures data integrity through ORM-level constraints.

**DEPENDENCIES**
- Depends on: No higher-level modules (lowest layer)
- Used by: All Application Layer service modules
- Integrates with: SQLite/PostgreSQL databases

**TRACE**
- SRS: DATA-ISSUE-001, DATA-USER-001, DATA-COMMENT-001, NFR-REL-002
- SDS: SDS-DES-DATA-001, SDS-DES-DATA-002, SDS-INT-DATA-001

---

## 4. Architectural Constraints

> Each architectural constraint MUST be uniquely identifiable,
> declarative, and enforceable at the structural level.

### 4.1 Architecture Constraints (AC)

#### CAS-AC-001

**TYPE**
Separated Frontend/Backend Architecture

**DESCRIPTION**
The system MUST implement a separated frontend/backend architecture with TypeScript frontend and Python backend, maintaining strict language separation and independent deployment capability.

**CONSTRAINT**
- Frontend code exclusively uses TypeScript/JavaScript
- Backend code exclusively uses Python
- Frontend and backend reside in separate directories
- No direct database access from frontend layer
- No UI rendering logic in backend layer
- Communication occurs only via RESTful API
- Each layer is independently deployable

**TRACE**
- SRS: NFR-PORT-001
- SDS: SDS-OVW-001, SDS-OVW-003

---

#### CAS-AC-002

**TYPE**
Layered Architecture Enforcement

**DESCRIPTION**
Each architectural layer (Presentation, Application, Data) MUST only interact with adjacent layers, enforcing clear separation of concerns and preventing layer bypassing.

**CONSTRAINT**
- Presentation Layer → Application Layer only (no direct Data Layer access)
- Application Layer → Data Layer only (no direct database from API routes)
- Business logic resides exclusively in Application Layer service modules
- UI rendering logic resides exclusively in Presentation Layer components
- Data access logic resides exclusively in Data Layer ORM models

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-OVW-001, SDS-DES-PRES-*, SDS-DES-APP-*, SDS-DES-DATA-*

---

#### CAS-AC-003

**TYPE**
Stateless Backend Design

**DESCRIPTION**
The backend MUST be stateless except for session management, enabling horizontal scaling and independent request processing.

**CONSTRAINT**
- No application-level state storage between requests
- No in-memory user data storage
- All persistent state stored in database
- Session data is the only allowed server-side state
- Each request independently authenticated
- No global mutable state variables

**TRACE**
- SRS: SRS Section 2.5
- SDS: SDS-DES-APP-001, SDS-DES-APP-004

---

#### CAS-AC-004

**TYPE**
Component-Based Frontend Architecture

**DESCRIPTION**
The frontend MUST implement a component-based architecture with reusable, single-purpose React components.

**CONSTRAINT**
- Components are single-purpose and reusable
- Components accept data via props only
- Components communicate events via callbacks only
- Components do not directly access global state (use hooks)
- Shared components reside in `components/common/`
- No class components (functional components only)

**TRACE**
- SRS: NFR-MAINT-001, NFR-USB-001
- SDS: SDS-DES-PRES-002, SDS-DES-PRES-003

---

### 4.2 Design Constraints (DC)

#### CAS-DC-001

**TYPE**
Session-Based Authentication Design

**DESCRIPTION**
Authentication MUST use session-based approach with HttpOnly cookies, not JWT or token-based authentication.

**CONSTRAINT**
- Session tokens stored in HttpOnly cookies
- No JWT or token-based authentication
- Session data stored in database
- Session validation on every protected request
- Session expiry enforced
- Cookie configuration: HttpOnly=True, Secure=True (production)

**TRACE**
- SRS: FR-AUTH-001 to FR-AUTH-004, NFR-SEC-002
- SDS: SDS-DES-APP-001, SDS-XCUT-SEC-001

---

#### CAS-DC-002

**TYPE**
Password Hashing Requirement

**DESCRIPTION**
Passwords MUST be hashed using bcrypt with automatic salt generation before database storage.

**CONSTRAINT**
- Plain text passwords never stored
- Hashing uses bcrypt with automatic salt generation
- Password verification uses constant-time comparison
- Password length validated before hashing (min 8 characters)
- password_hash column in users table

**TRACE**
- SRS: FR-AUTH-001, NFR-SEC-001
- SDS: SDS-XCUT-SEC-001

---

#### CAS-DC-003

**TYPE**
Exception-Based Error Handling

**DESCRIPTION**
Errors MUST be handled through custom exception classes with HTTP status mapping, ensuring consistent error response format.

**CONSTRAINT**
- Custom exceptions for each error type
- Global exception handler for all exceptions
- Consistent error response format across all endpoints
- HTTP status codes mapped to exception types
- Detailed errors logged, safe messages returned to client

**TRACE**
- SRS: NFR-USB-001, NFR-REL-001
- SDS: SDS-ERR-PRES-001, SDS-ERR-APP-001, SDS-ERR-DATA-001

---

#### CAS-DC-004

**TYPE**
Schema-Based Validation

**DESCRIPTION**
Input validation MUST use declarative schemas on both frontend and backend, ensuring type safety and preventing injection attacks.

**CONSTRAINT**
- Backend: Pydantic schemas for all API inputs
- Frontend: TypeScript interfaces and validation functions
- Validation occurs before business logic
- Validation errors return specific field-level messages
- No SQL injection possible through validated inputs
- Database queries use parameterized queries only

**TRACE**
- SRS: BR-ISSUE-001 to BR-ISSUE-003, BR-AUTH-001, BR-AUTH-002
- SDS: SDS-XCUT-VAL-001

---

#### CAS-DC-005

**TYPE**
Reducer Pattern for State Updates

**DESCRIPTION**
All state updates MUST follow the reducer pattern with immutable updates, ensuring predictable state changes.

**CONSTRAINT**
- State updates return new state objects
- No direct mutation of existing state
- Reducers are pure functions
- Each action has a type and optional payload
- State shape is predictable and traceable
- Reducers use spread operator for updates

**TRACE**
- SRS: FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-PRES-004

---

#### CAS-DC-006

**TYPE**
Authorization/Authentication Separation

**DESCRIPTION**
Authorization (access control) MUST be separated from authentication (identity verification) into distinct service modules with clear responsibility boundaries.

**CONSTRAINT**
- Authentication Service (CAS-MOD-APP-001) handles identity verification only
- Authorization Service (CAS-MOD-APP-006) handles access control decisions
- Authorization checks occur independently of session validity
- Account status validation integrated into authorization decisions
- No authorization logic in authentication service
- No authentication logic in authorization service
- All protected operations route through authorization service

**TRACE**
- SRS: FR-AUTH-003, FR-USER-004, FR-USER-005, FR-USER-006, FR-USER-007, NFR-SEC-003
- SDS: SDS-DES-APP-004, SDS-DES-APP-006

---

### 4.3 Technology Constraints (TC)

#### CAS-TC-001

**TYPE**
TypeScript Strict Mode

**DESCRIPTION**
TypeScript MUST be configured with strict mode enabled, enforcing maximum type safety.

**CONSTRAINT**
- `strict: true` in tsconfig.json
- No implicit any types
- All function parameters have explicit types
- All function return types explicit or inferred
- No type assertions unless absolutely necessary
- TSC compilation fails on type errors

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-OVW-002, SDS-DES-PRES-001

---

#### CAS-TC-002

**TYPE**
React Functional Components

**DESCRIPTION**
All React components MUST be functional components with hooks, not class components.

**CONSTRAINT**
- No class components
- Hooks for state and side effects
- Custom hooks for reusable logic
- Props destructured in parameters
- Early returns for conditional rendering
- No `this` keyword in components

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-DES-PRES-002

---

#### CAS-TC-003

**TYPE**
CSS Through Tailwind

**DESCRIPTION**
All styling MUST use Tailwind CSS utility classes, not custom CSS files or inline styles.

**CONSTRAINT**
- No custom CSS files except global overrides
- No inline styles except for dynamic values
- Component styling via Tailwind classes
- Responsive design using Tailwind breakpoints
- Tailwind configuration in tailwind.config.js

**TRACE**
- SRS: NFR-USB-002
- SDS: SDS-OVW-002

---

#### CAS-TC-004

**TYPE**
Python Type Hints

**DESCRIPTION**
All Python functions MUST use type hints for parameters and return types.

**CONSTRAINT**
- All function parameters have type hints
- All function return types are specified
- Complex types use typing module (List, Optional, etc.)
- Pydantic models for API schemas
- No untyped function signatures

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-DES-APP-001, SDS-DES-APP-004

---

#### CAS-TC-005

**TYPE**
FastAPI Dependency Injection

**DESCRIPTION**
All dependencies MUST be injected using FastAPI's dependency system, ensuring testability and loose coupling.

**CONSTRAINT**
- Database session via `Depends(get_db)`
- Current user via `Depends(get_current_user)`
- No global database sessions
- No global user state
- Dependencies are testable and mockable

**TRACE**
- SRS: NFR-SEC-003, NFR-REL-002
- SDS: SDS-DES-APP-004, SDS-INT-API-001

---

#### CAS-TC-006

**TYPE**
SQLAlchemy ORM

**DESCRIPTION**
All database operations MUST use SQLAlchemy ORM models, not raw SQL queries.

**CONSTRAINT**
- Tables defined as SQLAlchemy model classes
- Relationships defined as SQLAlchemy relationships
- Queries built using ORM query API
- No raw SQL except for complex queries (documented)
- Database session managed via context manager

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-DATA-001, SDS-INT-DATA-001

---

#### CAS-TC-007

**TYPE**
Account Status Validation

**DESCRIPTION**
Account status MUST be validated independently of session validity on all protected operations, ensuring inactive accounts cannot access resources.

**CONSTRAINT**
- Account status validated on every protected request
- Account status validation independent of session validity
- Inactive accounts return 403 Forbidden (not 401 Unauthorized)
- Account status changes terminate active sessions
- Status validation occurs through Authorization Service
- No bypassing status checks for valid sessions

**TRACE**
- SRS: FR-AUTH-003, FR-USER-006, BR-AUTH-003
- SDS: SDS-DES-APP-004, SDS-DES-APP-006, SDS-ERR-AUTH-001

---

### 4.4 Integration Constraints (IC)

#### CAS-IC-001

**TYPE**
RESTful API Conventions

**DESCRIPTION**
All API endpoints MUST follow RESTful conventions for HTTP methods and resource paths.

**CONSTRAINT**
- GET for retrieval (no side effects)
- POST for creation
- PUT/PATCH for updates
- DELETE for deletion
- Noun-based resource paths (/api/issues, /api/auth)
- Plural nouns for collections
- HTTP status codes follow semantic meaning

**TRACE**
- SRS: API-AUTH-001, API-ISSUE-001, API-COMMENT-001
- SDS: SDS-INT-API-001

---

#### CAS-IC-002

**TYPE**
CORS Configuration

**DESCRIPTION**
CORS MUST be properly configured for cross-origin requests between frontend and backend.

**CONSTRAINT**
- Frontend origin explicitly allowed
- Credentials (cookies) enabled
- Specific HTTP methods allowed
- Specific headers allowed
- No wildcard (*) in production when credentials enabled
- CORSMiddleware configured with specific origins

**TRACE**
- SRS: NFR-PORT-001
- SDS: SDS-XCUT-CORS-001

---

#### CAS-IC-003

**TYPE**
Axios Client Configuration

**DESCRIPTION**
Frontend MUST use configured Axios client for all API requests, with interceptors for authentication and error handling.

**CONSTRAINT**
- Single axios instance for all requests
- Base URL configured from environment
- Credentials (cookies) enabled
- Request/response interceptors for auth and errors
- Automatic 401 handling with redirect to login

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002
- SDS: SDS-INT-PRES-001, SDS-ERR-PRES-001

---

#### CAS-IC-004

**TYPE**
Database Transaction Management

**DESCRIPTION**
All multi-step operations MUST be wrapped in database transactions to ensure data consistency.

**CONSTRAINT**
- Service methods manage transaction boundaries
- Successful operations commit transaction
- Failed operations rollback transaction
- No partial updates allowed
- Database session lifetime scoped to request
- get_db() dependency manages session lifecycle

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-DATA-001, SDS-ERR-DATA-001

---

#### CAS-IC-005

**TYPE**
User Management API Conventions

**DESCRIPTION**
User management endpoints MUST follow specific conventions for profile operations, password changes, and administrative functions.

**CONSTRAINT**
- Profile updates require authorization check (self or admin)
- Password changes require current password verification
- Account status updates restricted to administrators
- User deletion requires explicit confirmation
- Soft delete by default, hard delete with explicit parameter
- User listing supports pagination and search parameters
- Email uniqueness enforced at database and API levels

**TRACE**
- SRS: FR-USER-004, FR-USER-005, FR-USER-006, FR-USER-007, API-USER-001
- SDS: SDS-DES-APP-005, SDS-FLW-003, SDS-FLW-004, SDS-ERR-USER-001

---

## 5. Interface Architecture

> This section defines **boundary-level interaction rules only**.

### 5.1 API Interface Architecture

#### CAS-INT-API-001

**TYPE**
Standardized Response Format

**DESCRIPTION**
All API responses MUST follow a consistent format with predictable structure for success and error cases.

**CONTRACT**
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

**TRACE**
- SRS: NFR-USB-001
- SDS: SDS-INT-API-001

---

#### CAS-INT-API-002

**TYPE**
Request Schema Definition

**DESCRIPTION**
All API request bodies MUST be defined in Pydantic schemas with field validation and type coercion.

**CONTRACT**
- Create schemas for POST requests
- Update schemas for PUT/PATCH requests
- Field validation in schema definitions
- Optional vs required fields explicit
- Default values defined in schemas
- Type coercion handled by Pydantic

**TRACE**
- SRS: BR-ISSUE-001 to BR-ISSUE-003, BR-AUTH-001, BR-AUTH-002
- SDS: SDS-XCUT-VAL-001

---

#### CAS-INT-API-003

**TYPE**
User Management Authorization Contract

**DESCRIPTION**
User management endpoints MUST implement authorization checks based on user ownership and administrative privileges.

**CONTRACT**
- Profile view operations require authentication or admin privilege
- Profile update operations require ownership or admin privilege
- Password change operations require ownership only
- Account status updates require admin privilege only
- User deletion requires ownership or admin privilege
- Administrative operations validate user role before execution
- Resource ownership validation for self-service operations

**TRACE**
- SRS: FR-USER-004, FR-USER-005, FR-USER-006, FR-USER-007, NFR-SEC-003, NFR-SEC-004
- SDS: SDS-DES-APP-005, SDS-DES-APP-006, SDS-ERR-AUTH-001

---

### 5.2 Frontend Component Interface Architecture

#### CAS-INT-PRES-001

**TYPE**
Component Props Interface

**DESCRIPTION**
All React components MUST have explicitly defined props interfaces with TypeScript types.

**CONTRACT**
- Props defined as TypeScript interface
- Required vs optional props explicit
- Event handlers typed correctly
- Children prop typed if used
- No any types in props
- Each component exports Props interface

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-DES-PRES-002

---

#### CAS-INT-PRES-002

**TYPE**
Service Interface Definition

**DESCRIPTION**
All service modules MUST have explicitly defined interfaces with typed function signatures.

**CONTRACT**
- Service functions have typed signatures
- Return types explicitly defined
- Parameter types match API contracts
- Async functions return Promises
- Error types documented
- No untyped API calls

**TRACE**
- SRS: NFR-MAINT-001
- SDS: SDS-INT-PRES-001

---

### 5.3 Database Interface Architecture

#### CAS-INT-DATA-001

**TYPE**
ORM Model Definition

**DESCRIPTION**
All database tables MUST be defined as SQLAlchemy ORM models with explicit column types and relationships.

**CONTRACT**
- Models inherit from declarative base
- All columns have type and constraints
- Relationships defined with foreign keys
- Cascade rules defined on relationships
- Indexes defined for performance
- Model classes in models/ directory

**TRACE**
- SRS: DATA-ISSUE-001, DATA-USER-001, DATA-COMMENT-001
- SDS: SDS-DES-DATA-001, SDS-INT-DATA-001

---

## Appendix A: Traceability Matrix

### A.1 CAS to SRS Traceability

| CAS ID           | Description                   | Satisfied SRS IDs                               |
| ---------------- | ----------------------------- | ----------------------------------------------- |
| CAS-AC-001       | Separated Frontend/Backend    | NFR-PORT-001                                    |
| CAS-AC-002       | Layered Architecture          | NFR-MAINT-001                                   |
| CAS-AC-003       | Stateless Backend             | SRS 2.5                                         |
| CAS-AC-004       | Component-Based Frontend      | NFR-MAINT-001, NFR-USB-001                      |
| CAS-DC-001       | Session-Based Auth            | FR-AUTH-001~004, NFR-SEC-002                    |
| CAS-DC-002       | Password Hashing              | FR-AUTH-001, NFR-SEC-001                        |
| CAS-DC-003       | Exception-Based Errors        | NFR-USB-001, NFR-REL-001                        |
| CAS-DC-004       | Schema-Based Validation       | BR-ISSUE-001~003, BR-AUTH-001~002               |
| CAS-DC-005       | Reducer Pattern               | FR-ISSUE-006, FR-ISSUE-007                      |
| CAS-DC-006       | AuthN/AuthZ Separation        | FR-AUTH-003, FR-USER-004~007, NFR-SEC-003       |
| CAS-TC-001       | TypeScript Strict Mode        | NFR-MAINT-001                                   |
| CAS-TC-002       | React Functional Components   | NFR-MAINT-001                                   |
| CAS-TC-003       | Tailwind CSS                  | NFR-USB-002                                     |
| CAS-TC-004       | Python Type Hints             | NFR-MAINT-001                                   |
| CAS-TC-005       | FastAPI Dependencies          | NFR-SEC-003, NFR-REL-002                        |
| CAS-TC-006       | SQLAlchemy ORM                | NFR-REL-002                                     |
| CAS-TC-007       | Account Status Validation     | FR-AUTH-003, FR-USER-006, BR-AUTH-003           |
| CAS-IC-001       | RESTful API                   | API-AUTH-001, API-ISSUE-001, API-COMMENT-001    |
| CAS-IC-002       | CORS Configuration            | NFR-PORT-001                                    |
| CAS-IC-003       | Axios Client                  | FR-AUTH-003, NFR-SEC-002                        |
| CAS-IC-004       | Database Transactions         | NFR-REL-002                                     |
| CAS-IC-005       | User Management API           | FR-USER-004~007, API-USER-001                   |
| CAS-INT-API-001  | Standard Response Format      | NFR-USB-001                                     |
| CAS-INT-API-002  | Request Schema Definition     | BR-ISSUE-001~003, BR-AUTH-001~002               |
| CAS-INT-API-003  | User Management Authorization | FR-USER-004~007, NFR-SEC-003, NFR-SEC-004       |
| CAS-INT-PRES-001 | Component Props Interface     | NFR-MAINT-001                                   |
| CAS-INT-PRES-002 | Service Interface             | NFR-MAINT-001                                   |
| CAS-INT-DATA-001 | ORM Model Definition          | DATA-ISSUE-001, DATA-USER-001, DATA-COMMENT-001 |

### A.2 CAS to SDS Traceability

| CAS ID           | Description                   | Satisfied SDS IDS                                           |
| ---------------- | ----------------------------- | ----------------------------------------------------------- |
| CAS-AC-001       | Separated Frontend/Backend    | SDS-OVW-001, SDS-OVW-003                                    |
| CAS-AC-002       | Layered Architecture          | SDS-OVW-001, SDS-DES-PRES-*, SDS-DES-APP-*, SDS-DES-DATA-*  |
| CAS-AC-003       | Stateless Backend             | SDS-DES-APP-001, SDS-DES-APP-004                            |
| CAS-AC-004       | Component-Based Frontend      | SDS-DES-PRES-002, SDS-DES-PRES-003                          |
| CAS-DC-001       | Session-Based Auth            | SDS-DES-APP-001, SDS-XCUT-SEC-001                           |
| CAS-DC-002       | Password Hashing              | SDS-XCUT-SEC-001                                            |
| CAS-DC-003       | Exception-Based Errors        | SDS-ERR-PRES-001, SDS-ERR-APP-001, SDS-ERR-DATA-001         |
| CAS-DC-004       | Schema-Based Validation       | SDS-XCUT-VAL-001                                            |
| CAS-DC-005       | Reducer Pattern               | SDS-DES-PRES-004                                            |
| CAS-DC-006       | AuthN/AuthZ Separation        | SDS-DES-APP-004, SDS-DES-APP-006                            |
| CAS-TC-001       | TypeScript Strict Mode        | SDS-OVW-002, SDS-DES-PRES-001                               |
| CAS-TC-002       | React Functional Components   | SDS-DES-PRES-002                                            |
| CAS-TC-003       | Tailwind CSS                  | SDS-OVW-002                                                 |
| CAS-TC-004       | Python Type Hints             | SDS-DES-APP-001, SDS-DES-APP-004                            |
| CAS-TC-005       | FastAPI Dependencies          | SDS-DES-APP-004, SDS-INT-API-001                            |
| CAS-TC-006       | SQLAlchemy ORM                | SDS-DES-DATA-001, SDS-INT-DATA-001                          |
| CAS-TC-007       | Account Status Validation     | SDS-DES-APP-004, SDS-DES-APP-006, SDS-ERR-AUTH-001          |
| CAS-IC-001       | RESTful API                   | SDS-INT-API-001                                             |
| CAS-IC-002       | CORS Configuration            | SDS-XCUT-CORS-001                                           |
| CAS-IC-003       | Axios Client                  | SDS-INT-PRES-001, SDS-ERR-PRES-001                          |
| CAS-IC-004       | Database Transactions         | SDS-DES-DATA-001, SDS-ERR-DATA-001                          |
| CAS-IC-005       | User Management API           | SDS-DES-APP-005, SDS-FLW-003, SDS-FLW-004, SDS-ERR-USER-001 |
| CAS-INT-API-001  | Standard Response Format      | SDS-INT-API-001                                             |
| CAS-INT-API-002  | Request Schema Definition     | SDS-XCUT-VAL-001                                            |
| CAS-INT-API-003  | User Management Authorization | SDS-DES-APP-005, SDS-DES-APP-006, SDS-ERR-AUTH-001          |
| CAS-INT-PRES-001 | Component Props Interface     | SDS-DES-PRES-002                                            |
| CAS-INT-PRES-002 | Service Interface             | SDS-INT-PRES-001                                            |
| CAS-INT-DATA-001 | ORM Model Definition          | SDS-DES-DATA-001, SDS-INT-DATA-001                          |

---

## Appendix B: Compliance Verification

### B.1 Enforcement Mechanisms

**Static Analysis**:
- TypeScript compiler (tsc) for frontend type checking
- Mypy for Python type hint validation
- ESLint for frontend code quality
- Pylint for backend code quality

**Runtime Checks**:
- Pydantic validation for API requests
- React prop types in development mode
- FastAPI automatic request validation
- SQLAlchemy constraint enforcement

**Architectural Validation**:
- Import analysis to verify layer separation
- Dependency injection validation
- Module boundary enforcement
- API contract testing

### B.2 Compliance Metrics

| Metric           | Target | Measurement Method               |
| ---------------- | ------ | -------------------------------- |
| Type Coverage    | 100%   | TypeScript/Mypy analysis         |
| Layer Separation | 100%   | Import analysis                  |
| API Compliance   | 100%   | Integration tests                |
| Traceability     | 100%   | Traceability matrix verification |

---

**END OF CAS DOCUMENT**
