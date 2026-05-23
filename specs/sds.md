---
id: s02-sds
document: Software Design Specification (SDS)
version: 2.1
status: Draft
author: Spark Tsai
created: 2026-05-21
updated: 2026-05-23
srs_version: 1.1
srs_id: s01-srs
---

# Software Design Specification (SDS)

> This document serves as the **pure abstract design specification** for this project.
>
> **SDS Primary Focus:**
> - **System Architecture Concepts** - High-level architectural patterns and structural concepts
> - **Component Responsibility Descriptions** - Abstract component responsibilities and interactions
> - **Design Principles and Patterns** - Design principles, patterns, and architectural decisions
> - **Traceability Relationships** - Mapping between requirements, design, and implementation
> - **Abstract Interface Definitions** - Interface contracts at the conceptual level
>
> **Implementation Details Allocation:**
>
> Concrete programming language implementation details are **appropriately delegated** to:
> - **CAS.md** - Programming architecture constraints, language-specific patterns, and concrete implementations
> - **CIS.md** - Conceptual decision structures with programming language context and implementation choices
> - **CSS.md** - Code structure definitions, file organization, and programming-specific syntax
>
> **SDS Exclusion Scope:**
> This document intentionally avoids:
> - Programming language syntax and specific code patterns
> - Concrete algorithm implementations
> - Language-specific framework configurations
> - Physical deployment and packaging details
> - File-level code organization structures
>
> The purpose of this SDS is to describe **abstract design decisions** that can be implemented
> in any programming language, while concrete implementation details are properly delegated
> to CAS, CIS, and CSS specifications.

---

## Change History

| Version | Date       | Author     | Description                               |
| ------- | ---------- | ---------- | ----------------------------------------- |
| 2.1     | 2026-05-23 | Spark Tsai | Added User Management design architecture |
| 2.0     | 2026-05-21 | Spark Tsai | Refactored to v2.1 template format        |
| 1.0     | 2026-05-17 | Spark Tsai | Initial SDS for Issue System              |

---

## 1. Purpose & Scope

### 1.1 Purpose

This Software Design Specification (SDS) document describes the abstract system architecture, design components, interfaces, and design principles for the Issue Management System. It serves as the blueprint for implementation, ensuring all design decisions are traceable to the requirements defined in the SRS (s01-srs), while delegating concrete implementation details to CAS, CIS, and CSS specifications.

### 1.2 Scope

The SDS covers:
- Abstract system architecture concepts and patterns
- Component responsibility descriptions and interactions
- Design principles and architectural decisions
- Interface definitions at the conceptual level
- Cross-cutting concerns (security, logging, validation)
- Error handling strategies
- Operational and deployment design concepts

The SDS excludes:
- Programming language syntax and concrete implementations
- Specific algorithm implementations
- Framework configuration details
- Physical file organization structures
- Deployment scripts and configuration

---

## 2. Design Overview

#### SDS-OVW-001

**TITLE**
System Architecture Overview

**DESCRIPTION**
The Issue Management System follows a separated frontend/backend architecture pattern with clear layer separation and independent deployment capabilities. The system implements a three-tier architecture consisting of presentation layer, application layer, and data layer, enabling independent scaling and maintenance of each component.

**ARCHITECTURE CONCEPTS**
- **Layered Architecture**: Clear separation between presentation, application, and data layers
- **Separated Frontend/Backend**: Independent deployment and scaling of UI and API components
- **Stateless Backend**: Backend services designed for horizontal scaling with shared session storage
- **RESTful Communication**: Standardized HTTP-based communication between layers
- **Data Abstraction**: Database access abstracted through data access layer patterns

**TRACE**
- SRS: FR-ISSUE-001 to FR-ISSUE-007, FR-AUTH-001 to FR-AUTH-004, FR-COMMENT-001 to FR-COMMENT-002
- SRS: NFR-PORT-001 (Independent Deployment), NFR-MAINT-001 (Code Organization)

---

#### SDS-OVW-002

**TITLE**
Technology Strategy Overview

**DESCRIPTION**
The system leverages modern web and backend technologies chosen for their maturity, ecosystem support, and alignment with project requirements. Technology selection emphasizes type safety, developer productivity, and operational simplicity.

**TECHNOLOGY CATEGORIES**
- **Frontend Framework**: Component-based UI framework with reactive state management
- **Backend Framework**: High-performance web framework with async support and automatic API documentation
- **Data Persistence**: Relational database with ORM abstraction for data access
- **Build Tools**: Modern build tooling with hot module replacement and optimized production bundles
- **Styling**: Utility-first CSS framework for rapid UI development

