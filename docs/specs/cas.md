---
id: cas
document: Coding Architecture Specification
version: 1.0.0
status: Draft
author: Spark Tsai
created: 2026-05-28
updated: 2026-05-28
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

| Version | Date       | Author     | Description                             |
| ------- | ---------- | ---------- | --------------------------------------- |
| 1.0.0   | 2026-05-28 | Spark Tsai | Initial CAS for Issue Management System |

---

## 1. Introduction

### 1.1 Purpose

This Coding Architecture Specification (CAS) defines the programming architecture constraints and concrete implementation patterns for the Issue Management System. While the SDS defines abstract design concepts, this CAS specifies how those concepts are concretely implemented using specific programming languages (TypeScript for frontend, Python for backend) and frameworks (React, FastAPI, SQLAlchemy).

The CAS serves as the bridge between abstract system architecture and concrete implementation, establishing clear programming-level architectural boundaries, framework choices, and integration patterns.

### 1.2 Scope

This CAS covers the programming architecture for:

- **Frontend Architecture**: TypeScript + React component architecture and state management patterns
- **Backend Architecture**: Python + FastAPI service architecture and request/response patterns
- **Integration Architecture**: RESTful API contracts and frontend-backend communication patterns
- **Technology Constraints**: Framework versions, library choices, and architectural constraints
- **Module Organization**: Package structure, dependency management, and separation of concerns

The scope is limited to programming architecture constraints. Abstract design concepts are defined in SDS, conceptual decision reasoning in CIS, and detailed code structure in CSS.

### 1.3 Definitions, Acronyms, Abbreviations

| Term | Description                       |
| ---- | --------------------------------- |
| CAS  | Coding Architecture Specification |
| SDS  | Software Design Specification     |
| SPA  | Single Page Application           |
| API  | Application Programming Interface |
| ORM  | Object-Relational Mapping         |
| TDD  | Test-Driven Development           |
| REST | Representational State Transfer   |
| DTO  | Data Transfer Object              |
| SSR  | Server-Side Rendering             |
| CSR  | Client-Side Rendering             |

### 1.4 References

- Software Requirements Specification (`docs/specs/srs.md`) - 55 Trace IDs
- Software Design Specification (`docs/specs/sds.md`) - 25 Trace IDs
- Project Objective (`docs/objective/t001-init.md`) - Core system requirements
- React Documentation: https://react.dev/
- FastAPI Documentation: https://fastapi.tiangolo.com/
- TypeScript Documentation: https://www.typescriptlang.org/

### 1.5 Document Overview

This CAS document is organized into five main sections:

1. **Introduction**: Purpose, scope, and architectural context
2. **Architectural Context**: Programming architecture principles and layers
3. **Module Structure**: Logical module boundaries and responsibilities
4. **Architectural Constraints**: Programming-level architectural constraints and rules
5. **Interface Architecture**: Boundary-level interaction rules and contracts

---

## 2. Architectural Context

> This section describes **architectural scope and boundaries only**.
> It MUST NOT describe implementation logic, design patterns, or solutions.

### 2.1 Context Overview

The Issue Management System implements a **3-tier separated architecture** with concrete programming technologies:

**Presentation Layer (TypeScript + React)**:
- Client-side Single Page Application (SPA) architecture
- Component-based UI with reactive state management
- HTTP client for RESTful API communication
- Browser-based rendering with responsive design

**Application Layer (Python + FastAPI)**:
- RESTful API with automatic OpenAPI documentation
- ASGI-based async request handling
- ORM-based data access with SQLAlchemy
- Session-based authentication middleware

**Data Layer (SQLite + SQLAlchemy)**:
- Relational database with ORM abstraction
- Migration-driven schema evolution with Alembic
- ACID transaction support
- SQL query generation through ORM

### 2.2 Architectural Principles

**Frontend Principles**:
- **Type Safety**: Compile-time type checking with TypeScript strict mode
- **Component Composition**: Functional component composition with hooks
- **Unidirectional Data Flow**: State management with predictable update patterns
- **Separation of Concerns**: UI components, business logic, and data access separation

