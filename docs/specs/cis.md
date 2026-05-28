---
id: cis
document: Conceptual Implementation Specification
version: 1.0.0
status: Draft
author: Spark Tsai
created: 2026-05-28
updated: 2026-05-28
---

# Conceptual Implementation Specification (CIS)

> This document defines **conceptual implementation guidance** based on
> **abstract design (SDS)** and **programming architecture (CAS)**.
>
> **CIS Primary Scope:**
> - **Implementation Approach** - How to conceptually implement abstract design within architectural constraints
> - **Design-to-Architecture Mapping** - Mapping SDS components to CAS architectural elements
> - **Integration Patterns** - How different architectural components should conceptually interact
> - **Implementation Sequencing** - Conceptual order and dependencies for implementation
> - **Technical Considerations** - Key technical factors to consider during implementation
>
> **Relationship to Other Specifications:**
> - **SDS** provides abstract design → CIS explains how to conceptually implement it
> - **CAS** provides architectural framework → CIS guides implementation within that framework
> - **CSS** provides detailed code structure → CIS informs the structural organization
>
> This document **does NOT define execution algorithms, detailed code logic, or specific implementation syntax**.
> It focuses on **conceptual implementation guidance** that bridges design and architecture with concrete coding.

---

## Change History

| Version | Date       | Author     | Description                             |
| ------- | ---------- | ---------- | --------------------------------------- |
| 1.0.0   | 2026-05-28 | Spark Tsai | Initial CIS for Issue Management System |

---

## 1. Introduction

### 1.1 Purpose

This Conceptual Implementation Specification (CIS) provides implementation guidance for the Issue Management System by bridging the abstract design concepts defined in the SDS with the concrete programming architecture specified in the CAS. While the SDS defines WHAT the system does abstractly, and the CAS defines the architectural framework and constraints, this CIS explains HOW to approach implementing that design within those architectural constraints.

The CIS serves as the conceptual implementation layer that guides developers in making informed implementation decisions that align with both the abstract design principles and the specific programming architecture chosen for this project.

### 1.2 Scope

The CIS covers implementation guidance for:

- **Frontend Implementation** - How to implement React + TypeScript components within CAS architectural constraints
- **Backend Implementation** - How to implement FastAPI + Python services within CAS layered architecture
- **Data Access Implementation** - How to implement SQLAlchemy ORM patterns within CAS data access constraints
- **Integration Implementation** - How to implement frontend-backend communication within CAS integration patterns
- **Security Implementation** - How to implement authentication and authorization within CAS security constraints
- **Interface Implementation** - How to implement API contracts and state management within CAS interface architecture
- **Database Implementation** - How to implement database initialization and migrations within CAS migration framework

The CIS focuses on conceptual implementation approaches and design-to-architecture mappings, leaving detailed code structure and syntax to the CSS (Code Structure Specification).

### 1.3 Definitions, Acronyms, Abbreviations

| Term | Description                             |
| ---- | --------------------------------------- |
| CIS  | Conceptual Implementation Specification |
| SDS  | Software Design Specification           |
| CAS  | Coding Architecture Specification       |
| IG   | Implementation Guidance                 |
| ORM  | Object-Relational Mapping               |
| CRUD | Create, Read, Update, Delete            |
| REST | Representational State Transfer         |
| SSR  | Server-Side Rendering                   |
| CSR  | Client-Side Rendering                   |

### 1.4 References

| Document              | Version | Location                        |
| --------------------- | ------- | ------------------------------- |
| Project Requirements  | 1.0     | docs/objective/t001-init.md     |
| Software Requirements | 1.0     | docs/specs/srs.md               |
| Software Design       | 1.0     | docs/specs/sds.md               |
| Coding Architecture   | 1.0     | docs/specs/cas.md               |
| Contract Coding Skill | 2.3     | .claude/skills/contract-coding/ |

### 1.5 Document Overview

This CIS is organized as follows:

- **Section 1**: Introduction - Purpose, scope, and overview of the CIS
- **Section 2**: Conceptual Model Overview - Implementation philosophy and approach
- **Section 3**: Implementation Guidance Structure - Detailed implementation guidance for each major system component

The implementation guidance in Section 3 follows a logical dependency order, starting with foundational components and progressing to integrated features.