**TRACE**
- SRS: SRS Section 2.1 (Product Perspective)
- SRS: NFR-USB-001 (User Interface Clarity), NFR-USB-002 (Responsive Design)

---

#### SDS-OVW-003

**TITLE**
Deployment Architecture Concept

**DESCRIPTION**
The system supports multiple deployment models ranging from local development to production environments. Frontend and backend components are designed for independent deployment, enabling flexible infrastructure choices and scaling strategies.

**DEPLOYMENT CONCEPTS**
- **Development Model**: Local development with hot reloading for both frontend and backend
- **Independent Deployment**: Frontend static assets served separately from backend API
- **API Gateway Pattern**: Frontend communicates with backend through well-defined API endpoints
- **Database Co-location**: Backend and database co-located in production for performance
- **Configuration Management**: Environment-based configuration for different deployment stages

**TRACE**
- SRS: NFR-PORT-001 (Independent Deployment)
- SRS: SRS Section 2.5 (Design and Implementation Constraints)

---

## 3. Design Components

### 3.1 Presentation Layer Components

#### SDS-DES-PRES-001

**TITLE**
Frontend Application Structure

**DESCRIPTION**
The presentation layer implements a single-page application architecture with component-based UI construction, centralized state management, and declarative routing.

**RESPONSIBILITIES**
- **User Interface Rendering**: Component-based rendering of UI elements
- **User Interaction Handling**: Event handling and user input processing
- **State Management**: Centralized application state with predictable state updates
- **API Communication**: HTTP client for backend API communication
- **Client-Side Routing**: URL-based navigation without page reloads
- **Form Validation**: Client-side input validation and error display

**INTERACTIONS**
- Communicates with Backend Layer via RESTful API
- Receives user interactions and translates to API requests
- Updates UI state based on API responses and user actions

**TRACE**
- SRS: NFR-MAINT-001 (Code Organization)
- SRS: FR-ISSUE-001 to FR-ISSUE-007, FR-AUTH-001 to FR-AUTH-004, FR-COMMENT-001 to FR-COMMENT-002

---

#### SDS-DES-PRES-002

**TITLE**
Component Architecture Pattern

**DESCRIPTION**
Frontend components follow a hierarchical composition pattern with clear separation between presentation components and container components.

**RESPONSIBILITIES**
- **Component Composition**: Complex UIs built from simple, reusable components
- **Props Interface**: Explicit component interfaces through typed properties
- **State Lifting**: Shared state managed by parent components
- **Event Bubbling**: User actions propagated up component hierarchy
- **Lifecycle Management**: Component lifecycle hooks for initialization and cleanup

**INTERACTIONS**
- Parent components compose child components
- Child components emit events to parent components
- Components access shared state through custom hooks

**TRACE**
- SRS: NFR-MAINT-001 (Code Organization)
- SRS: UI-ISSUE-001, UI-ISSUE-002, UI-AUTH-001, UI-AUTH-002

---

#### SDS-DES-PRES-003

**TITLE**
State Management Design

**DESCRIPTION**
Application state is managed through a centralized state container with predictable state mutations and reactive component updates.

**RESPONSIBILITIES**
- **State Container**: Centralized storage for application state
- **State Updates**: Predictable state mutations through action dispatchers
- **State Selectors**: Efficient state reading with memoized selectors
- **State Persistence**: Optional state persistence for offline support
- **Reactive Updates**: Automatic component re-renders on state changes

**INTERACTIONS**
- Components dispatch actions to state container
- Components subscribe to state changes through selectors
- State container updates trigger component re-renders

**TRACE**
- SRS: NFR-MAINT-001 (Code Organization)
- SRS: FR-AUTH-003 (Session Validation), FR-ISSUE-006 (Filter Issues), FR-ISSUE-007 (Search Issues)

---

#### SDS-DES-PRES-004

**TITLE**
Client-Side Routing Strategy

**DESCRIPTION**
Navigation is handled client-side through URL-based routing with route guards for authentication and authorization.

**RESPONSIBILITIES**
- **Route Configuration**: Declarative route definitions with component mapping
- **Route Guards**: Protection of routes requiring authentication
- **Route Parameters**: Dynamic route parameters for resource identification
- **Navigation Control**: Programmatic navigation and browser history integration
- **Route Transitions**: Smooth transitions between routes with loading states

**INTERACTIONS**
- Routes map to specific page components
- Route guards check authentication state before access
- Navigation updates browser URL without page reload

