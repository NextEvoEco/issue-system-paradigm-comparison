---
id: css
document: Coding Structure Specification
version: 1.0.0
status: Draft
author: Spark Tsai
created: 2026-05-28
updated: 2026-05-28
---

# Coding Structure Specification (CSS)

> This document defines **code structure and organization** based on **conceptual implementation guidance (CIS)**.
>
> **CSS Primary Scope:**
> - **Package Structure** - Directory organization and module boundaries for frontend and backend
> - **Class Structures** - Class definitions with clear responsibilities and interfaces
> - **Function Signatures** - Function interfaces with responsibilities and parameters
> - **File Organization** - File-level code organization and module structure
> - **Structural Responsibility** - What each structural element is responsible for (not how it behaves)
>
> **Relationship to Other Specifications:**
> - **CIS** provides conceptual implementation approach → CSS defines concrete structure
> - **SDS** provides abstract design → CSS provides code-level organization
> - **CAS** provides architectural constraints → CSS provides module structure within constraints
>
> This document **does NOT define behaviors, logic, algorithms, or implementation details**.
> It focuses on **structural definitions and responsibility boundaries** for code organization.

---

## Change History

| Version | Date       | Author     | Description                             |
| ------- | ---------- | ---------- | --------------------------------------- |
| 1.0.0   | 2026-05-28 | Spark Tsai | Initial CSS for Issue Management System |

---

## 1. Introduction

### 1.1 Purpose

This Coding Structure Specification (CSS) defines the concrete code structure and organization for the Issue Management System based on the conceptual implementation guidance provided in the CIS. While the CIS explains HOW to approach implementing features conceptually, this CSS defines the exact structural elements—packages, classes, functions, and files—that will implement those concepts.

The CSS serves as the bridge between conceptual implementation approach and actual code implementation, providing developers with precise structural guidance for organizing code within the architectural framework defined by the CAS.

### 1.2 Scope

The CSS covers code structure for:

- **Frontend Structure** - React + TypeScript component architecture and file organization
- **Backend Structure** - Python FastAPI service architecture and module organization
- **Data Access Structure** - SQLAlchemy ORM model and repository organization
- **Integration Structure** - HTTP client, API routing, and middleware structure
- **Testing Structure** - Test file organization and test structure
- **Configuration Structure** - Configuration file organization and environment setup

The CSS focuses on structural definitions and responsibility boundaries, leaving behavioral implementation to individual developers following this structure.

### 1.3 Definitions, Acronyms, Abbreviations

| Term | Description                             |
| ---- | --------------------------------------- |
| CSS  | Coding Structure Specification          |
| CIS  | Conceptual Implementation Specification |
| CAS  | Coding Architecture Specification       |
| SDS  | Software Design Specification           |
| PK   | Package                                 |
| CL   | Class                                   |
| FN   | Function                                |
| FL   | File                                    |
| ORM  | Object-Relational Mapping               |
| SPA  | Single Page Application                 |

### 1.4 References

| Document                  | Version | Location                        |
| ------------------------- | ------- | ------------------------------- |
| Project Requirements      | 1.0     | docs/objective/t001-init.md     |
| Software Requirements     | 1.0     | docs/specs/srs.md               |
| Software Design           | 1.0     | docs/specs/sds.md               |
| Coding Architecture       | 1.0     | docs/specs/cas.md               |
| Conceptual Implementation | 1.0     | docs/specs/cis.md               |
| Contract Coding Skill     | 2.3     | .claude/skills/contract-coding/ |

### 1.5 Document Overview

This CSS is organized as follows:

- **Section 1**: Introduction - Purpose, scope, and overview of the CSS
- **Section 2**: Frontend Structure - React + TypeScript component and file structure
- **Section 3**: Backend Structure - Python FastAPI service and module structure
- **Section 4**: Data Access Structure - SQLAlchemy ORM and repository structure
- **Section 5**: Integration Structure - HTTP client, API routing, and middleware structure
- **Section 6**: Testing Structure - Test file organization
- **Section 7**: Configuration Structure - Configuration and environment file organization

The structure follows the implementation sequence defined in the CIS, organizing elements from foundational to feature-specific.

---

## 2. Frontend Structure

### 2.1 Frontend Package Structure

#### PK-FE-001

**TITLE**
Frontend Root Package

**DESCRIPTION**
Root package for the React + TypeScript frontend application, containing all frontend source code organized by functional modules and shared utilities.

**RESPONSIBILITIES**
- Provide top-level organization for all frontend code
- Contain application entry point and routing configuration
- Organize features, components, utilities, and shared resources
- Export main application component for bundling

**CONTAINS**
- Application entry point (main.tsx, App.tsx)
- Route definitions and navigation structure
- Feature-specific packages (auth, issues, comments)
- Shared UI component library
- Utilities and helper functions
- Static assets (styles, images)

**TRACE**
- CIS: IG-FND-001, IG-UI-001
- SDS: SDS-DES-UI-001
- CAS: CAS-M-FE-001, CAS-DC-ARCH-001

---

#### PK-FE-002

**TITLE**
Authentication Feature Package

**DESCRIPTION**
Package containing all authentication-related frontend components, hooks, and utilities for user registration, login, logout, and session management.

**RESPONSIBILITIES**
- Provide authentication UI components (login form, registration form)
- Manage authentication state through React context
- Handle authentication API calls and token management
- Provide authentication hooks for use across application
- Handle protected route logic and authentication guards

**CONTAINS**
- Login component (LoginPage.tsx)
- Registration component (RegisterPage.tsx)
- Authentication context (AuthContext.tsx)
- Authentication hooks (useAuth.ts)
- Authentication API client functions
- Protected route component (ProtectedRoute.tsx)

**TRACE**
- CIS: IG-AUTH-001
- SDS: SDS-DES-AUTH-001
- CAS: CAS-M-FE-001, CAS-INT-STATE-001

---

#### PK-FE-003

**TITLE**
Issue Management Feature Package

**DESCRIPTION**
Package containing all issue management frontend components, hooks, and utilities for issue listing, detail view, creation, editing, and deletion.

**RESPONSIBILITIES**
- Provide issue management UI components (issue list, issue detail, issue forms)
- Manage issue state through React context and custom hooks
- Handle issue API calls and state synchronization
- Provide issue filtering and search functionality
- Handle issue CRUD operations with optimistic updates

**CONTAINS**
- Issue list component (IssueListPage.tsx, IssueTable.tsx)
- Issue detail component (IssueDetailPage.tsx, IssueCard.tsx)
- Issue form components (IssueForm.tsx, IssueFormField.tsx)
- Issue context and hooks (IssueContext.tsx, useIssues.ts)
- Issue API client functions
- Issue filtering and search utilities

**TRACE**
- CIS: IG-ISSUE-001
- SDS: SDS-DES-ISSUE-001
- CAS: CAS-M-FE-001, CAS-INT-STATE-001

---

#### PK-FE-004

**TITLE**
Comment Feature Package