**Backend Principles**:
- **Type Validation**: Runtime type validation with Pydantic schemas
- **Dependency Injection**: Service layer with clear dependency management
- **Repository Pattern**: Data access abstraction through repository interfaces
- **Middleware Architecture**: Request/response processing through middleware chain

**Integration Principles**:
- **API-First Design**: Backend designed around RESTful API contracts
- **Stateless Communication**: HTTP stateless requests with session-based authentication
- **Contract Testing**: API contract validation through automated tests
- **Error Propagation**: Structured error responses with HTTP status codes

### 2.3 Architectural Layers

**Layer 1: Presentation Layer (TypeScript + React)**
- **Framework**: React 18+ with functional components and hooks
- **Language**: TypeScript 5+ in strict mode
- **State Management**: React Context + hooks for global state
- **HTTP Client**: Fetch API or Axios for backend communication
- **Routing**: Client-side routing with React Router
- **Styling**: Tailwind CSS with component-specific styling

**Layer 2: Application Layer (Python + FastAPI)**
- **Framework**: FastAPI with async/await support
- **Language**: Python 3.10+ with type hints
- **Validation**: Pydantic schemas for request/response validation
- **ORM**: SQLAlchemy 2.0 with async support
- **Authentication**: Session-based with secure cookie storage
- **Documentation**: Automatic OpenAPI/Swagger documentation

**Layer 3: Data Layer (SQLite + SQLAlchemy)**
- **Database**: SQLite 3.x for development environments
- **ORM**: SQLAlchemy with declarative base
- **Migrations**: Alembic for schema versioning
- **Transactions**: ACID transaction support through ORM
- **Query Builder**: ORM-based query abstraction

---

## 3. Module Structure

> This section defines **logical module boundaries** and their
> **responsibility scope** at the architectural level.
>
> It MUST NOT imply implementation structure, programming language,
> deployment model, or physical packaging.

### 3.1 Frontend Architecture Module

#### CAS-M-FE-001

**DESCRIPTION**
The Frontend Architecture module defines the TypeScript + React application structure, component organization, and state management patterns for the presentation layer.

**RESPONSIBILITIES**
- **Component Architecture**: Functional component composition with React hooks
- **State Management**: Local component state and global state with Context API
- **Routing**: Client-side routing with React Router for navigation
- **HTTP Communication**: Backend API communication through HTTP client
- **Type Safety**: TypeScript type definitions for components, props, and state
- **UI Rendering**: Responsive UI rendering with Tailwind CSS styling

**DEPENDENCIES**
- React 18+ framework
- TypeScript 5+ compiler
- React Router for navigation
- Tailwind CSS for styling
- HTTP client (fetch or Axios)

**TRACE**
- SRS: FR-ISSUE-001 through FR-ISSUE-007 (Issue management frontend requirements)
- SRS: FR-AUTH-001 through FR-AUTH-004 (Authentication frontend requirements)
- SRS: FR-COMMENT-001 through FR-COMMENT-002 (Comment frontend requirements)
- SRS: FR-UI-001 through FR-UI-006 (UI requirements)
- SRS: NFR-USA-001 through NFR-USA-004 (Usability requirements)
- SDS: SDS-OVW-001 (System Architecture Overview)
- SDS: SDS-DES-UI-001 (User Interface Architecture)

---

### 3.2 Backend Architecture Module

#### CAS-M-BE-001

**DESCRIPTION**
The Backend Architecture module defines the Python + FastAPI application structure, service layer organization, and request/response patterns for the application layer.

**RESPONSIBILITIES**
- **API Endpoints**: RESTful API endpoint definitions and routing
- **Request Validation**: Pydantic schema validation for incoming requests
- **Business Logic**: Service layer for business rule implementation
- **Data Access**: Repository pattern for database operations
- **Authentication**: Session-based authentication and authorization
- **Error Handling**: Structured error responses with HTTP status codes

**DEPENDENCIES**
- FastAPI framework
- Python 3.10+ runtime
- Pydantic for validation
- SQLAlchemy for ORM
- Alembic for migrations