**TRACE**
- SRS: FR-AUTH-003 (Session Validation)
- SRS: NFR-SEC-003 (Authorization Enforcement)

---

### 3.2 Application Layer Components

#### SDS-DES-APP-001

**TITLE**
Backend Application Structure

**DESCRIPTION**
The application layer implements a layered architecture with API routes, business logic services, data access objects, and middleware components.

**RESPONSIBILITIES**
- **API Endpoint Definition**: RESTful endpoint definitions and request handling
- **Request Validation**: Input validation and sanitization
- **Business Logic Execution**: Implementation of business rules and workflows
- **Data Access Coordination**: Coordination of data access operations
- **Response Formatting**: Consistent response format and status codes
- **Error Handling**: Centralized error processing and HTTP error mapping

**INTERACTIONS**
- Receives HTTP requests from Presentation Layer
- Coordinates with Business Logic Services for request processing
- Accesses Data Layer for persistence operations
- Returns HTTP responses to Presentation Layer

**TRACE**
- SRS: NFR-MAINT-001 (Code Organization)
- SRS: All functional requirements

---

#### SDS-DES-APP-002

**TITLE**
API Layer Design

**DESCRIPTION**
API routes are organized by domain with consistent request/response patterns, authentication integration, and automatic API documentation generation.

**RESPONSIBILITIES**
- **Route Organization**: Domain-based route grouping and prefixing
- **Request Parsing**: HTTP request parsing and parameter extraction
- **Response Serialization**: Object serialization to JSON responses
- **Authentication Integration**: Session validation and user context injection
- **API Documentation**: Automatic generation of API documentation
- **CORS Handling**: Cross-origin resource sharing configuration

**INTERACTIONS**
- Routes delegate to service layer for business logic
- Authentication middleware validates session before route handlers
- Error handlers map service exceptions to HTTP status codes

**TRACE**
- SRS: API-AUTH-001, API-ISSUE-001, API-COMMENT-001
- SRS: FR-ISSUE-001 to FR-ISSUE-007, FR-COMMENT-001, FR-COMMENT-002

---

#### SDS-DES-APP-003

**TITLE**
Service Layer Pattern

**DESCRIPTION**
Business logic is encapsulated in service classes that coordinate between API routes and data access objects, implementing transaction management and business rules.

**RESPONSIBILITIES**
- **Business Logic Implementation**: Core business rules and workflows
- **Transaction Coordination**: Database transaction management
- **Data Validation**: Business-level data validation and constraints
- **Entity Mapping**: Mapping between DTOs and domain entities
- **Error Translation**: Converting domain errors to API exceptions
- **Caching Strategy**: Optional caching for frequently accessed data

**INTERACTIONS**
- API routes call service methods for business operations
- Services coordinate multiple data access operations
- Services enforce business rules and validation
- Services manage database transactions

**TRACE**
- SRS: NFR-MAINT-001 (Code Organization)
- SRS: FR-ISSUE-006 (Filter Issues), FR-ISSUE-007 (Search Issues)

---

#### SDS-DES-APP-004

**TITLE**
Authentication Module Design

**DESCRIPTION**
Authentication is implemented through session-based authentication with secure session storage, session validation middleware, and user context management.

**RESPONSIBILITIES**
- **User Authentication**: Username/password verification
- **Session Management**: Session creation, validation, and termination
- **Password Security**: Secure password hashing and verification
- **Session Storage**: Secure session token storage
- **User Context**: Injection of authenticated user context into requests
- **Authorization Checks**: Permission verification for protected resources
- **Account Status Validation**: Verification of account active/inactive status

**INTERACTIONS**
- Authentication endpoints handle login and registration
- Session middleware validates session on protected requests
- Services access user context from request state
- Session data is persisted in data layer
- Account status validation integrated with authorization checks

**TRACE**
- SRS: FR-AUTH-001, FR-AUTH-002, FR-AUTH-003, FR-AUTH-004
- SRS: NFR-SEC-001 (Password Storage), NFR-SEC-002 (Session Management), NFR-SEC-004 (User Data Protection)
- SRS: BR-AUTH-001, BR-AUTH-002, BR-AUTH-003

---

#### SDS-DES-APP-005

**TITLE**
User Management Module Design

**DESCRIPTION**
User management is implemented through a dedicated service layer handling user profile operations, user administration, and user lifecycle management. This module implements self-service with administrative override pattern.