---

## 2. Conceptual Model Overview

### 2.1 Conceptual Context

The Issue Management System implements a modern 3-tier separated architecture with distinct frontend and backend applications. The conceptual implementation model follows a **layered realization approach** where each architectural layer is implemented sequentially but designed for integration.

**Implementation Philosophy**:
- **Abstract Design First** - SDS components drive implementation decisions, not technology preferences
- **Architectural Alignment** - All implementations respect CAS constraints and patterns
- **Integration by Design** - Components are designed to work together from the start
- **Separation of Concerns** - Each layer has clear responsibilities and boundaries
- **Progressive Enhancement** - Start with core functionality, add advanced features incrementally

**Technology Context**:
- **Frontend**: React 18+ with TypeScript 5+ provides type-safe component architecture
- **Backend**: FastAPI with Python 3.10+ provides modern async API framework
- **Data Layer**: SQLAlchemy 2.0 with ORM abstraction provides database independence
- **Integration**: RESTful API with session-based authentication provides secure communication

### 2.2 Conceptual Approach

The conceptual implementation approach follows a **vertical slice strategy** where each feature is implemented across all layers before moving to the next feature. This differs from a **horizontal layer strategy** where one layer is completed before starting the next.

**Vertical Slice Benefits**:
- **Early Integration Validation** - Integration issues are discovered immediately
- **End-to-End Feature Visibility** - Each feature provides complete user value
- **Incremental Delivery** - Working features can be deployed progressively
- **Risk Mitigation** - Technical and architectural risks are addressed early

**Implementation Sequence**:
1. **Foundation Layer** - Database schema, initialization, and basic API structure
2. **Authentication Feature** - Complete auth flow across all layers
3. **Issue Management Feature** - Core CRUD operations across all layers
4. **Comment Feature** - Social features across all layers
5. **Advanced Features** - Filtering, search, and UI enhancements

### 2.3 Conceptual Patterns

**Key Conceptual Patterns**:

**1. Repository Pattern (Backend)**
- Abstract data access behind service interfaces
- Services depend on repository abstractions, not concrete implementations
- Enables testing and future database technology changes
- Aligns with CAS-DC-ARCH-002 layered architecture

**2. Component Composition Pattern (Frontend)**
- Compose complex UIs from simple, reusable components
- Each component has single responsibility and clear interface
- Parent components orchestrate child components
- Aligns with CAS-DC-ARCH-001 component architecture

**3. State Synchronization Pattern**
- Frontend state mirrors backend state through API synchronization
- Optimistic UI updates with rollback on error
- Session-based state invalidation and refresh
- Aligns with CAS-INT-STATE-001 state management

**4. Error Boundary Pattern**
- Isolated error handling at component and service boundaries
- Graceful degradation with user-friendly error messages
- Automatic retry for transient failures
- Aligns with CAS-AC-SEC-001/002 security constraints

---

## 3. Implementation Guidance Structure

> Each implementation guidance MUST be uniquely identifiable, actionable, and composable.
> Guidance order follows implementation dependencies.

#### IG-FND-001

**TITLE**
Foundation Layer Implementation Approach

**DESCRIPTION**
Conceptual approach for implementing the foundation layer including database initialization, basic API structure, and core infrastructure components. This guidance establishes the groundwork for all subsequent feature implementations.

**IMPLEMENTATION APPROACH**
Implement foundation components first, before any feature-specific code. Start with database initialization mechanism, then basic API structure, then core middleware and error handling infrastructure. This provides a stable platform for vertical feature development.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS-OVW-001 (System Architecture) → CAS-M-BE-001 (Backend Module) + CAS-M-DA-001 (Data Access Module)
- SDS-DES-DB-001 (Database Administration) → CAS-INT-MIG-001 (Migration Interface)
- SDS-OPS-001 (Operational Procedures) → CAS-TC-BE-001 (Backend Technology Stack)

**TECHNICAL CONSIDERATIONS**
- Database initialization must be idempotent and safe to run multiple times
- Basic API structure should include versioning, error handling, and logging from the start
- Core middleware (CORS, session management, error handling) established before feature routes
- Database migration system ready before any schema changes
- Initial administrator account creation as part of database initialization