**TRACE**
- SRS: FR-ISSUE-001 through FR-ISSUE-007 (Issue management backend requirements)
- SRS: FR-AUTH-001 through FR-AUTH-004 (Authentication backend requirements)
- SRS: FR-COMMENT-001 through FR-COMMENT-002 (Comment backend requirements)
- SRS: FR-DB-001 through FR-DB-003 (Database requirements)
- SRS: NFR-SEC-001 through NFR-SEC-006 (Security requirements)
- SDS: SDS-OVW-001 (System Architecture Overview)
- SDS: SDS-DES-AUTH-001 (Authentication Service)
- SDS: SDS-DES-ISSUE-001 (Issue Management Service)
- SDS: SDS-DES-COMMENT-001 (Comment Service)

---

### 3.3 Data Access Module

#### CAS-M-DA-001

**DESCRIPTION**
The Data Access module defines the SQLAlchemy ORM architecture, database schema organization, and migration management for the data layer.

**RESPONSIBILITIES**
- **ORM Models**: Database table definitions with SQLAlchemy models
- **Schema Migration**: Alembic migration scripts for schema evolution
- **Query Abstraction**: Repository pattern for database queries
- **Transaction Management**: ACID transaction handling through ORM
- **Session Management**: Database session lifecycle and connection pooling
- **Data Validation**: Database-level constraints and ORM validation

**DEPENDENCIES**
- SQLAlchemy 2.0 ORM
- Alembic migration tool
- SQLite 3.x database
- Python DB-API 2.0

**TRACE**
- SRS: FR-DB-001 through FR-DB-003 (Database requirements)
- SRS: NFR-PERF-001 through NFR-PERF-004 (Performance requirements)
- SDS: SDS-DES-DB-001 (Database Administration)
- SDS: SDS-FLW-004 (Database Initialization Flow)

---

### 3.4 Integration Module

#### CAS-M-INT-001

**DESCRIPTION**
The Integration module defines the frontend-backend integration architecture, RESTful API contracts, and HTTP communication patterns.

**RESPONSIBILITIES**
- **API Contract**: RESTful API endpoint definitions and schemas
- **HTTP Communication**: Request/response patterns and error handling
- **Data Serialization**: JSON serialization/deserialization
- **Authentication**: Session token management and propagation
- **CORS Management**: Cross-origin resource sharing configuration
- **API Documentation**: OpenAPI/Swagger documentation generation

**DEPENDENCIES**
- FastAPI automatic OpenAPI generation
- HTTP client libraries (fetch/Axios)
- JSON serialization standards
- HTTP/1.1 protocol

**TRACE**
- SRS: API-001 (API interface requirement)
- SRS: NFR-SEC-005 through NFR-SEC-006 (API security requirements)
- SDS: SDS-INT-001 (RESTful API Specification)
- SDS: SDS-INT-003 (Frontend HTTP Client Interface)

---

## 4. Architectural Constraints

> Each architectural constraint MUST be uniquely identifiable,
> declarative, and enforceable at the structural level.

### 4.1 Frontend Technology Constraints

#### CAS-TC-FE-001

**TYPE**
Technology Constraint

**DESCRIPTION**
Frontend MUST use specific technology stack with version constraints to ensure compatibility and maintainability.

**CONSTRAINT**
- **Framework**: React 18.0+ with functional components and hooks
- **Language**: TypeScript 5.0+ with strict mode enabled
- **Build Tool**: Vite for development and production builds
- **Styling**: Tailwind CSS 3.0+ for UI styling
- **Component Library**: shadcn/ui for base components (optional but preferred)
- **State Management**: React Context API + hooks for global state
- **Routing**: React Router 6+ for client-side navigation
- **HTTP Client**: Fetch API or Axios 1.0+ for backend communication

**TRACE**
- SRS: NFR-MAINT-001 through NFR-MAINT-003 (Maintainability requirements)
- SDS: SDS-OVW-002 (Technology Stack Philosophy)

---

#### CAS-TC-FE-002

**TYPE**
Technology Constraint

**DESCRIPTION**
TypeScript configuration MUST enforce strict type checking for code quality and maintainability.