**RESPONSIBILITIES**
- **Profile Management**: User profile viewing and updating operations
- **User Administration**: Administrative functions for user account management
- **Account Status Control**: User account status transitions (active/inactive)
- **User Discovery**: User listing, searching, and filtering capabilities
- **Password Operations**: Secure password changes with current password verification
- **Account Deletion**: Soft and hard delete operations with data retention enforcement
- **Authorization Enforcement**: Permission checks for user operations (self vs admin)

**INTERACTIONS**
- User management endpoints handle profile and administrative operations
- Coordinates with authentication module for password-related operations
- Implements business rules for user data modifications
- Enforces uniqueness constraints on username and email
- Handles referential integrity with issues and comments during deletion
- Applies different authorization rules based on user roles and ownership

**TRACE**
- SRS: FR-USER-001, FR-USER-002, FR-USER-003, FR-USER-004, FR-USER-005, FR-USER-006, FR-USER-007
- SRS: NFR-SEC-004 (User Data Protection)
- SRS: BR-USER-001, BR-USER-002, BR-USER-003

---

#### SDS-DES-APP-006

**TITLE**
Authorization Manager Design

**DESCRIPTION**
Authorization is implemented through a centralized authorization manager that separates authentication (identity verification) from authorization (access control). This component enforces role-based access control and resource ownership validation.

**RESPONSIBILITIES**
- **Authentication Status Validation**: Verification of valid user sessions
- **Role-Based Access Control**: Enforcement of user vs administrator permissions
- **Resource Ownership Validation**: Verification of user ownership for protected operations
- **Account Status Enforcement**: Application of account status restrictions
- **Permission Decision Making**: Authorization decisions for protected operations
- **Session-Account Coordination**: Integration of session validation with account status

**INTERACTIONS**
- Called by all business logic components before protected operations
- Collaborates with Authentication Manager for session validation
- Queries User Repository for account status and role information
- Enforces different permission levels based on user roles
- Applies account status restrictions independently of session validity

**TRACE**
- SRS: FR-AUTH-003, FR-USER-004, FR-USER-005, FR-USER-006, FR-USER-007
- SRS: NFR-SEC-003 (Authorization Enforcement), NFR-SEC-004 (User Data Protection)
- SRS: BR-AUTH-003, BR-USER-002

---

### 3.3 Data Layer Components

#### SDS-DES-DATA-001

**TITLE**
Database Schema Design

**DESCRIPTION**
Data persistence is implemented through a relational database schema with normalized tables, proper indexing, and referential integrity constraints.

**RESPONSIBILITIES**
- **Entity Storage**: Persistent storage of domain entities
- **Relationship Management**: Foreign key relationships and constraints
- **Data Integrity**: Unique constraints, not null constraints, and check constraints
- **Index Optimization**: Strategic index placement for query performance
- **Transaction Support**: ACID-compliant transaction management
- **Data Migration**: Schema versioning and migration support
- **Soft Delete Support**: Timestamp-based soft delete mechanism for user accounts

**INTERACTIONS**
- Data access objects interact with database through ORM abstraction
- Database enforces referential integrity constraints
- Transactions wrap multiple operations for atomicity
- Soft delete maintains referential integrity while removing access

**TRACE**
- SRS: DATA-ISSUE-001, DATA-USER-001, DATA-COMMENT-001
- SRS: NFR-REL-002 (Data Integrity)
- SRS: FR-USER-007 (Account Deletion), BR-USER-003 (Data Retention)

---

#### SDS-DES-DATA-002

**TITLE**
Data Access Strategy

**DESCRIPTION**
Database access is abstracted through an object-relational mapping layer with session management, query building, and transaction handling.

**RESPONSIBILITIES**
- **Connection Management**: Database connection pooling and lifecycle
- **Query Abstraction**: Object-oriented query building and execution
- **ORM Mapping**: Mapping between database tables and application objects
- **Transaction Management**: Transaction boundary definition and commit/rollback
- **Lazy Loading**: Efficient loading of related entities
- **Migration Support**: Database schema versioning and migration execution

**INTERACTIONS**
- Service layer uses data access objects for persistence
- ORM manages object-database synchronization
- Transactions are scoped to service method boundaries

**TRACE**
- SRS: NFR-REL-001 (System Availability)
- SRS: NFR-REL-002 (Data Integrity)
- SRS: NFR-PERF-001 (API Response Time)

---

## 4. Interaction & Data Flow

#### SDS-FLW-001

**TITLE**
Request-Response Flow