**DESCRIPTION**
Package containing all comment-related frontend components and utilities for displaying and creating comments on issues.

**RESPONSIBILITIES**
- Provide comment UI components (comment list, comment item, comment form)
- Handle comment API calls and state updates
- Display comment threads within issue detail view
- Manage comment creation and display logic
- Handle comment validation and error states

**CONTAINS**
- Comment list component (CommentList.tsx)
- Comment item component (CommentItem.tsx)
- Comment form component (CommentForm.tsx)
- Comment hooks (useComments.ts)
- Comment API client functions
- Comment utilities and helpers

**TRACE**
- CIS: IG-COMMENT-001
- SDS: SDS-DES-COMMENT-001
- CAS: CAS-M-FE-001

---

#### PK-FE-005

**TITLE**
Shared UI Components Package

**DESCRIPTION**
Package containing reusable UI components that form the design system foundation, following the developer-tool aesthetic with consistent styling and behavior.

**RESPONSIBILITIES**
- Provide base UI components (button, input, card, table)
- Implement consistent styling and interaction patterns
- Ensure responsive design across all components
- Provide accessibility features for all components
- Maintain design system consistency across application

**CONTAINS**
- Base components (Button.tsx, Input.tsx, Card.tsx, Table.tsx)
- Layout components (Header.tsx, Navigation.tsx, Layout.tsx)
- Form components (Form.tsx, FormField.tsx, Label.tsx)
- Feedback components (Alert.tsx, LoadingSpinner.tsx, ErrorMessage.tsx)
- Modal and dialog components (Modal.tsx, ConfirmDialog.tsx)

**TRACE**
- CIS: IG-UI-001
- SDS: SDS-DES-UI-001
- CAS: CAS-M-FE-001, CAS-TC-FE-001, CAS-DC-ARCH-001

---

#### PK-FE-006

**TITLE**
Utilities and Helpers Package

**DESCRIPTION**
Package containing shared utility functions, helper modules, and common code used across the frontend application.

**RESPONSIBILITIES**
- Provide date formatting and manipulation utilities
- Provide string validation and transformation utilities
- Provide HTTP client wrapper with authentication
- Provide error handling and transformation utilities
- Provide constants and configuration values

**CONTAINS**
- Date utilities (formatDate.ts, getRelativeTime.ts)
- String utilities (truncate.ts, slugify.ts)
- Validation utilities (validators.ts)
- HTTP client (apiClient.ts)
- Error utilities (errorHandler.ts)
- Constants (constants.ts, enums.ts)

**TRACE**
- CIS: IG-FND-001, IG-UI-001
- SDS: SDS-XCUT-002, SDS-XCUT-003
- CAS: CAS-TC-FE-001, CAS-TC-FE-002

---

### 2.2 Frontend Classes and Components

#### CL-FE-001

**TITLE**
Authentication Context Class

**DESCRIPTION**
React context provider component that manages global authentication state and provides authentication operations to all child components.

**RESPONSIBILITIES**
- Store and provide authentication state (user, session token, loading state)
- Provide login, logout, and registration functions
- Handle session validation and expiration
- Manage authentication state persistence
- Provide authentication status utilities

**PROVIDES**
- AuthContext: React context with authentication state and operations
- useAuth(): Custom hook for accessing authentication context
- login(): Authentication function with credential validation
- logout(): Session termination function
- register(): User registration function
- refreshToken(): Session token refresh function
- isAuthenticated(): Authentication status check function

**TRACE**
- CIS: IG-AUTH-001, IG-STATE-001
- SDS: SDS-DES-AUTH-001, SDS-DES-UI-001
- CAS: CAS-INT-STATE-001, CAS-IC-FE-BE-001

---

#### CL-FE-002

**TITLE**
Issue Context Class

**DESCRIPTION**
React context provider component that manages global issue state and provides issue operations to all child components.

**RESPONSIBILITIES**
- Store and provide issue data (issue list, current issue, loading states)
- Provide issue CRUD operations (create, read, update, delete)
- Handle issue filtering and search state
- Manage optimistic updates and rollback on error
- Provide issue state synchronization with backend

**PROVIDES**
- IssueContext: React context with issue state and operations
- useIssues(): Custom hook for accessing issue context
- getIssues(): Fetch issue list with filtering
- getIssue(): Fetch single issue by ID
- createIssue(): Create new issue
- updateIssue(): Update existing issue
- deleteIssue(): Delete issue
- searchIssues(): Search issues by title
- filterIssues(): Filter issues by criteria

**TRACE**
- CIS: IG-ISSUE-001, IG-STATE-001
- SDS: SDS-DES-ISSUE-001, SDS-DES-UI-001
- CAS: CAS-INT-STATE-001, CAS-IC-FE-BE-001

---

#### CL-FE-003

**TITLE**
Main Application Component

**DESCRIPTION**
Root React component that defines the overall application structure, routing, and layout containers for the entire SPA.

**RESPONSIBILITIES**
- Define application routing structure
- Provide global layout with header navigation
- Wrap application with context providers
- Handle authentication-based route protection
- Provide error boundary for error handling

**PROVIDES**
- App: Main application component
- Routes: Route definitions for all pages
- Layout: Global layout with navigation
- ErrorBoundary: Error handling wrapper
- Context providers: Authentication and issue contexts

**TRACE**
- CIS: IG-FND-001, IG-UI-001
- SDS: SDS-DES-UI-001
- CAS: CAS-M-FE-001, CAS-DC-ARCH-001

---

### 2.3 Frontend Functions

#### FN-FE-001

**TITLE**
API Client Function

**DESCRIPTION**
HTTP client wrapper function that handles all communication with the backend API, including authentication, error handling, and response parsing.

**RESPONSIBILITIES**
- Execute HTTP requests (GET, POST, PUT, DELETE)
- Include authentication headers in requests
- Handle request/response transformation
- Process HTTP errors and API error responses
- Handle session expiration and re-authentication
- Provide loading state management

**PARAMETERS**
- url: string - API endpoint URL
- method: 'GET' | 'POST' | 'PUT' | 'DELETE' - HTTP method
- data?: object - Request body data
- config?: object - Additional request configuration

**RETURNS**
- Promise<Response> - Parsed API response with data and metadata

**TRACE**
- CIS: IG-API-001, IG-STATE-001
- SDS: SDS-INT-003
- CAS: CAS-IC-FE-BE-001, CAS-INT-API-001

---

#### FN-FE-002

**TITLE**
Authentication API Functions

**DESCRIPTION**
Collection of API communication functions specifically for authentication operations: login, registration, logout, and session validation.

**RESPONSIBILITIES**
- Send login request to backend with credentials
- Send registration request with user data
- Send logout request to invalidate session
- Validate session status with backend
- Handle authentication-specific errors
- Transform authentication responses

**CONTAINS**
- login(username, password): Authenticate user and receive session token
- register(username, password): Create new user account
- logout(): Invalidate current session
- validateSession(): Check session validity
- refreshToken(): Refresh expired session token