**CONSTRAINT**
- **Strict Mode**: `strict: true` in tsconfig.json
- **No Implicit Any**: `noImplicitAny: true`
- **Strict Null Checks**: `strictNullChecks: true`
- **Strict Function Types**: `strictFunctionTypes: true`
- **No Unused Locals**: `noUnusedLocals: true`
- **No Unused Parameters**: `noUnusedParameters: true`
- **ES Module**: `module: "ESNext"` with modern module system

**TRACE**
- SRS: NFR-MAINT-002 (Code maintainability requirement)
- SDS: SDS-OVW-002 (Technology Stack Philosophy)

---

### 4.2 Backend Technology Constraints

#### CAS-TC-BE-001

**TYPE**
Technology Constraint

**DESCRIPTION**
Backend MUST use specific technology stack with version constraints to ensure compatibility and maintainability.

**CONSTRAINT**
- **Framework**: FastAPI with async/await support
- **Language**: Python 3.10+ with type hints
- **Validation**: Pydantic 2.0+ for request/response validation
- **ORM**: SQLAlchemy 2.0+ with async support
- **Migrations**: Alembic 1.8+ for database migrations
- **Database**: SQLite 3.x for development environments
- **ASGI Server**: Uvicorn for production serving
- **Authentication**: Session-based with secure cookie storage

**TRACE**
- SRS: NFR-MAINT-001 through NFR-MAINT-003 (Maintainability requirements)
- SDS: SDS-OVW-002 (Technology Stack Philosophy)

---

#### CAS-TC-BE-002

**TYPE**
Technology Constraint

**DESCRIPTION**
Python code MUST follow type checking and validation standards for code quality.

**CONSTRAINT**
- **Type Hints**: All functions MUST include type annotations
- **Pydantic Models**: Request/response models defined with Pydantic
- **ORM Models**: SQLAlchemy models with type annotations
- **Validation**: Runtime type validation through Pydantic schemas
- **Linting**: Follow PEP 8 style guidelines
- **Type Checking**: Use mypy for static type checking (optional)

**TRACE**
- SRS: NFR-MAINT-002 (Code maintainability requirement)
- SDS: SDS-OVW-002 (Technology Stack Philosophy)

---

### 4.3 Architectural Design Constraints

#### CAS-DC-ARCH-001

**TYPE**
Design Constraint

**DESCRIPTION**
Frontend MUST follow component-based architecture with clear separation of concerns.

**CONSTRAINT**
- **Component Structure**: Components organized by feature/domain
- **Component Types**: Separate presentational, container, and page components
- **Props Interface**: TypeScript interfaces for component props
- **State Management**: Local state with hooks, global state with Context
- **Side Effects**: Isolated side effects with custom hooks
- **Component Composition**: Prefer composition over inheritance
- **Unidirectional Flow**: Data flows down, actions flow up

**TRACE**
- SRS: FR-UI-001 through FR-UI-006 (UI requirements)
- SDS: SDS-DES-UI-001 (User Interface Architecture)

---

#### CAS-DC-ARCH-002

**TYPE**
Design Constraint

**DESCRIPTION**
Backend MUST follow layered architecture with separation between API, service, and data access layers.

**CONSTRAINT**
- **API Layer**: FastAPI route handlers for HTTP request handling
- **Service Layer**: Business logic implementation in service classes
- **Repository Layer**: Data access abstraction through repository interfaces
- **DTO Layer**: Pydantic models for request/response data transfer
- **ORM Layer**: SQLAlchemy models for database entities
- **Dependency Flow**: API → Service → Repository → ORM (no circular dependencies)
- **Middleware**: Authentication and error handling through middleware chain

**TRACE**
- SRS: FR-ISSUE-001 through FR-ISSUE-007 (Issue management requirements)
- SRS: FR-AUTH-001 through FR-AUTH-004 (Authentication requirements)
- SDS: SDS-DES-AUTH-001, SDS-DES-ISSUE-001, SDS-DES-COMMENT-001 (Service components)

---

### 4.4 Integration Constraints

#### CAS-IC-FE-BE-001

**TYPE**
Integration Constraint