**DESCRIPTION**
Standard request flow from user action to UI update, passing through presentation layer, application layer, and data layer with proper error handling and state management.

**FLOW STAGES**
1. **User Action**: User triggers action in UI
2. **Event Handler**: Component event handler captures action
3. **State Update**: Action dispatched to state container
4. **API Request**: HTTP client sends request to backend
5. **Authentication**: Session validation middleware
6. **Route Handler**: API route receives request
7. **Service Call**: Business logic execution
8. **Data Access**: Database query/operation
9. **Response**: Data flows back through layers
10. **State Update**: Success/failure action dispatched
11. **UI Update**: Component re-renders with new state

**TRACE**
- SRS: All functional requirements
- SRS: NFR-PERF-001 (API Response Time), NFR-SEC-003 (Authorization Enforcement)

---

#### SDS-FLW-002

**TITLE**
Authentication Flow

**DESCRIPTION**
User authentication flow from credential submission to session establishment, including password verification, session creation, and user context initialization.

**FLOW STAGES**
1. **Credential Submission**: User submits username/password
2. **Validation Request**: Frontend sends credentials to backend
3. **User Lookup**: Database query for user account
4. **Password Verification**: Secure password hash comparison
5. **Account Status Check**: Verification of account active/inactive status
6. **Session Creation**: Generate secure session token
7. **Session Storage**: Persist session with expiration
8. **Response Return**: User data and session cookie
9. **Client Storage**: Store session cookie securely
10. **Context Update**: Update authentication state
11. **Navigation**: Redirect to authenticated area

**TRACE**
- SRS: FR-AUTH-001, FR-AUTH-002, FR-AUTH-003, BR-AUTH-003
- SRS: NFR-SEC-001 (Password Storage), NFR-SEC-002 (Session Management)

---

#### SDS-FLW-003

**TITLE**
User Profile Update Flow

**DESCRIPTION**
Self-service profile modification flow with authorization checks, business rule validation, and data integrity enforcement. This flow demonstrates the separation between user permission validation and data update operations.

**FLOW STAGES**
1. **Profile Update Request**: User submits profile changes through UI
2. **Authentication**: System validates user session
3. **Authorization**: System verifies user ownership of profile
4. **Business Rule Validation**: System validates username uniqueness, email format, and other constraints
5. **Data Update**: User Repository updates user record with validated data
6. **Response**: System confirms update and reflects changes across UI

**TRACE**
- SRS: FR-USER-004, FR-USER-005
- SRS: BR-USER-001, BR-USER-002, NFR-SEC-004

---

#### SDS-FLW-004

**TITLE**
User Account Deletion Flow

**DESCRIPTION**
User account deletion flow with data retention policy enforcement, demonstrating the separation between deletion authorization, data integrity handling, and cleanup operations.

**FLOW STAGES**
1. **Deletion Request**: User or admin submits deletion request with confirmation
2. **Authorization**: System validates user identity (self) or admin privileges
3. **Deletion Mode Selection**: System determines soft-delete or hard-delete based on user choice
4. **Data Handling**:
   - **Soft Delete**: User Repository marks account as deleted, preserves data
   - **Hard Delete**: User Repository removes personal data, handles associated data
5. **Associated Data Processing**: System processes issues and comments per retention policy
6. **Cleanup**: System removes user from listings and terminates active sessions

**TRACE**
- SRS: FR-USER-007
- SRS: BR-USER-003, NFR-SEC-004

---

## 5. Interfaces & Adapters

#### SDS-INT-API-001

**DESCRIPTION**
RESTful API contract defining endpoints, request/response formats, authentication requirements, and error handling conventions.

**ENDPOINTS**
- **Authentication**: `/api/auth/*` - User registration, login, logout, session validation
- **User Management**: `/api/users/*` - User profile operations and user administration
- **Issues**: `/api/issues/*` - Issue CRUD operations with filtering and search
- **Comments**: `/api/issues/{id}/comments/*` - Comment retrieval and creation

**CONTRACT SPECIFICATIONS**
- **Media Type**: JSON for request/response bodies
- **Authentication**: Session-based via HttpOnly cookies
- **Success Responses**: 200 OK, 201 Created
- **Error Responses**: 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict
- **Pagination**: Limit/offset based pagination for list endpoints
- **Filtering**: Query parameter-based filtering for lists
- **Search**: Partial string matching with case-insensitivity

**TRACE**
- SRS: API-AUTH-001, API-ISSUE-001, API-COMMENT-001
- SRS: All functional requirements

---

#### SDS-INT-PRES-001