**TRACE**
- CIS: IG-AUTH-001, IG-API-001
- SDS: SDS-DES-AUTH-001, SDS-INT-001
- CAS: CAS-IC-FE-BE-001, CAS-INT-API-001

---

#### FN-FE-003

**TITLE**
Issue API Functions

**DESCRIPTION**
Collection of API communication functions for issue management operations: CRUD operations, filtering, and search.

**RESPONSIBILITIES**
- Fetch issue list from backend
- Fetch single issue by ID
- Create new issue via API
- Update existing issue via API
- Delete issue via API
- Search issues by title
- Filter issues by status, priority, assignee

**CONTAINS**
- getIssues(params): Fetch paginated issue list
- getIssue(id): Fetch single issue detail
- createIssue(data): Create new issue
- updateIssue(id, data): Update existing issue
- deleteIssue(id): Delete issue
- searchIssues(query): Search issues by title
- filterIssues(filters): Filter issues by criteria

**TRACE**
- CIS: IG-ISSUE-001, IG-API-001
- SDS: SDS-DES-ISSUE-001, SDS-INT-001
- CAS: CAS-IC-FE-BE-001, CAS-INT-API-001

---

#### FN-FE-004

**TITLE**
Comment API Functions

**DESCRIPTION**
Collection of API communication functions for comment operations: fetching comments for issues and creating new comments.

**RESPONSIBILITIES**
- Fetch comments for specific issue
- Create new comment on issue
- Handle comment-specific errors
- Transform comment responses

**CONTAINS**
- getComments(issueId): Fetch comments for issue
- createComment(issueId, content): Create new comment

**TRACE**
- CIS: IG-COMMENT-001, IG-API-001
- SDS: SDS-DES-COMMENT-001, SDS-INT-001
- CAS: CAS-IC-FE-BE-001, CAS-INT-API-001

---

### 2.4 Frontend Files

#### FL-FE-001

**TITLE**
Application Entry Point File

**DESCRIPTION**
Main TypeScript file that initializes the React application, sets up root rendering, and configures application-level providers and settings.

**RESPONSIBILITIES**
- Import and render root App component
- Set up React strict mode
- Configure application-level providers
- Initialize application-level services
- Handle application bootstrap

**FILE_LOCATION**
- src/frontend/main.tsx

**TRACE**
- CIS: IG-FND-001
- SDS: SDS-OVW-001
- CAS: CAS-M-FE-001, CAS-TC-FE-001

---

#### FL-FE-002

**TITLE**
Application Component File

**DESCRIPTION**
React component file that defines the main application structure with routing, layout, and error boundaries.

**RESPONSIBILITIES**
- Define application routing structure
- Provide global layout with navigation
- Set up error boundaries
- Configure context providers
- Handle authentication-based redirects

**FILE_LOCATION**
- src/frontend/App.tsx

**TRACE**
- CIS: IG-FND-001, IG-UI-001
- SDS: SDS-DES-UI-001
- CAS: CAS-M-FE-001, CAS-DC-ARCH-001

---

#### FL-FE-003

**TITLE**
Authentication Context File

**DESCRIPTION**
React context file that defines authentication state management, context provider, and authentication operations.

**RESPONSIBILITIES**
- Define authentication context structure
- Provide authentication context provider
- Implement authentication operations
- Handle session management
- Export authentication hooks

**FILE_LOCATION**
- src/frontend/contexts/AuthContext.tsx

**TRACE**
- CIS: IG-AUTH-001, IG-STATE-001
- SDS: SDS-DES-AUTH-001, SDS-DES-UI-001
- CAS: CAS-INT-STATE-001

---

#### FL-FE-004

**TITLE**
Issue Context File

**DESCRIPTION**
React context file that defines issue state management, context provider, and issue operations.

**RESPONSIBILITIES**
- Define issue context structure
- Provide issue context provider
- Implement issue CRUD operations
- Handle filtering and search state
- Export issue hooks

**FILE_LOCATION**
- src/frontend/contexts/IssueContext.tsx

**TRACE**
- CIS: IG-ISSUE-001, IG-STATE-001
- SDS: SDS-DES-ISSUE-001, SDS-DES-UI-001
- CAS: CAS-INT-STATE-001

---

## 3. Backend Structure

### 3.1 Backend Package Structure

#### PK-BE-001

**TITLE**
Backend Root Package

**DESCRIPTION**
Root package for the Python FastAPI backend application, containing all backend source code organized by functional modules and shared utilities.

**RESPONSIBILITIES**
- Provide top-level organization for all backend code
- Contain application entry point and configuration
- Organize API routers, services, models, and utilities
- Export main application instance for server startup

**CONTAINS**
- Application entry point (main.py)
- API router aggregation and configuration
- Service layer modules (auth, issues, comments)
- Data access layer (models, repositories)
- Middleware and utilities
- Configuration and environment setup

**TRACE**
- CIS: IG-FND-001
- SDS: SDS-OVW-001, SDS-DES-DB-001
- CAS: CAS-M-BE-001, CAS-DC-ARCH-002

---

#### PK-BE-002

**TITLE**
Authentication Service Package

**DESCRIPTION**
Package containing authentication business logic, user management, and session management services.

**RESPONSIBILITIES**
- Handle user registration logic
- Handle user login and credential verification
- Manage session creation and validation
- Handle logout and session invalidation
- Provide password hashing and verification
- Enforce authentication business rules

**CONTAINS**
- Authentication service (auth_service.py)
- User service (user_service.py)
- Session service (session_service.py)
- Password utilities (password_utils.py)
- Authentication exceptions (auth_exceptions.py)

**TRACE**
- CIS: IG-AUTH-001
- SDS: SDS-DES-AUTH-001
- CAS: CAS-M-BE-001, CAS-INT-SVC-001

---

#### PK-BE-003

**TITLE**
Issue Management Service Package

**DESCRIPTION**
Package containing issue management business logic, CRUD operations, and business rule enforcement.

**RESPONSIBILITIES**
- Handle issue creation with validation
- Handle issue retrieval and listing
- Handle issue updates with business rule validation
- Handle issue deletion with authorization checks
- Enforce status transition rules
- Handle filtering and search logic
- Provide issue authorization checks

**CONTAINS**
- Issue service (issue_service.py)
- Issue validation (issue_validation.py)
- Issue authorization (issue_authorization.py)
- Issue business rules (issue_business_rules.py)
- Issue exceptions (issue_exceptions.py)

**TRACE**
- CIS: IG-ISSUE-001
- SDS: SDS-DES-ISSUE-001
- CAS: CAS-M-BE-001, CAS-INT-SVC-001

---

#### PK-BE-004

**TITLE**
Comment Service Package

**DESCRIPTION**
Package containing comment system business logic and comment-related operations.

**RESPONSIBILITIES**
- Handle comment creation with validation
- Handle comment retrieval for issues
- Enforce comment authorization rules
- Validate parent issue existence
- Handle comment deletion