**DESCRIPTION**
Frontend-backend communication MUST follow RESTful API patterns with proper error handling and authentication.

**CONSTRAINT**
- **Communication**: HTTP/1.1 protocol with JSON content type
- **Authentication**: Session-based with cookie token propagation
- **Error Handling**: Structured error responses with HTTP status codes
- **Request Format**: JSON request bodies with Content-Type header
- **Response Format**: JSON response bodies with consistent structure
- **CORS**: Backend MUST configure CORS for frontend origin
- **Timeout**: HTTP requests MUST have timeout configuration (default 30s)
- **Retry**: Failed requests MAY implement retry logic with exponential backoff

**TRACE**
- SRS: API-001 (API interface requirement)
- SRS: NFR-SEC-005 through NFR-SEC-006 (API security requirements)
- SRS: NFR-REL-001 through NFR-REL-004 (Reliability requirements)
- SDS: SDS-INT-001 (RESTful API Specification)
- SDS: SDS-INT-003 (Frontend HTTP Client Interface)

---

#### CAS-IC-DB-001

**TYPE**
Integration Constraint

**DESCRIPTION**
Backend-database integration MUST use ORM with proper session management and transaction handling.

**CONSTRAINT**
- **ORM Usage**: All database access MUST go through SQLAlchemy ORM
- **Session Management**: Database sessions MUST be properly scoped and closed
- **Transaction Boundaries**: Transactions MUST be explicitly managed for write operations
- **Connection Pooling**: Configure connection pool for optimal performance
- **Migration Compliance**: Database schema changes MUST go through Alembic migrations
- **Query Optimization**: Use ORM query builder for efficient queries
- **Data Validation**: Apply database-level constraints through ORM models

**TRACE**
- SRS: FR-DB-001 through FR-DB-003 (Database requirements)
- SRS: NFR-PERF-001 through NFR-PERF-004 (Performance requirements)
- SDS: SDS-DES-DB-001 (Database Administration)
- SDS: SDS-INT-002 (Database Interface Specification)

---

### 4.5 Security Constraints

#### CAS-AC-SEC-001

**TYPE**
Architectural Constraint

**DESCRIPTION**
Frontend MUST implement secure session management and input validation.

**CONSTRAINT**
- **Session Storage**: Session tokens stored in HTTP-only cookies
- **CSRF Protection**: Implement CSRF token validation for state-changing operations
- **Input Validation**: Client-side validation for all user inputs
- **XSS Prevention**: Sanitize user-generated content before rendering
- **Secure Headers**: Implement security headers (CSP, X-Frame-Options)
- **HTTPS Only**: Production deployments MUST use HTTPS only

**TRACE**
- SRS: NFR-SEC-001 through NFR-SEC-006 (Security requirements)
- SRS: BR-006 (Username uniqueness business rule)
- SDS: SDS-XCUT-001 (Security Cross-Cutting Concern)

---

#### CAS-AC-SEC-002

**TYPE**
Architectural Constraint

**DESCRIPTION**
Backend MUST implement secure authentication, authorization, and data protection.

**CONSTRAINT**
- **Password Storage**: Passwords hashed using bcrypt or Argon2 with salt
- **Session Management**: Server-side session storage with expiration
- **SQL Injection Prevention**: Use ORM parameterized queries (no raw SQL)
- **Rate Limiting**: Implement API rate limiting for authentication endpoints
- **Input Validation**: Server-side validation using Pydantic schemas
- **Error Messages**: Generic error messages for authentication failures
- **Secret Management**: Sensitive configuration stored in environment variables

**TRACE**
- SRS: NFR-SEC-001 through NFR-SEC-006 (Security requirements)
- SRS: BR-006 (Username uniqueness business rule)
- SDS: SDS-XCUT-001 (Security Cross-Cutting Concern)
- SDS: SDS-DES-AUTH-001 (Authentication Service)

---

## 5. Interface Architecture

> This section defines **boundary-level interaction rules only**.

### 5.1 RESTful API Interface

#### CAS-INT-API-001

**TYPE**
Interface Architecture

**DESCRIPTION**
RESTful API MUST follow consistent endpoint structure, request/response patterns, and error handling.