**DESCRIPTION**
Frontend service layer interfaces providing type-safe API communication, request interception, and error handling.

**SERVICE INTERFACES**
- **Authentication Service**: User registration, login, logout, current user retrieval
- **Issue Service**: Issue listing, filtering, searching, CRUD operations
- **Comment Service**: Comment listing and creation for issues

**INTERFACE CONTRACTS**
- **Request Type Safety**: Typed request parameters and bodies
- **Response Type Safety**: Typed response data structures
- **Error Handling**: Consistent error handling and retry logic
- **Authentication**: Automatic session cookie inclusion
- **Request Interception**: Request/response interceptors for logging and error handling
- **Loading States**: Built-in loading state management

**TRACE**
- SRS: NFR-MAINT-001 (Code Organization)
- SRS: All frontend functional requirements

---

#### SDS-INT-DATA-001

**DESCRIPTION**
Database connection interface managing connection lifecycle, session handling, and transaction boundaries.

**CONTRACT SPECIFICATIONS**
- **Connection Factory**: Database connection creation and configuration
- **Session Management**: Session lifecycle management (create, use, dispose)
- **Transaction Scope**: Transaction boundary definition and commit/rollback
- **Connection Pooling**: Efficient connection reuse and pooling
- **Health Checking**: Connection health validation
- **Error Handling**: Database exception translation to application exceptions

**TRACE**
- SRS: NFR-REL-001 (System Availability)
- SRS: NFR-REL-002 (Data Integrity)
- SRS: NFR-PERF-001 (API Response Time)

---

## 6. Cross-Cutting Concerns

#### SDS-XCUT-SEC-001

**DESCRIPTION**
Security implementation covering password hashing, session management, CSRF protection, and authorization enforcement.

**SECURITY CONCERNS**
- **Password Security**: Industry-standard password hashing with salt
- **Session Management**: Secure session token generation and validation
- **Session Storage**: HttpOnly, Secure-flagged session cookies
- **CSRF Protection**: CSRF token validation for state-changing operations
- **Authorization**: Role-based access control and resource ownership verification
- **Input Sanitization**: Protection against injection attacks
- **Security Headers**: Implementation of security-focused HTTP headers

**TRACE**
- SRS: NFR-SEC-001 (Password Storage)
- SRS: NFR-SEC-002 (Session Management)
- SRS: NFR-SEC-003 (Authorization Enforcement)

---

#### SDS-XCUT-LOG-001

**DESCRIPTION**
Logging strategy providing structured logging, log level management, and operational visibility.

**LOGGING CONCERNS**
- **Structured Logging**: Consistent log format with contextual information
- **Log Levels**: DEBUG, INFO, WARN, ERROR, CRITICAL levels
- **Request Logging**: HTTP request/response logging for debugging
- **Error Logging**: Detailed error logging with stack traces
- **Performance Logging**: Request timing and performance metrics
- **Audit Logging**: Security-relevant events logging
- **Log Rotation**: Automatic log file rotation and retention

**TRACE**
- SRS: NFR-MAINT-001 (Code Organization)
- SRS: NFR-REL-001 (System Availability)

---

#### SDS-XCUT-VAL-001

**DESCRIPTION**
Input validation framework ensuring data integrity, user feedback, and security through multi-layer validation.

**VALIDATION CONCERNS**
- **Schema Validation**: Request/response schema validation
- **Business Rules**: Domain-specific validation rules
- **Client-Side Validation**: Immediate user feedback in UI
- **Server-Side Validation**: Security-critical validation on backend
- **Constraint Enforcement**: Database constraint validation
- **Error Messages**: User-friendly validation error messages
- **Validation Composition**: Reusable validation rule composition

**TRACE**
- SRS: BR-ISSUE-001, BR-ISSUE-002, BR-ISSUE-003
- SRS: BR-AUTH-001, BR-AUTH-002

---

#### SDS-XCUT-CORS-001

**DESCRIPTION**
CORS configuration enabling secure cross-origin communication between frontend and backend in separated deployment scenarios.

**CORS CONCERNS**
- **Origin Whitelist**: Configurable allowed origins
- **Credential Support**: CORS support for credentials (cookies)
- **Method Configuration**: Allowed HTTP methods
- **Header Configuration**: Allowed request headers
- **Preflight Handling**: Proper OPTIONS request handling
- **Development vs Production**: Environment-specific CORS settings

**TRACE**
- SRS: NFR-PORT-001 (Independent Deployment)

---

## 7. Error Handling Strategy