**CONTAINS**
- Comment service (comment_service.py)
- Comment validation (comment_validation.py)
- Comment authorization (comment_authorization.py)
- Comment exceptions (comment_exceptions.py)

**TRACE**
- CIS: IG-COMMENT-001
- SDS: SDS-DES-COMMENT-001
- CAS: CAS-M-BE-001, CAS-INT-SVC-001

---

#### PK-BE-005

**TITLE**
Data Access Layer Package

**DESCRIPTION**
Package containing database models, SQLAlchemy ORM definitions, and repository implementations.

**RESPONSIBILITIES**
- Define SQLAlchemy ORM models
- Provide repository interfaces and implementations
- Handle database session management
- Provide database query operations
- Handle database transactions and rollbacks

**CONTAINS**
- Database models (models.py)
- Base repository (base_repository.py)
- User repository (user_repository.py)
- Issue repository (issue_repository.py)
- Comment repository (comment_repository.py)
- Session repository (session_repository.py)
- Database session management (database.py)

**TRACE**
- CIS: IG-DATA-001
- SDS: SDS-DES-DB-001, SDS-INT-002
- CAS: CAS-M-DA-001, CAS-IC-DB-001

---

#### PK-BE-006

**TITLE**
API Router Package

**DESCRIPTION**
Package containing FastAPI router definitions for all API endpoints, organized by feature domain.

**RESPONSIBILITIES**
- Define API endpoint routes
- Handle request/response validation
- Integrate with service layer for business logic
- Handle API-level error responses
- Provide API documentation through decorators

**CONTAINS**
- Authentication router (auth_router.py)
- Issue router (issue_router.py)
- Comment router (comment_router.py)
- Router aggregation (api.py)
- Request/response schemas (schemas.py)
- API middleware (middleware.py)

**TRACE**
- CIS: IG-API-001
- SDS: SDS-INT-001
- CAS: CAS-INT-API-001, CAS-INT-SVC-001

---

#### PK-BE-007

**TITLE**
Database Administration Package

**DESCRIPTION**
Package containing database initialization, migration scripts, and administrative utilities.

**RESPONSIBILITIES**
- Provide database initialization scripts
- Handle Alembic migration configuration
- Provide database seeding and default data
- Handle initial administrator account creation
- Provide database backup and restore utilities

**CONTAINS**
- Database initialization script (init_db.py)
- Alembic configuration (alembic.ini, env.py)
- Migration scripts directory (migrations/)
- Database seeding utilities (seed_db.py)
- Backup utilities (backup_db.py)

**TRACE**
- CIS: IG-FND-001, IG-DEPLOY-001
- SDS: SDS-DES-DB-001, SDS-OPS-002
- CAS: CAS-INT-MIG-001, CAS-M-DA-001

---

### 3.2 Backend Classes

#### CL-BE-001

**TITLE**
User Model Class

**DESCRIPTION**
SQLAlchemy ORM model representing the users table with user authentication and profile data.

**RESPONSIBILITIES**
- Define user table schema and columns
- Provide user attribute accessors
- Handle password hashing and verification
- Define user relationships to issues and comments
- Provide user validation and constraints

**ATTRIBUTES**
- id: int - Primary key
- username: str - Unique username
- password_hash: str - Hashed password
- created_at: datetime - Account creation timestamp
- updated_at: datetime - Last update timestamp
- issues_reported: Relationship - Issues reported by user
- issues_assigned: Relationship - Issues assigned to user
- comments: Relationship - Comments created by user

**METHODS**
- set_password(password): Hash and set password
- verify_password(password): Verify password against hash
- __repr__: String representation of user

**TRACE**
- CIS: IG-AUTH-001, IG-DATA-001
- SDS: SDS-INT-002, SDS-DES-AUTH-001
- CAS: CAS-M-DA-001, CAS-IC-DB-001

---

#### CL-BE-002

**TITLE**
Issue Model Class

**DESCRIPTION**
SQLAlchemy ORM model representing the issues table with issue data and relationships to users and comments.

**RESPONSIBILITIES**
- Define issue table schema and columns
- Provide issue attribute accessors
- Define relationships to users (reporter, assignee)
- Define relationship to comments
- Provide issue validation and constraints
- Handle issue status and priority enums

**ATTRIBUTES**
- id: int - Primary key
- title: str - Issue title
- description: str - Issue description
- status: IssueStatus - Issue status enum
- priority: Priority - Issue priority enum
- assignee_id: int - Foreign key to assigned user
- reporter_id: int - Foreign key to reporter user
- created_at: datetime - Creation timestamp
- updated_at: datetime - Last update timestamp
- assignee: Relationship - Assigned user
- reporter: Relationship - Reporter user
- comments: Relationship - Issue comments

**METHODS**
- can_be_edited_by(user): Check edit permission
- can_be_deleted_by(user): Check delete permission
- is_valid_status_transition(new_status): Validate status change
- __repr__: String representation of issue

**TRACE**
- CIS: IG-ISSUE-001, IG-DATA-001
- SDS: SDS-INT-002, SDS-DES-ISSUE-001
- CAS: CAS-M-DA-001, CAS-IC-DB-001

---

#### CL-BE-003

**TITLE**
Comment Model Class

**DESCRIPTION**
SQLAlchemy ORM model representing the comments table with comment data and relationships to issues and users.

**RESPONSIBILITIES**
- Define comment table schema and columns
- Provide comment attribute accessors
- Define relationships to issues and users
- Provide comment validation and constraints
- Handle comment timestamp management

**ATTRIBUTES**
- id: int - Primary key
- content: str - Comment text content
- issue_id: int - Foreign key to parent issue
- author_id: int - Foreign key to author user
- created_at: datetime - Creation timestamp
- issue: Relationship - Parent issue
- author: Relationship - Comment author

**METHODS**
- can_be_deleted_by(user): Check delete permission
- __repr__: String representation of comment

**TRACE**
- CIS: IG-COMMENT-001, IG-DATA-001
- SDS: SDS-INT-002, SDS-DES-COMMENT-001
- CAS: CAS-M-DA-001, CAS-IC-DB-001

---

#### CL-BE-004

**TITLE**
Session Model Class

**DESCRIPTION**
SQLAlchemy ORM model representing the sessions table with session data for authentication and session management.

**RESPONSIBILITIES**
- Define session table schema and columns
- Provide session attribute accessors
- Define relationship to users
- Handle session expiration checking
- Provide session validation

**ATTRIBUTES**
- id: str - Session identifier (primary key)
- user_id: int - Foreign key to user
- expires_at: datetime - Session expiration timestamp
- created_at: datetime - Session creation timestamp
- last_accessed: datetime - Last access timestamp
- user: Relationship - Associated user

**METHODS**
- is_expired(): Check if session is expired
- refresh(): Update last accessed timestamp
- __repr__: String representation of session

**TRACE**
- CIS: IG-AUTH-001, IG-DATA-001
- SDS: SDS-INT-002, SDS-DES-AUTH-001
- CAS: CAS-M-DA-001, CAS-IC-DB-001

---

#### CL-BE-005