**INTEGRATION PATTERNS**
- Backend provides initialization endpoints and migration execution
- Frontend calls initialization status endpoint on startup to verify system ready
- Database initialization creates required schema and seeds initial data
- Migration system tracks executed migrations and supports rollback

**TRACE**
- SRS: FR-DB-001, FR-DB-002, FR-DB-003, BR-006
- SDS: SDS-OVW-001, SDS-DES-DB-001, SDS-OPS-001, SDS-OPS-002
- CAS: CAS-M-BE-001, CAS-M-DA-001, CAS-TC-BE-001, CAS-INT-MIG-001

---

#### IG-AUTH-001

**TITLE**
Authentication Feature Implementation Approach

**DESCRIPTION**
Conceptual approach for implementing session-based authentication across frontend and backend layers. This guidance covers the complete authentication flow from user registration/login to session management and logout.

**IMPLEMENTATION APPROACH**
Implement authentication as a complete vertical slice: database schema → backend services → API endpoints → frontend authentication context → UI components. Start with backend authentication logic, then API endpoints, then frontend authentication state management, then UI forms.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS-DES-AUTH-001 (Authentication Service) → CAS-M-BE-001 (Backend Module)
- SDS-INT-001 (RESTful API) → CAS-INT-API-001 (API Interface)
- SDS-XCUT-001 (Security) → CAS-AC-SEC-001/002 (Security Constraints)
- SDS-FLW-001 (Authentication Flow) → CAS-IC-FE-BE-001 (Frontend-Backend Integration)

**TECHNICAL CONSIDERATIONS**
- Password hashing using bcrypt or similar secure hashing algorithm
- Session management using server-side sessions with secure session cookies
- CSRF protection for state-changing operations
- Session timeout and automatic logout on inactivity
- Frontend stores session token in httpOnly cookie, not localStorage
- Authentication state globally accessible via React context

**INTEGRATION PATTERNS**
- Backend provides /auth/register, /auth/login, /auth/logout, /auth/me endpoints
- Frontend authentication context wraps application, provides auth state to all components
- Protected routes redirect to login if not authenticated
- API client automatically includes session cookie in requests
- Backend middleware validates session on protected endpoints

**TRACE**
- SRS: FR-AUTH-001, FR-AUTH-002, FR-AUTH-003, FR-AUTH-004, NFR-SEC-001, NFR-SEC-002, NFR-SEC-003
- SDS: SDS-DES-AUTH-001, SDS-INT-001, SDS-XCUT-001, SDS-FLW-001
- CAS: CAS-M-BE-001, CAS-INT-API-001, CAS-AC-SEC-001, CAS-AC-SEC-002, CAS-IC-FE-BE-001

---

#### IG-ISSUE-001

**TITLE**
Issue Management Feature Implementation Approach

**DESCRIPTION**
Conceptual approach for implementing core issue management functionality including CRUD operations, issue status management, and issue listing/filtering. This guidance covers the complete issue management feature across all layers.

**IMPLEMENTATION APPROACH**
Implement issue management as a vertical slice: database schema → repository layer → service layer → API endpoints → frontend state management → UI components. Start with simple issue listing, then issue detail view, then create/edit operations, then delete operations.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS-DES-ISSUE-001 (Issue Management Service) → CAS-M-BE-001 (Backend Module)
- SDS-FLW-002 (Issue Creation Flow) → CAS-INT-SVC-001 (Service Interface)
- SDS-FLW-003 (Issue Update Flow) → CAS-DC-ARCH-002 (Layered Architecture)
- SDS-DES-UI-001 (User Interface Architecture) → CAS-M-FE-001 (Frontend Module)

**TECHNICAL CONSIDERATIONS**
- Issue status transitions enforced by service layer (Open → In Progress → Done)
- Repository pattern abstracts database operations from service logic
- Service layer handles business rules and validation
- API layer handles HTTP concerns and error responses
- Frontend components follow single responsibility principle (list, detail, form)
- TypeScript interfaces ensure type safety across frontend-backend boundary