**CONTRACT**
- **Base URL**: `http://localhost:8000/api` (development)
- **Authentication**: Session-based with cookie authentication
- **Content Type**: `application/json` for all request/response bodies
- **Error Responses**: Consistent error structure with `{"error": "message", "detail": "details"}`
- **Pagination**: List endpoints return `{"items": [], "total": N, "page": N, "per_page": N}`
- **Filtering**: Query parameters for filtering (e.g., `?status=Open&priority=High`)
- **Sorting**: Query parameters for sorting (e.g., `?sort=created_at&order=desc`)
- **HTTP Status Codes**: 
  - 200: Success
  - 201: Created
  - 400: Bad Request
  - 401: Unauthorized
  - 403: Forbidden
  - 404: Not Found
  - 422: Validation Error
  - 500: Internal Server Error

**TRACE**
- SRS: API-001 (API interface requirement)
- SRS: NFR-SEC-005 through NFR-SEC-006 (API security requirements)
- SDS: SDS-INT-001 (RESTful API Specification)

---

### 5.2 Frontend State Management Interface

#### CAS-INT-STATE-001

**TYPE**
Interface Architecture

**DESCRIPTION**
Frontend state management MUST follow predictable state update patterns with clear action dispatching.

**CONTRACT**
- **State Structure**: Immutable state objects with TypeScript interfaces
- **State Updates**: State updates through reducer functions or setState actions
- **Global State**: React Context for cross-component state sharing
- **Local State**: useState hooks for component-specific state
- **Async State**: Custom hooks for async state (loading, error, data)
- **State Persistence**: Session tokens and user data stored in HTTP-only cookies
- **State Synchronization**: Backend state synchronization through API calls
- **Error State**: Centralized error state with user-friendly error messages

**TRACE**
- SRS: FR-UI-001 through FR-UI-006 (UI requirements)
- SRS: NFR-USA-001 through NFR-USA-004 (Usability requirements)
- SDS: SDS-DES-UI-001 (User Interface Architecture)

---

### 5.3 Backend Service Interface

#### CAS-INT-SVC-001

**TYPE**
Interface Architecture

**DESCRIPTION**
Backend services MUST follow clear interface contracts with dependency injection and error propagation.

**CONTRACT**
- **Service Interface**: Each service implements defined interface with type hints
- **Dependency Injection**: Service dependencies injected through constructors
- **Error Handling**: Service methods raise domain-specific exceptions
- **Return Types**: Service methods return Pydantic models or primitive types
- **Validation**: Input validation performed at service entry point
- **Transaction Management**: Services manage transactions for multi-step operations
- **Logging**: Services log important operations and errors
- **Testing**: Services designed for unit testing with mockable dependencies

**TRACE**
- SRS: FR-ISSUE-001 through FR-ISSUE-007 (Issue management requirements)
- SRS: FR-AUTH-001 through FR-AUTH-004 (Authentication requirements)
- SRS: FR-COMMENT-001 through FR-COMMENT-002 (Comment requirements)
- SDS: SDS-DES-AUTH-001, SDS-DES-ISSUE-001, SDS-DES-COMMENT-001 (Service components)

---

### 5.4 Database Migration Interface

#### CAS-INT-MIG-001

**TYPE**
Interface Architecture

**DESCRIPTION**
Database migrations MUST follow version-controlled schema evolution with rollback support.

**CONTRACT**
- **Migration Format**: Alembic migration scripts with upgrade/downgrade functions
- **Version Control**: Each migration has unique revision ID
- **Dependencies**: Migrations specify dependencies for correct execution order
- **Reversibility**: All migrations MUST implement downgrade function for rollback
- **Data Preservation**: Migrations MUST preserve existing data when possible
- **Testing**: Migrations tested on development database before production
- **Documentation**: Migrations include docstrings explaining schema changes
- **Idempotency**: Migrations designed to be safely re-runnable if interrupted

**TRACE**
- SRS: FR-DB-002 (Database migration requirement)
- SDS: SDS-DES-DB-001 (Database Administration)
- SDS: SDS-OPS-003 (Database Migration Strategy)