**TITLE**
Authentication Service Class

**DESCRIPTION**
Service class containing authentication business logic, user management, and session management operations.

**RESPONSIBILITIES**
- Handle user registration with validation
- Handle user login with credential verification
- Manage session creation and deletion
- Provide session validation
- Handle password hashing and verification
- Enforce authentication business rules

**METHODS**
- register_user(username, password): Create new user account
- authenticate_user(username, password): Verify credentials and create session
- create_session(user): Create session for authenticated user
- validate_session(session_id): Validate session and return user
- invalidate_session(session_id): Delete session
- logout_user(session_id): Invalidate user session
- hash_password(password): Hash password using bcrypt
- verify_password(password, hash): Verify password against hash

**TRACE**
- CIS: IG-AUTH-001, IG-SEC-001
- SDS: SDS-DES-AUTH-001, SDS-XCUT-001
- CAS: CAS-M-BE-001, CAS-INT-SVC-001

---

#### CL-BE-006

**TITLE**
Issue Service Class

**DESCRIPTION**
Service class containing issue management business logic, CRUD operations, and business rule enforcement.

**RESPONSIBILITIES**
- Handle issue creation with validation
- Handle issue retrieval and listing
- Handle issue updates with business rule validation
- Handle issue deletion with authorization checks
- Enforce status transition rules
- Handle filtering and search logic
- Provide issue authorization checks

**METHODS**
- create_issue(title, description, status, priority, assignee_id, reporter_id): Create new issue
- get_issue(issue_id): Retrieve single issue
- list_issues(filters, pagination): Retrieve paginated issue list
- update_issue(issue_id, updates, user): Update issue with authorization
- delete_issue(issue_id, user): Delete issue with authorization
- search_issues(query): Search issues by title
- can_user_edit_issue(user, issue): Check edit permission
- can_user_delete_issue(user, issue): Check delete permission
- is_valid_status_transition(current_status, new_status): Validate status change

**TRACE**
- CIS: IG-ISSUE-001
- SDS: SDS-DES-ISSUE-001, SDS-ERR-002
- CAS: CAS-M-BE-001, CAS-INT-SVC-001

---

#### CL-BE-007

**TITLE**
Comment Service Class

**DESCRIPTION**
Service class containing comment system business logic and comment operations.

**RESPONSIBILITIES**
- Handle comment creation with validation
- Handle comment retrieval for issues
- Enforce comment authorization rules
- Validate parent issue existence
- Handle comment deletion

**METHODS**
- create_comment(issue_id, content, author_id): Create new comment
- get_comments_for_issue(issue_id): Retrieve comments for issue
- delete_comment(comment_id, user): Delete comment with authorization
- can_user_delete_comment(user, comment): Check delete permission
- validate_issue_exists(issue_id): Validate parent issue

**TRACE**
- CIS: IG-COMMENT-001
- SDS: SDS-DES-COMMENT-001
- CAS: CAS-M-BE-001, CAS-INT-SVC-001

---

#### CL-BE-008

**TITLE**
Base Repository Class

**DESCRIPTION**
Abstract base repository class defining common database operations and providing template for specific repository implementations.

**RESPONSIBILITIES**
- Define common database operation interface
- Provide generic CRUD operations
- Handle database session management
- Provide transaction management
- Define repository interface contract

**METHODS**
- get(id): Retrieve entity by ID
- list(filters, pagination): Retrieve entity list
- create(entity): Create new entity
- update(id, updates): Update entity
- delete(id): Delete entity
- exists(id): Check entity existence
- count(filters): Count entities

**TRACE**
- CIS: IG-DATA-001
- SDS: SDS-INT-002, SDS-DES-DB-001
- CAS: CAS-M-DA-001, CAS-DC-ARCH-002

---

#### CL-BE-009

**TITLE**
User Repository Class

**DESCRIPTION**
Repository class implementing user-specific database operations, inheriting from base repository.

**RESPONSIBILITIES**
- Provide user CRUD operations
- Handle user-specific queries
- Find user by username
- Check username uniqueness
- Handle user relationship loading

**METHODS**
- find_by_username(username): Find user by username
- username_exists(username): Check username uniqueness
- find_with_sessions(user_id): Find user with session relationships
- find_with_issues(user_id): Find user with issue relationships

**TRACE**
- CIS: IG-AUTH-001, IG-DATA-001
- SDS: SDS-DES-AUTH-001, SDS-INT-002
- CAS: CAS-M-DA-001, CAS-IC-DB-001

---

#### CL-BE-010

**TITLE**
Issue Repository Class

**DESCRIPTION**
Repository class implementing issue-specific database operations, inheriting from base repository.

**RESPONSIBILITIES**
- Provide issue CRUD operations
- Handle issue-specific queries
- Support filtering and search
- Handle pagination
- Manage issue relationships

**METHODS**
- find_with_comments(issue_id): Find issue with comment relationships
- find_with_assignee(issue_id): Find issue with assignee relationship
- search_by_title(query): Search issues by title
- filter_by_status(status): Filter issues by status
- filter_by_assignee(assignee_id): Filter issues by assignee
- filter_by_priority(priority): Filter issues by priority

**TRACE**
- CIS: IG-ISSUE-001, IG-DATA-001
- SDS: SDS-DES-ISSUE-001, SDS-INT-002
- CAS: CAS-M-DA-001, CAS-IC-DB-001

---

#### CL-BE-011

**TITLE**
Comment Repository Class

**DESCRIPTION**
Repository class implementing comment-specific database operations, inheriting from base repository.

**RESPONSIBILITIES**
- Provide comment CRUD operations
- Handle comment-specific queries
- Find comments by issue
- Handle comment relationships
- Support chronological ordering

**METHODS**
- find_by_issue(issue_id): Find comments by issue
- find_with_author(comment_id): Find comment with author relationship
- find_chronological(issue_id): Find comments in chronological order

**TRACE**
- CIS: IG-COMMENT-001, IG-DATA-001
- SDS: SDS-DES-COMMENT-001, SDS-INT-002
- CAS: CAS-M-DA-001, CAS-IC-DB-001

---

#### CL-BE-012

**TITLE**
Session Repository Class

**DESCRIPTION**
Repository class implementing session-specific database operations, inheriting from base repository.

**RESPONSIBILITIES**
- Provide session CRUD operations
- Handle session-specific queries
- Find session by ID
- Clean expired sessions
- Handle session relationships

**METHODS**
- find_by_session_id(session_id): Find session by ID
- find_by_user(user_id): Find sessions by user
- delete_expired_sessions(): Remove expired sessions
- delete_user_sessions(user_id): Delete all user sessions
- is_valid_session(session_id): Check session validity

**TRACE**
- CIS: IG-AUTH-001, IG-DATA-001
- SDS: SDS-DES-AUTH-001, SDS-INT-002
- CAS: CAS-M-DA-001, CAS-IC-DB-001

---

### 3.3 Backend Functions

#### FN-BE-001

**TITLE**
Database Initialization Function