**INTEGRATION PATTERNS**
- Backend provides CRUD endpoints: /issues (GET/POST), /issues/{id} (GET/PUT/DELETE)
- Frontend issue context provides global issue state and operations
- Issue listing component supports filtering by status and searching by title
- Issue detail component shows all issue information and related comments
- Form components handle validation and error display
- Optimistic updates with rollback on API error

**TRACE**
- SRS: FR-ISSUE-001, FR-ISSUE-002, FR-ISSUE-003, FR-ISSUE-004, FR-ISSUE-005, FR-ISSUE-006, FR-ISSUE-007, BR-001, BR-002, BR-003, BR-004, BR-005
- SDS: SDS-DES-ISSUE-001, SDS-FLW-002, SDS-FLW-003, SDS-DES-UI-001, SDS-INT-001, SDS-ERR-001
- CAS: CAS-M-BE-001, CAS-M-FE-001, CAS-INT-SVC-001, CAS-DC-ARCH-002, CAS-INT-API-001, CAS-IC-FE-BE-001

---

#### IG-COMMENT-001

**TITLE**
Comment System Implementation Approach

**DESCRIPTION**
Conceptual approach for implementing the comment system including adding comments to issues and displaying comment threads. This guidance covers the complete comment feature as an extension of issue management.

**IMPLEMENTATION APPROACH**
Implement comment system as an extension of issue management: add comment table to schema → create comment repository → extend issue service with comment operations → add comment API endpoints → integrate comment components into issue UI.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS-DES-COMMENT-001 (Comment Service) → CAS-M-BE-001 (Backend Module)
- SDS-FLW-004 (Comment Addition Flow) → CAS-INT-SVC-001 (Service Interface)
- SDS-INT-002 (Database Interface) → CAS-IC-DB-001 (Database Integration)
- SDS-DES-UI-001 (User Interface Architecture) → CAS-M-FE-001 (Frontend Module)

**TECHNICAL CONSIDERATIONS**
- Comments belong to issues (foreign key relationship)
- Comment author tracked through user relationship
- Comment timestamp automatically set on creation
- Comments displayed in chronological order within issue detail view
- Comment form integrated into issue detail page
- Real-time comment updates optional (can be polling-based initially)

**INTEGRATION PATTERNS**
- Backend provides endpoints: /issues/{id}/comments (GET/POST)
- Comment operations scoped to parent issue (no standalone comment routes)
- Issue detail page includes comment list and comment form
- Comment component shows author, timestamp, and content
- Comment creation triggers issue detail refresh or optimistic update
- Comment deletion restricted to comment author or administrator

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002, FR-UI-004, NFR-USA-003
- SDS: SDS-DES-COMMENT-001, SDS-FLW-004, SDS-INT-002, SDS-DES-UI-001
- CAS: CAS-M-BE-001, CAS-M-FE-001, CAS-INT-SVC-001, CAS-IC-DB-001, CAS-IC-FE-BE-001

---

#### IG-UI-001

**TITLE**
User Interface Implementation Approach

**DESCRIPTION**
Conceptual approach for implementing the modern minimalist developer-tool UI across all application features. This guidance covers UI component architecture, styling approach, and user interaction patterns.

**IMPLEMENTATION APPROACH**
Implement UI as a component library first, then compose application features from components. Start with base components (Button, Input, Card), then layout components (Header, Table, Form), then feature-specific components (IssueList, IssueDetail, CommentForm).

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS-DES-UI-001 (User Interface Architecture) → CAS-M-FE-001 (Frontend Module)
- SDS-INT-003 (Frontend HTTP Client) → CAS-IC-FE-BE-001 (Frontend-Backend Integration)
- SDS-XCUT-002 (Usability) → CAS-TC-FE-001 (Frontend Technology Stack)
- SDS-XCUT-003 (Maintainability) → CAS-DC-ARCH-001 (Component Architecture)

**TECHNICAL CONSIDERATIONS**
- Use shadcn/ui as base component library for consistent design
- Tailwind CSS for utility-first styling approach
- Component composition over complex inheritance
- Single responsibility components with clear props interface
- TypeScript strict mode ensures type-safe component APIs
- Responsive design with mobile-first approach

**INTEGRATION PATTERNS**
- Global application layout includes header navigation and main content area
- Each major feature has dedicated page/route (Issues, Issue Detail, Login)
- Navigation provides quick access to all major features
- Components use consistent spacing, colors, and interaction patterns
- Hover states and transitions provide subtle feedback
- Table layouts for data-dense views (issue listing)