#### SDS-ERR-PRES-001

**DESCRIPTION**
Frontend error handling strategy covering component error boundaries, API error handling, and user error feedback.

**ERROR HANDLING CONCERNS**
- **Error Boundaries**: React error boundaries for component error isolation
- **API Error Interception**: Centralized API error handling
- **Authentication Errors**: Automatic redirect on authentication failure
- **Validation Errors**: Display of validation error messages
- **Network Errors**: Retry logic and network error feedback
- **User Feedback**: User-friendly error messages and actions
- **Error Reporting**: Error logging and monitoring

**TRACE**
- SRS: NFR-REL-001 (System Availability)
- SRS: NFR-USB-001 (User Interface Clarity)

---

#### SDS-ERR-APP-001

**DESCRIPTION**
Backend error handling strategy covering exception types, HTTP status mapping, and error response formatting.

**ERROR HANDLING CONCERNS**
- **Exception Hierarchy**: Application-specific exception types
- **HTTP Mapping**: Consistent exception to HTTP status code mapping
- **Error Response Format**: Standardized error response structure
- **Global Error Handler**: Centralized exception handling middleware
- **Database Error Handling**: Database exception translation
- **Validation Error Handling**: Validation error formatting
- **Logging Integration**: Automatic error logging on exceptions

**TRACE**
- SRS: NFR-REL-001 (System Availability)
- SRS: NFR-USB-001 (User Interface Clarity)

---

#### SDS-ERR-AUTH-001

**DESCRIPTION**
Authentication and authorization error handling for failed login attempts, invalid sessions, insufficient permissions, and account access issues. System provides appropriate error responses without revealing sensitive information.

**ERROR HANDLING CONCERNS**
- **Invalid Credentials**: Return 401 Unauthorized with generic "Invalid username or password" message
- **Account Inactive**: Return 403 Forbidden with "Account is inactive" message
- **Invalid Session**: Return 401 Unauthorized with "Session expired or invalid" message
- **Insufficient Permissions**: Return 403 Forbidden for operations beyond user's role
- **Resource Ownership Violation**: Return 403 Forbidden for accessing other users' resources
- **Administrative Access Required**: Return 403 Forbidden for admin-only operations

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, FR-USER-004, FR-USER-006, FR-USER-007
- SRS: NFR-SEC-003, BR-AUTH-003

---

#### SDS-ERR-USER-001

**DESCRIPTION**
User management specific error handling for validation failures, constraint violations, and data integrity issues related to user operations.

**ERROR HANDLING CONCERNS**
- **Username Validation**: Return 400 Bad Request with specific validation requirements
- **Email Validation**: Return 400 Bad Request with email format and uniqueness requirements
- **Password Validation**: Return 400 Bad Request with password strength requirements
- **Constraint Violations**: Return 409 Conflict for duplicate username/email
- **User Not Found**: Return 404 Not Found for non-existent user IDs
- **Deletion Constraints**: Return 400 Bad Request for deletion with active dependencies

**TRACE**
- SRS: FR-USER-004, FR-USER-005, FR-USER-007
- SRS: BR-USER-001, BR-USER-002, BR-USER-003

---

#### SDS-ERR-DATA-001

**DESCRIPTION**
Database error handling strategy covering connection failures, transaction errors, and constraint violations.

**ERROR HANDLING CONCERNS**
- **Connection Errors**: Database connection failure handling
- **Transaction Errors**: Transaction rollback and recovery
- **Constraint Violations**: Unique constraint, foreign key violation handling
- **Query Errors**: Malformed query detection and reporting
- **Migration Errors**: Database migration failure handling
- **Data Integrity Errors**: Referential integrity violation handling
- **Retry Logic**: Automatic retry for transient database errors

**TRACE**
- SRS: NFR-REL-001 (System Availability)
- SRS: NFR-REL-002 (Data Integrity)

---

## 8. Deployment & Operational Design

#### SDS-OPS-DEV-001

**DESCRIPTION**
Development environment setup supporting local development with hot reloading, type checking, and debugging tools.

**OPERATIONAL CONCERNS**
- **Development Server**: Hot module replacement for frontend
- **Backend Reloading**: Auto-reload on code changes
- **Type Checking**: Static type checking during development
- **Linting**: Code quality and style checking
- **Debugging**: Source maps and debugging support
- **Local Database**: SQLite database for local development
- **Environment Configuration**: Local environment variable management

**TRACE**
- SRS: NFR-MAINT-001 (Code Organization)

---