**DESCRIPTION**
Function that initializes the database schema, creates default data, and creates the initial administrator account.

**RESPONSIBILITIES**
- Create database schema if not exists
- Run all pending migrations
- Create default configuration data
- Create initial administrator account
- Ensure idempotent execution (safe to run multiple times)
- Handle initialization errors

**PARAMETERS**
- database_url: str - Database connection string
- admin_username: str - Default admin username
- admin_password: str - Default admin password

**RETURNS**
- success: bool - Initialization success status
- message: str - Initialization result message

**TRACE**
- CIS: IG-FND-001, IG-DEPLOY-001
- SDS: SDS-DES-DB-001, SDS-OPS-001
- CAS: CAS-INT-MIG-001, CAS-M-DA-001

---

#### FN-BE-002

**TITLE**
Session Validation Middleware Function

**DESCRIPTION**
FastAPI middleware function that validates session tokens on protected endpoints and injects user context into request state.

**RESPONSIBILITIES**
- Extract session token from request headers
- Validate session with database
- Inject user context into request state
- Handle expired or invalid sessions
- Return 401 Unauthorized for invalid sessions
- Update session last accessed timestamp

**PARAMETERS**
- request: Request - FastAPI request object
- session_id: str - Session identifier from cookie/header

**RETURNS**
- Optional[User] - User object if session valid, None otherwise

**TRACE**
- CIS: IG-AUTH-001, IG-SEC-001
- SDS: SDS-DES-AUTH-001, SDS-XCUT-001
- CAS: CAS-INT-API-001, CAS-AC-SEC-002

---

#### FN-BE-003

**TITLE**
Error Handler Function

**DESCRIPTION**
Global error handler function that catches exceptions, transforms them into appropriate HTTP responses, and logs errors for debugging.

**RESPONSIBILITIES**
- Catch application exceptions
- Transform exceptions to HTTP status codes
- Return consistent error response format
- Log errors with context
- Handle validation errors
- Handle database errors
- Handle authentication/authorization errors

**PARAMETERS**
- request: Request - FastAPI request object
- exc: Exception - Caught exception

**RETURNS**
- JSONResponse - Formatted error response with status code

**TRACE**
- CIS: IG-API-001, IG-SEC-001
- SDS: SDS-ERR-001, SDS-ERR-002, SDS-ERR-003
- CAS: CAS-INT-API-001, CAS-AC-SEC-002

---

#### FN-BE-004

**TITLE**
Password Hashing Function

**DESCRIPTION**
Cryptographic utility function that hashes passwords using bcrypt with appropriate work factor for secure password storage.

**RESPONSIBILITIES**
- Hash passwords using bcrypt
- Generate unique salt for each password
- Use appropriate work factor (12 rounds)
- Return hashed password string
- Handle hashing errors

**PARAMETERS**
- password: str - Plain-text password

**RETURNS**
- str - Hashed password with salt

**TRACE**
- CIS: IG-AUTH-001, IG-SEC-001
- SDS: SDS-XCUT-001
- CAS: CAS-AC-SEC-002, CAS-M-BE-001

---

#### FN-BE-005

**TITLE**
Password Verification Function

**DESCRIPTION**
Cryptographic utility function that verifies plain-text passwords against hashed passwords using constant-time comparison.

**RESPONSIBILITIES**
- Verify password against hash
- Use constant-time comparison (timing attack safe)
- Return boolean verification result
- Handle verification errors

**PARAMETERS**
- password: str - Plain-text password to verify
- hashed_password: str - Hashed password to compare against

**RETURNS**
- bool - True if password matches, False otherwise

**TRACE**
- CIS: IG-AUTH-001, IG-SEC-001
- SDS: SDS-XCUT-001
- CAS: CAS-AC-SEC-002, CAS-M-BE-001

---

### 3.4 Backend Files

#### FL-BE-001

**TITLE**
Application Entry Point File

**DESCRIPTION**
Main Python file that initializes the FastAPI application, configures middleware, registers routers, and provides the application instance for server startup.

**RESPONSIBILITIES**
- Create FastAPI application instance
- Configure CORS middleware
- Register API routers
- Configure error handlers
- Configure database session
- Provide application startup/shutdown hooks

**FILE_LOCATION**
- src/backend/main.py

**TRACE**
- CIS: IG-FND-001
- SDS: SDS-OVW-001
- CAS: CAS-M-BE-001, CAS-INT-API-001

---

#### FL-BE-002

**TITLE**
Database Configuration File

**DESCRIPTION**
Configuration file that sets up SQLAlchemy database engine, session management, and provides database dependency injection for FastAPI.

**RESPONSIBILITIES**
- Create SQLAlchemy engine
- Configure session factory
- Provide database session dependency
- Handle database connection lifecycle
- Configure database connection pooling

**FILE_LOCATION**
- src/backend/database.py

**TRACE**
- CIS: IG-DATA-001, IG-FND-001
- SDS: SDS-INT-002, SDS-DES-DB-001
- CAS: CAS-M-DA-001, CAS-IC-DB-001

---

#### FL-BE-003

**TITLE**
Database Models File

**DESCRIPTION**
SQLAlchemy ORM model definitions file containing all database table models and their relationships.

**RESPONSIBILITIES**
- Define all database table models
- Define table schemas and columns
- Define relationships between models
- Define validation constraints
- Provide model serialization/deserialization

**FILE_LOCATION**
- src/backend/models.py

**TRACE**
- CIS: IG-DATA-001
- SDS: SDS-INT-002
- CAS: CAS-M-DA-001, CAS-IC-DB-001

---

#### FL-BE-004

**TITLE**
Pydantic Schemas File

**DESCRIPTION**
Pydantic model definitions for request/response validation, serialization, and API documentation.

**RESPONSIBILITIES**
- Define request validation schemas
- Define response serialization schemas
- Provide automatic API documentation
- Handle data validation
- Transform database models to API responses

**FILE_LOCATION**
- src/backend/schemas.py

**TRACE**
- CIS: IG-API-001
- SDS: SDS-INT-001
- CAS: CAS-INT-API-001, CAS-TC-BE-001

---

#### FL-BE-005

**TITLE**
API Router Aggregation File

**DESCRIPTION**
FastAPI router file that aggregates all feature routers and defines the main API prefix and structure.

**RESPONSIBILITIES**
- Aggregate all feature routers
- Define API version prefix
- Configure router-level middleware
- Provide API structure documentation

**FILE_LOCATION**
- src/backend/api.py

**TRACE**
- CIS: IG-API-001
- SDS: SDS-INT-001
- CAS: CAS-INT-API-001

---

#### FL-BE-006

**TITLE**
Database Initialization Script File

**DESCRIPTION**
Executable Python script that initializes the database, creates default data, and creates the initial administrator account.

**RESPONSIBILITIES**
- Initialize database schema
- Run database migrations
- Create default data
- Create administrator account
- Handle initialization errors
- Provide idempotent execution

**FILE_LOCATION**
- src/backend/scripts/init_db.py