**TRACE**
- SRS: FR-UI-001, FR-UI-002, FR-UI-003, FR-UI-004, FR-UI-005, FR-UI-006, NFR-USA-001, NFR-USA-002, NFR-USA-003, NFR-USA-004
- SDS: SDS-DES-UI-001, SDS-INT-003, SDS-XCUT-002, SDS-XCUT-003
- CAS: CAS-M-FE-001, CAS-TC-FE-001, CAS-TC-FE-002, CAS-DC-ARCH-001, CAS-IC-FE-BE-001

---

#### IG-DATA-001

**TITLE**
Data Access and Database Integration Implementation Approach

**DESCRIPTION**
Conceptual approach for implementing data access layer using SQLAlchemy ORM and database integration patterns. This guidance covers repository implementation, session management, and database interaction patterns.

**IMPLEMENTATION APPROACH**
Implement data access as a separate layer with repository pattern: define SQLAlchemy models → create repository interfaces → implement repository classes → wire repositories into services → handle database session lifecycle.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS-DES-DB-001 (Database Administration) → CAS-M-DA-001 (Data Access Module)
- SDS-INT-002 (Database Interface) → CAS-IC-DB-001 (Database Integration)
- SDS-OPS-002 (Data Migration) → CAS-INT-MIG-001 (Migration Interface)
- SDS-XCUT-004 (Performance) → CAS-TC-BE-002 (Python Type Checking)

**TECHNICAL CONSIDERATIONS**
- SQLAlchemy 2.0 with async support for better performance
- Repository pattern abstracts database operations from service logic
- Database sessions managed per-request using FastAPI dependency injection
- Models use Pydantic for validation and serialization
- Relationships defined with proper cascade rules
- Index optimization for common query patterns

**INTEGRATION PATTERNS**
- Repository classes provide CRUD methods for specific entities
- Services depend on repository interfaces, not concrete implementations
- Database session created at request start, committed at request end
- Transactions rolled back on error
- Database connection pooling managed by SQLAlchemy
- Alembic migrations handle schema evolution

**TRACE**
- SRS: FR-DB-001, FR-DB-002, FR-DB-003, NFR-PERF-001, NFR-PERF-002, NFR-PERF-003, NFR-PERF-004
- SDS: SDS-DES-DB-001, SDS-INT-002, SDS-OPS-002, SDS-XCUT-004
- CAS: CAS-M-DA-001, CAS-IC-DB-001, CAS-INT-MIG-001, CAS-TC-BE-001, CAS-TC-BE-002

---

#### IG-API-001

**TITLE**
API Design and Implementation Approach

**DESCRIPTION**
Conceptual approach for implementing RESTful API design and endpoint structure. This guidance covers API routing, request/response handling, error handling, and API documentation.

**IMPLEMENTATION APPROACH**
Implement API following RESTful conventions: organize endpoints by resource → use appropriate HTTP methods → implement request validation → standardize response formats → add comprehensive error handling → generate API documentation.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS-INT-001 (RESTful API) → CAS-INT-API-001 (API Interface)
- SDS-ERR-001 (Error Handling Strategy) → CAS-AC-SEC-001 (Security Constraint)
- SDS-XCUT-001 (Security) → CAS-AC-SEC-002 (Backend Security)
- SDS-OPS-003 (API Documentation) → CAS-TC-BE-001 (Backend Technology Stack)

**TECHNICAL CONSIDERATIONS**
- RESTful endpoint naming: /resources, /resources/{id}, /resources/{id}/sub-resources
- HTTP methods: GET (read), POST (create), PUT (update), DELETE (delete)
- Request validation using Pydantic models
- Standardized response format: { data, error, meta }
- HTTP status codes reflect operation outcome
- CORS configured for frontend development
- API documentation using OpenAPI/Swagger

**INTEGRATION PATTERNS**
- FastAPI provides automatic OpenAPI documentation
- Endpoints grouped by feature router (auth, issues, comments)
- Global middleware for CORS, session management, error handling
- Request/response logging for debugging
- Rate limiting optional for production
- API versioning via URL prefix (/api/v1/)