#### SDS-OPS-BUILD-001

**DESCRIPTION**
Build process optimization for production deployment including bundling, minification, and asset optimization.

**OPERATIONAL CONCERNS**
- **Asset Bundling**: JavaScript and CSS bundling
- **Code Splitting**: Lazy loading and route-based code splitting
- **Tree Shaking**: Dead code elimination
- **Minification**: Code and asset minification
- **Source Maps**: Production source maps for debugging
- **Asset Optimization**: Image and asset optimization
- **Bundle Analysis**: Bundle size analysis and optimization

**TRACE**
- SRS: NFR-PERF-002 (Page Load Time)

---

#### SDS-OPS-DEP-001

**DESCRIPTION**
Deployment strategy supporting independent frontend and backend deployment with environment configuration and scaling capabilities.

**OPERATIONAL CONCERNS**
- **Independent Deployment**: Separate frontend and backend deployment
- **Environment Configuration**: Environment-specific configuration
- **Static Asset Serving**: Frontend static asset deployment
- **Backend Scaling**: Horizontal scaling of backend instances
- **Database Deployment**: Database setup and migration
- **Health Checks**: Application health monitoring
- **Rollback Strategy**: Deployment rollback capability

**TRACE**
- SRS: NFR-PORT-001 (Independent Deployment)
- SRS: NFR-REL-001 (System Availability)

---

## Appendix A. Traceability Policy (Informative)

> This appendix declares how this SDS participates in traceability
> and verification processes. It does not define design content.

**Traceability Commitments:**

1. **SRS Traceability**: All SDS design components maintain traceability to SRS functional and non-functional requirements through SRS requirement IDs.

2. **Design Traceability**: Each SDS design component is assigned a unique Trace ID (SDS-XXX-NNN) that is referenced in downstream specifications (CAS, CIS, CSS, STS).

3. **Verification Traceability**: SDS design components are verified through test specifications (STS) to ensure design objectives are met.

4. **Change Traceability**: Changes to SDS components are documented in change history with impact analysis on dependent specifications.

**Traceability Maintenance:**

- Trace IDs are permanently assigned and never reused
- Traceability matrix is maintained throughout the project lifecycle
- Broken traceability links are identified and resolved immediately
- Traceability impact analysis is performed for all design changes

---

## Appendix B. Authoring and Structural Constraints (Informative)

- Section hierarchy and numbering are fixed per SDS 2.1 template
- All design items MUST declare an ID in the format SDS-<TYPE>-<NNN>
- Free-form narrative outside defined fields is not allowed
- Traceability sections are mandatory for all design components
- Language of content follows `specs.language` setting in config.yaml

---

## Appendix C. Notes

**SDS Version History:**
- Version 2.1: Added User Management design architecture with authentication/authorization separation, user lifecycle management, and administrative functions
- Version 2.0: Refactored to SDS 2.1 template format with enhanced abstract design focus and improved implementation detail delegation to CAS/CIS/CSS specifications.

**Key Changes from Version 1.0:**
- Restructured from 9 sections to 8 sections to align with SDS 2.1 template
- Enhanced focus on abstract design concepts vs. concrete implementations
- Improved separation between SDS (abstract design) and CAS/CIS/CSS (implementation details)
- Updated Trace ID format and traceability requirements
- Strengthened traceability policy and maintenance guidelines

**Key Changes from Version 2.0:**
- Added User Management Module Design (SDS-DES-APP-005) for profile management and user administration
- Added Authorization Manager Design (SDS-DES-APP-006) separating authentication from authorization
- Enhanced Authentication Module Design (SDS-DES-APP-004) with account status validation
- Added User Profile Update Flow (SDS-FLW-003) and User Account Deletion Flow (SDS-FLW-004)
- Added Authentication and Authorization Error Handling (SDS-ERR-AUTH-001)
- Added User Management Error Handling (SDS-ERR-USER-001)
- Enhanced Database Schema Design (SDS-DES-DATA-001) with soft delete support
- Updated API Layer Design to include user management endpoints
- Updated SRS version reference from 1.0 to 1.1

**Implementation Detail Allocation:**
Concrete programming language implementations, file structures, and deployment configurations are appropriately documented in:
- **CAS.md** - Contract Architecture Specification: Programming architecture constraints and language-specific patterns
- **CIS.md** - Contract Implementation Specification: Conceptual decision structures with implementation guidance
- **CSS.md** - Contract Source Specification: Code structure definitions and file organization

---

**END OF SDS DOCUMENT**

---