**TRACE**
- CIS: IG-FND-001, IG-DEPLOY-001
- SDS: SDS-DES-DB-001, SDS-OPS-001
- CAS: CAS-INT-MIG-001, CAS-M-DA-001

---

## 4. Data Access Structure

### 4.1 Data Access Packages

#### PK-DA-001

**TITLE**
Database Models Package

**DESCRIPTION**
Package containing all SQLAlchemy ORM model definitions representing database tables and their relationships.

**RESPONSIBILITIES**
- Define database table schemas
- Provide ORM access to database tables
- Define model relationships and constraints
- Handle database queries through ORM
- Provide model validation and serialization

**CONTAINS**
- Base model class (Base.py)
- User model (User.py)
- Issue model (Issue.py)
- Comment model (Comment.py)
- Session model (Session.py)
- Enum definitions (enums.py)

**TRACE**
- CIS: IG-DATA-001
- SDS: SDS-INT-002, SDS-DES-DB-001
- CAS: CAS-M-DA-001, CAS-IC-DB-001

---

#### PK-DA-002

**TITLE**
Repository Package

**DESCRIPTION**
Package containing repository interface definitions and implementations for data access abstraction layer.

**RESPONSIBILITIES**
- Define repository interfaces
- Provide repository implementations
- Abstract database operations
- Handle database session management
- Provide transaction management

**CONTAINS**
- Base repository (base_repository.py)
- User repository (user_repository.py)
- Issue repository (issue_repository.py)
- Comment repository (comment_repository.py)
- Session repository (session_repository.py)

**TRACE**
- CIS: IG-DATA-001
- SDS: SDS-INT-002, SDS-DES-DB-001
- CAS: CAS-M-DA-001, CAS-DC-ARCH-002

---

### 4.2 Data Access Files

#### FL-DA-001

**TITLE**
Alembic Configuration File

**DESCRIPTION**
Alembic configuration file that sets up database migration environment, version control, and migration execution.

**RESPONSIBILITIES**
- Configure Alembic migration environment
- Define migration script location
- Configure database connection for migrations
- Provide migration execution commands
- Track migration history

**FILE_LOCATION**
- src/backend/alembic.ini (root)
- src/backend/alembic/env.py (environment)

**TRACE**
- CIS: IG-FND-001, IG-DEPLOY-001
- SDS: SDS-OPS-002
- CAS: CAS-INT-MIG-001, CAS-M-DA-001

---

#### FL-DA-002

**TITLE**
Migration Scripts Directory

**DESCRIPTION**
Directory containing Alembic migration scripts for database schema version control and evolution.

**RESPONSIBILITIES**
- Store migration scripts in version control
- Provide incremental schema changes
- Support migration rollback
- Track migration execution order
- Document schema changes