**TRACE**
- SRS: FR-ISSUE-001, FR-ISSUE-002, FR-ISSUE-003, FR-AUTH-001, FR-AUTH-002, FR-COMMENT-001, NFR-REL-001, NFR-REL-002, NFR-REL-003, NFR-REL-004
- SDS: SDS-INT-001, SDS-ERR-001, SDS-XCUT-001, SDS-OPS-003
- CAS: CAS-INT-API-001, CAS-AC-SEC-001, CAS-AC-SEC-002, CAS-TC-BE-001, CAS-IC-FE-BE-001

---

#### IG-SEC-001

**TITLE**
Security Implementation Approach

**DESCRIPTION**
Conceptual approach for implementing security across frontend and backend layers. This guidance covers authentication security, authorization, input validation, and protection against common vulnerabilities.

**IMPLEMENTATION APPROACH**
Implement security as a cross-cutting concern: secure authentication → session management → input validation → SQL injection prevention → XSS protection → CSRF protection. Security measures integrated into every layer, not added as an afterthought.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS-XCUT-001 (Security) → CAS-AC-SEC-001 (Frontend Security), CAS-AC-SEC-002 (Backend Security)
- SDS-ERR-002 (Authentication Error Handling) → CAS-INT-API-001 (API Interface)
- SDS-INT-001 (RESTful API) → CAS-IC-FE-BE-001 (Frontend-Backend Integration)
- SDS-OPS-004 (Security Operations) → CAS-TC-BE-001 (Backend Technology Stack)

**TECHNICAL CONSIDERATIONS**
- Password hashing using bcrypt with appropriate work factor
- Session cookies with httpOnly, secure, and sameSite attributes
- Input validation on both frontend and backend
- SQL injection prevented by ORM parameterized queries
- XSS prevented by React's automatic escaping
- CSRF protection for state-changing operations
- Rate limiting on authentication endpoints
- Secure headers configured on FastAPI

**INTEGRATION PATTERNS**
- Authentication middleware validates session on protected endpoints
- Authorization checks performed in service layer
- Frontend redirects to login on authentication failure
- Backend returns appropriate HTTP status codes (401, 403)
- Error messages don't leak sensitive information
- Security logging for suspicious activities
- Regular security updates for dependencies

**TRACE**
- SRS: NFR-SEC-001, NFR-SEC-002, NFR-SEC-003, NFR-SEC-004, NFR-SEC-005, NFR-SEC-006
- SDS: SDS-XCUT-001, SDS-ERR-002, SDS-INT-001, SDS-OPS-004
- CAS: CAS-AC-SEC-001, CAS-AC-SEC-002, CAS-INT-API-001, CAS-IC-FE-BE-001, CAS-TC-BE-001

---

#### IG-STATE-001

**TITLE**
Frontend State Management Implementation Approach

**DESCRIPTION**
Conceptual approach for implementing state management across the React frontend. This guidance covers global state, local state, and state synchronization patterns.

**IMPLEMENTATION APPROACH**
Implement state management following React best practices: use React Context for global state → use component state for local UI state → implement custom hooks for reusable state logic → synchronize state with backend through API calls.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS-DES-UI-001 (User Interface Architecture) → CAS-M-FE-001 (Frontend Module)
- SDS-INT-003 (Frontend HTTP Client) → CAS-IC-FE-BE-001 (Frontend-Backend Integration)
- SDS-XCUT-003 (Maintainability) → CAS-INT-STATE-001 (State Management Interface)
- SDS-FLW-001, SDS-FLW-002, SDS-FLW-003, SDS-FLW-004 → State update patterns

**TECHNICAL CONSIDERATIONS**
- Authentication state global (accessed via useAuth hook)
- Issue data global (accessed via useIssues hook)
- UI form state local to components (useState)
- State updates trigger optimistic UI updates
- API errors trigger rollback to previous state
- State normalized to avoid duplication
- State persisted only on server (client state is cache)

**INTEGRATION PATTERNS**
- Authentication context provides auth state and login/logout functions
- Issues context provides issue list, CRUD operations, and filtering
- Custom hooks encapsulate state logic and API calls
- State updates automatically trigger UI re-renders
- API client handles authentication token inclusion
- State refreshed on authentication changes