**FILE_LOCATION**
- src/backend/alembic/versions/*.py

**TRACE**
- CIS: IG-FND-001, IG-DEPLOY-001
- SDS: SDS-OPS-002
- CAS: CAS-INT-MIG-001, CAS-M-DA-001

---

## 5. Integration Structure

### 5.1 Integration Functions

#### FN-INT-001

**TITLE**
HTTP Client Communication Function

**DESCRIPTION**
Backend HTTP communication utility for external service calls (future extensibility) and internal service communication.

**RESPONSIBILITIES**
- Execute HTTP requests to external services
- Handle request/response transformation
- Handle connection errors and retries
- Provide timeout management
- Log HTTP communication for debugging

**PARAMETERS**
- method: str - HTTP method
- url: str - Target URL
- headers: dict - Request headers
- body: dict - Request body
- timeout: int - Request timeout

**RETURNS**
- dict - Parsed response data

**TRACE**
- CIS: IG-API-001
- SDS: SDS-INT-001, SDS-INT-003
- CAS: CAS-IC-FE-BE-001, CAS-INT-API-001

---

## 6. Testing Structure

### 6.1 Testing Package Structure

#### PK-TEST-001

**TITLE**
Frontend Test Package

**DESCRIPTION**
Package containing all frontend test files organized by component and feature testing.

**RESPONSIBILITIES**
- Provide test organization for frontend code
- Contain component unit tests
- Contain integration tests
- Contain E2E test configuration
- Provide test utilities and fixtures

**CONTAINS**
- Component tests (components/)
- Integration tests (integration/)
- E2E tests (e2e/)
- Test utilities (utils/)
- Test fixtures (fixtures/)
- Test configuration (vitest.config.ts)

**TRACE**
- CIS: IG-TEST-001
- SDS: SDS-OPS-003
- CAS: CAS-TC-FE-001

---

#### PK-TEST-002

**TITLE**
Backend Test Package

**DESCRIPTION**
Package containing all backend test files organized by service and repository testing.

**RESPONSIBILITIES**
- Provide test organization for backend code
- Contain service unit tests
- Contain repository tests
- Contain API integration tests
- Provide test utilities and fixtures

**CONTAINS**
- Service tests (services/)
- Repository tests (repositories/)
- API tests (api/)
- Test utilities (utils/)
- Test fixtures (fixtures/)
- Test configuration (conftest.py)

**TRACE**
- CIS: IG-TEST-001
- SDS: SDS-OPS-003
- CAS: CAS-TC-BE-001

---

### 6.2 Testing Files

#### FL-TEST-001

**TITLE**
Frontend Component Test Files

**DESCRIPTION**
Test files for React components using Vitest with jsdom environment for unit and integration testing.

**RESPONSIBILITIES**
- Test component rendering
- Test component behavior
- Test user interactions
- Test state management
- Mock API calls

**FILE_LOCATION**
- tests/frontend/components/*.test.tsx

**TRACE**
- CIS: IG-TEST-001
- SDS: SDS-OPS-003
- CAS: CAS-TC-FE-001

---

#### FL-TEST-002

**TITLE**
Backend Service Test Files

**DESCRIPTION**
Test files for backend service logic using pytest with test database for unit and integration testing.

**RESPONSIBILITIES**
- Test service business logic
- Test business rule validation
- Test authorization logic
- Mock repositories and dependencies
- Test error handling

**FILE_LOCATION**
- tests/backend/services/*_test.py

**TRACE**
- CIS: IG-TEST-001
- SDS: SDS-OPS-003
- CAS: CAS-TC-BE-001

---

#### FL-TEST-003

**TITLE**
API Integration Test Files

**DESCRIPTION**
Test files for API endpoints using pytest with test database for integration testing of HTTP layer.

**RESPONSIBILITIES**
- Test API endpoint behavior
- Test request/response formats
- Test authentication on protected endpoints
- Test error responses
- Test CORS and middleware

**FILE_LOCATION**
- tests/backend/api/*_test.py

**TRACE**
- CIS: IG-TEST-001
- SDS: SDS-OPS-003
- CAS: CAS-TC-BE-001

---

## 7. Configuration Structure

### 7.1 Configuration Files

#### FL-CONFIG-001

**TITLE**
Frontend Configuration File

**DESCRIPTION**
Vite configuration file for frontend build process, development server, and build optimization.

**RESPONSIBILITIES**
- Configure Vite build process
- Configure development server
- Configure TypeScript compilation
- Configure path aliases
- Configure build optimization

**FILE_LOCATION**
- src/frontend/vite.config.ts

**TRACE**
- CIS: IG-FND-001
- SDS: SDS-OPS-001
- CAS: CAS-TC-FE-001

---

#### FL-CONFIG-002

**TITLE**
Frontend TypeScript Configuration

**DESCRIPTION**
TypeScript configuration file for type checking, compilation options, and path resolution.

**RESPONSIBILITIES**
- Configure TypeScript compiler options
- Configure path aliases
- Configure type checking strictness
- Configure target ES version
- Configure module resolution

**FILE_LOCATION**
- src/frontend/tsconfig.json

**TRACE**
- CIS: IG-FND-001
- SDS: SDS-OPS-001
- CAS: CAS-TC-FE-002

---

#### FL-CONFIG-003

**TITLE**
Backend Environment Configuration

**DESCRIPTION**
Python environment configuration file for backend settings, database connection, and application parameters.

**RESPONSIBILITIES**
- Configure database connection
- Configure application settings
- Configure security settings
- Configure logging configuration
- Provide default values

**FILE_LOCATION**
- src/backend/.env.example (template)
- src/backend/config.py (configuration loader)

**TRACE**
- CIS: IG-FND-001, IG-DEPLOY-001
- SDS: SDS-OPS-001, SDS-MAINT-003
- CAS: CAS-TC-BE-001

---

#### FL-CONFIG-004

**TITLE**
Backend Requirements File

**DESCRIPTION**
Python requirements file specifying all package dependencies and versions for backend runtime.

**RESPONSIBILITIES**
- List all package dependencies
- Specify exact versions for reproducibility
- Include development dependencies
- Document package purposes
- Support dependency installation

**FILE_LOCATION**
- src/backend/requirements.txt

**TRACE**
- CIS: IG-FND-001
- SDS: SDS-OPS-001
- CAS: CAS-TC-BE-001

---

#### FL-CONFIG-005

**TITLE**
Frontend Package Configuration

**DESCRIPTION**
Node.js package.json file specifying frontend dependencies, scripts, and project metadata.

**RESPONSIBILITIES**
- List all package dependencies
- Specify build scripts
- Specify development scripts
- Provide project metadata
- Support dependency installation

**FILE_LOCATION**
- src/frontend/package.json

**TRACE**
- CIS: IG-FND-001
- SDS: SDS-OPS-001
- CAS: CAS-TC-FE-001

---

## Appendix A. Traceability Matrix

### A.1 Frontend Traceability

| Package/Class/Function | Traces To CIS              | Traces To SDS       | Traces To CAS                   |
| ---------------------- | -------------------------- | ------------------- | ------------------------------- |
| PK-FE-001              | IG-FND-001, IG-UI-001      | SDS-DES-UI-001      | CAS-M-FE-001, CAS-DC-ARCH-001   |
| PK-FE-002              | IG-AUTH-001                | SDS-DES-AUTH-001    | CAS-M-FE-001, CAS-INT-STATE-001 |
| PK-FE-003              | IG-ISSUE-001               | SDS-DES-ISSUE-001   | CAS-M-FE-001, CAS-INT-STATE-001 |
| PK-FE-004              | IG-COMMENT-001             | SDS-DES-COMMENT-001 | CAS-M-FE-001                    |
| CL-FE-001              | IG-AUTH-001, IG-STATE-001  | SDS-DES-AUTH-001    | CAS-INT-STATE-001               |
| CL-FE-002              | IG-ISSUE-001, IG-STATE-001 | SDS-DES-ISSUE-001   | CAS-INT-STATE-001               |
| FN-FE-001              | IG-API-001, IG-STATE-001   | SDS-INT-003         | CAS-IC-FE-BE-001                |
| FN-FE-002              | IG-AUTH-001, IG-API-001    | SDS-DES-AUTH-001    | CAS-IC-FE-BE-001                |

### A.2 Backend Traceability

| Package/Class/Function | Traces To CIS             | Traces To SDS     | Traces To CAS   |
| ---------------------- | ------------------------- | ----------------- | --------------- |
| PK-BE-001              | IG-FND-001                | SDS-OVW-001       | CAS-M-BE-001    |
| PK-BE-002              | IG-AUTH-001               | SDS-DES-AUTH-001  | CAS-M-BE-001    |
| PK-BE-003              | IG-ISSUE-001              | SDS-DES-ISSUE-001 | CAS-M-BE-001    |
| PK-BE-005              | IG-DATA-001               | SDS-DES-DB-001    | CAS-M-DA-001    |
| CL-BE-001              | IG-AUTH-001, IG-DATA-001  | SDS-INT-002       | CAS-M-DA-001    |
| CL-BE-002              | IG-ISSUE-001, IG-DATA-001 | SDS-INT-002       | CAS-M-DA-001    |
| CL-BE-005              | IG-AUTH-001, IG-SEC-001   | SDS-DES-AUTH-001  | CAS-M-BE-001    |
| FN-BE-001              | IG-FND-001, IG-DEPLOY-001 | SDS-DES-DB-001    | CAS-INT-MIG-001 |
| FN-BE-002              | IG-AUTH-001, IG-SEC-001   | SDS-DES-AUTH-001  | CAS-INT-API-001 |

### A.3 Structural Element Summary

**Frontend Structure**:
- 6 Packages (PK-FE-001 through PK-FE-006)
- 3 Classes/Contexts (CL-FE-001 through CL-FE-003)
- 4 Functions (FN-FE-001 through FN-FE-004)
- 4 Files (FL-FE-001 through FL-FE-004)

**Backend Structure**:
- 7 Packages (PK-BE-001 through PK-BE-007)
- 12 Classes (CL-BE-001 through CL-BE-012)
- 5 Functions (FN-BE-001 through FN-BE-005)
- 6 Files (FL-BE-001 through FL-BE-006)

**Data Access Structure**:
- 2 Packages (PK-DA-001, PK-DA-002)
- 2 Files (FL-DA-001, FL-DA-002)

**Testing Structure**:
- 2 Packages (PK-TEST-001, PK-TEST-002)
- 3 Files (FL-TEST-001 through FL-TEST-003)

**Configuration Structure**:
- 5 Files (FL-CONFIG-001 through FL-CONFIG-005)

**Total Structural Elements**: 71 total (17 PK, 15 CL, 9 FN, 20 FL)

---

## Appendix B. Authoring and Structural Constraints

- Section hierarchy and numbering are fixed
- All structural elements MUST declare an ID (PK-*, CL-*, FN-*, FL-*)
- Responsibilities define WHAT the element does, not HOW it works
- Behaviors, algorithms, and implementation details are explicitly excluded
- Structure aligns with CAS architectural constraints
- All elements trace to CIS, SDS, and CAS specifications
- Language follows TypeScript (frontend) and Python (backend) conventions