**TRACE**
- SRS: FR-AUTH-001, FR-ISSUE-001, FR-ISSUE-002, FR-ISSUE-003, FR-ISSUE-004, FR-COMMENT-001, NFR-USA-001, NFR-USA-002, NFR-USA-003, NFR-USA-004
- SDS: SDS-DES-UI-001, SDS-INT-003, SDS-XCUT-003, SDS-FLW-001, SDS-FLW-002, SDS-FLW-003, SDS-FLW-004
- CAS: CAS-M-FE-001, CAS-INT-STATE-001, CAS-IC-FE-BE-001, CAS-TC-FE-002

---

#### IG-TEST-001

**TITLE**
Testing Strategy Implementation Approach

**DESCRIPTION**
Conceptual approach for implementing testing across frontend and backend layers. This guidance covers unit testing, integration testing, and end-to-end testing strategies.

**IMPLEMENTATION APPROACH**
Implement testing as a parallel development activity: write unit tests for services and repositories → write integration tests for API endpoints → write component tests for React components → write E2E tests for critical user flows.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS-XCUT-003 (Maintainability) → CAS-TC-FE-001, CAS-TC-BE-001 (Technology Stacks)
- SDS-OPS-003 (Operational Procedures) → Test execution and CI integration
- SDS-ERR-003 (System Error Handling) → Error scenario testing
- All SDS components → Test coverage requirements

**TECHNICAL CONSIDERATIONS**
- Backend unit tests use pytest with test database
- Frontend component tests use Vitest with jsdom
- Integration tests test API endpoints without frontend
- E2E tests use Playwright for real browser testing
- Test fixtures provide consistent test data
- Mock services and repositories in unit tests
- Tests run in CI pipeline on every commit

**INTEGRATION PATTERNS**
- Test database separate from development database
- API tests use test database with seed data
- Component tests mock API calls using MSW or similar
- E2E tests use development or staging environment
- Test coverage measured and enforced (minimum 80%)
- Failed tests block deployment

**TRACE**
- SRS: NFR-MAINT-001, NFR-MAINT-002, NFR-MAINT-003, NFR-PERF-004
- SDS: SDS-XCUT-003, SDS-OPS-003, SDS-ERR-003
- CAS: CAS-TC-FE-001, CAS-TC-BE-001, CAS-TC-FE-002, CAS-TC-BE-002

---

#### IG-DEPLOY-001

**TITLE**
Deployment and Operations Implementation Approach

**DESCRIPTION**
Conceptual approach for implementing deployment configurations and operational procedures. This guidance covers environment setup, deployment automation, and monitoring strategies.

**IMPLEMENTATION APPROACH**
Implement deployment as infrastructure as code: define development environment → create deployment scripts → set up CI/CD pipeline → configure production environment → implement monitoring and logging.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS-OPS-001 (Operational Procedures) → Environment setup and automation
- SDS-OPS-002 (Data Migration) → CAS-INT-MIG-001 (Migration Interface)
- SDS-OPS-003 (API Documentation) → Developer operations
- SDS-OPS-004 (Security Operations) → Security monitoring

**TECHNICAL CONSIDERATIONS**
- Development environment uses SQLite for simplicity
- Production environment uses PostgreSQL for scalability
- Database migrations run automatically on deployment
- Frontend deployed as static files to CDN
- Backend deployed as containerized application
- Environment variables for configuration
- Health check endpoints for monitoring
- Structured logging for debugging

**INTEGRATION PATTERNS**
- Make targets for common operations (dev, test, deploy)
- Docker Compose for local development environment
- CI/CD pipeline for automated testing and deployment
- Monitoring dashboards for system health
- Log aggregation for debugging production issues
- Backup procedures for database
- Rollback procedures for failed deployments

**TRACE**
- SRS: NFR-REL-001, NFR-REL-002, NFR-REL-003, NFR-REL-004, NFR-PERF-003, NFR-PERF-004
- SDS: SDS-OPS-001, SDS-OPS-002, SDS-OPS-003, SDS-OPS-004
- CAS: CAS-TC-BE-001, CAS-INT-MIG-001, CAS-IC-DB-001

---
