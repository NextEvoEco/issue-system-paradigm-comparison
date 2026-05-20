---
id: s06-css
document: Coding Structure Specification (CSS)
version: 1.0
status: Draft
author: Spark Tsai
created: 2026-05-17
updated: 2026-05-17
srs_version: 1.0
srs_id: s01-srs
sds_version: 1.0
sds_id: s02-sds
cas_version: 1.0
cas_id: s04-cas
cis_version: 1.0
cis_id: s05-cis
sts_version: 1.0
sts_id: s03-sts
---

# Coding Structure Specification (CSS)

> This document defines **coding-level structural responsibilities**.
> It contains **no implied behavior, logic, algorithm, or implementation detail**.

---

## Change History

| Version | Date       | Author     | Description                  |
| ------- | ---------- | ---------- | ---------------------------- |
| 1.0     | 2026-05-17 | Spark Tsai | Initial CSS for Issue System |

---

## 1. Introduction

### 1.1 Purpose

This Coding Structure Specification (CSS) document defines the structural elements of the Issue Management System at the coding level. It specifies the packages, classes, functions, and files that compose the system, describing their responsibilities without prescribing implementation details.

### 1.2 Scope

The CSS covers:
- **Package Structure**: Module organization for both frontend and backend
- **Class Structure**: Class definitions with their responsibilities
- **Function Structure**: Key functions with their signatures
- **File Structure**: Important files and their purposes

### 1.3 Definitions

| Term | Description                             |
| ---- | --------------------------------------- |
| CSS  | Coding Structure Specification          |
| PK   | Package structural element ID           |
| CL   | Class structural element ID             |
| FN   | Function structural element ID          |
| FL   | File structural element ID              |
| SRS  | Software Requirements Specification     |
| SDS  | Software Design Specification           |
| CAS  | Coding Architecture Specification       |
| CIS  | Conceptual Implementation Specification |
| STS  | Software Test Specification             |

### 1.4 References

| Document      | Location                                   |
| ------------- | ------------------------------------------ |
| SRS v1.0      | specs/srs.md                               |
| SDS v1.0      | specs/sds.md                               |
| CAS v1.0      | specs/cas.md                               |
| CIS v1.0      | specs/cis.md                               |
| STS v1.0      | specs/sts.md                               |
| Configuration | .claude/skills/contract-coding/config.yaml |

### 1.5 Document Overview

This document is organized into six main sections:
1. Introduction - Purpose, scope, and terminology
2. Structure Overview - Structural context and hierarchy
3. Packages - Module organization and responsibilities
4. Classes - Class definitions and responsibilities
5. Functions - Key function signatures
6. Files - Important files and their purposes
7. Traceability Matrix - Mapping to SRS, SDS, CAS, CIS, and STS

---

## 2. Structure Overview

### 2.1 Structural Context

The Issue Management System implements a separated frontend/backend architecture:

```
issue-system/
├── src/
│   ├── frontend/          # TypeScript React application
│   │   ├── main.tsx       # Application entry point
│   │   ├── App.tsx        # Root component
│   │   ├── components/    # Reusable UI components
│   │   ├── views/         # Page-level components
│   │   ├── services/      # API service layer
│   │   ├── hooks/         # Custom React hooks
│   │   ├── store/         # State management
│   │   └── types/         # TypeScript type definitions
│   │
│   └── backend/           # Python FastAPI application
│       ├── main.py        # Application entry point
│       └── app/
│           ├── api/       # API route handlers
│           ├── core/      # Core functionality
│           ├── models/    # SQLAlchemy ORM models
│           ├── schemas/   # Pydantic validation schemas
│           ├── services/  # Business logic layer
│           └── db/        # Database session management
│
└── specs/                 # Specification documents
```

### 2.2 Structural Responsibilities

| Layer               | Responsibilities                                           |
| ------------------- | ---------------------------------------------------------- |
| Frontend Components | UI rendering, user interaction, event handling             |
| Frontend Services   | API communication, data transformation, error handling     |
| Frontend Hooks      | State access, state mutations, side effects                |
| Frontend Store      | Global state container, state updates, action dispatch     |
| Backend API         | Request handling, response formatting, authorization       |
| Backend Services    | Business logic, transaction management, data coordination  |
| Backend Models      | Data schema definition, relationships, ORM mapping         |
| Backend Schemas     | Input validation, serialization, type coercion             |
| Backend DB          | Session management, connection handling, transaction scope |

### 2.3 Structural Hierarchy

```
Frontend Module Hierarchy:
Package (PK-FE-*) → Component (CL-FE-*) → Function (FN-FE-*)

Backend Module Hierarchy:
Package (PK-BE-*) → Class (CL-BE-*) → Function (FN-BE-*)
```

---

## 3. Packages

> Each package defines a module boundary with related structural responsibilities.

### 3.1 Frontend Packages

#### PK-FE-001: Main Application Package

**DESCRIPTION**
The main application package contains the application entry point and root component.

**PATH**
`src/frontend/`

**RESPONSIBILITIES**
- Application initialization
- Root component rendering
- Global provider setup
- Application-wide configuration

**TRACE**
- SRS: All FRs requiring frontend
- SDS: SDS-DES-FE-001
- CAS: CAS-AC-001, CAS-AC-004

---

#### PK-FE-COMMON-001: Common Components Package

**DESCRIPTION**
Reusable UI components that are shared across multiple features.

**PATH**
`src/frontend/components/common/`

**RESPONSIBILITIES**
- Common UI element components
- Reusable form components
- Modal and overlay components
- Utility components

**TRACE**
- SRS: NFR-USB-001
- SDS: SDS-DES-FE-002
- CAS: CAS-AC-004

---

#### PK-FE-AUTH-001: Authentication Components Package

**DESCRIPTION**
Components related to user authentication UI.

**PATH**
`src/frontend/components/auth/`

**RESPONSIBILITIES**
- Login form component
- Registration form component
- Authentication state display
- Protected route wrapper

**TRACE**
- SRS: FR-AUTH-001, FR-AUTH-002, UI-AUTH-001, UI-AUTH-002
- SDS: SDS-DES-FE-002
- CAS: CAS-DC-001

---

#### PK-FE-ISSUE-001: Issue Components Package

**DESCRIPTION**
Components related to issue management UI.

**PATH**
`src/frontend/components/issues/`

**RESPONSIBILITIES**
- Issue list component
- Issue card component
- Issue detail component
- Issue form component
- Comment list component

**TRACE**
- SRS: FR-ISSUE-001 to FR-ISSUE-007, UI-ISSUE-001, UI-ISSUE-002
- SDS: SDS-DES-FE-002
- CAS: CAS-AC-004

---

#### PK-FE-VIEW-001: Views Package

**DESCRIPTION**
Page-level components that represent application routes.

**PATH**
`src/frontend/views/`

**RESPONSIBILITIES**
- Login page component
- Register page component
- Issue list page component
- Issue detail page component

**TRACE**
- SRS: All UI FRs
- SDS: SDS-DES-FE-002, SDS-DES-FE-004
- CAS: CAS-AC-004, CAS-AC-005

---

#### PK-FE-SERVICE-001: API Services Package

**DESCRIPTION**
Service layer for API communication.

**PATH**
`src/frontend/services/`

**RESPONSIBILITIES**
- API client configuration
- Authentication API calls
- Issue API calls
- Comment API calls
- Request/response transformation

**TRACE**
- SRS: All FRs requiring API communication
- SDS: SDS-INT-FE-001
- CAS: CAS-IC-003, CAS-IC-004

---

#### PK-FE-HOOK-001: Custom Hooks Package

**DESCRIPTION**
Custom React hooks for state access and mutations.

**PATH**
`src/frontend/hooks/`

**RESPONSIBILITIES**
- Authentication state hook
- Issue data hook
- Comment data hook
- Side effect encapsulation

**TRACE**
- SRS: FR-AUTH-003, FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-FE-003
- CAS: CAS-AC-005, CAS-DC-005

---

#### PK-FE-STATE-001: State Management Package

**DESCRIPTION**
Global state management using React Context API.

**PATH**
`src/frontend/store/`

**RESPONSIBILITIES**
- State container configuration
- Auth state slice
- Issue state slice
- Action definitions
- Reducer implementations

**TRACE**
- SRS: FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-FE-003
- CAS: CAS-AC-005, CAS-DC-005

---

#### PK-FE-TYPE-001: Type Definitions Package

**DESCRIPTION**
TypeScript type definitions for frontend types.

**PATH**
`src/frontend/types/`

**RESPONSIBILITIES**
- Authentication types
- Issue types
- Comment types
- API request/response types

**TRACE**
- SRS: All FRs with data interfaces
- SDS: SDS-INT-FE-001
- CAS: CAS-TC-001, CAS-INT-003

---

### 3.2 Backend Packages

#### PK-BE-001: Backend Application Package

**DESCRIPTION**
The main backend application package.

**PATH**
`src/backend/`

**RESPONSIBILITIES**
- Application entry point
- FastAPI application factory
- Application configuration
- Server lifecycle management

**TRACE**
- SRS: All backend FRs
- SDS: SDS-DES-BE-001
- CAS: CAS-AC-001, CAS-AC-003

---

#### PK-BE-API-001: API Routes Package

**DESCRIPTION**
API endpoint route handlers.

**PATH**
`src/backend/app/api/`

**RESPONSIBILITIES**
- Authentication endpoints
- Issue endpoints
- Comment endpoints
- Request validation
- Response formatting
- Dependency injection

**TRACE**
- SRS: API-AUTH-001, API-ISSUE-001, API-COMMENT-001
- SDS: SDS-DES-BE-002, SDS-INT-API-001
- CAS: CAS-AC-006, CAS-IC-001

---

#### PK-BE-CORE-001: Core Functionality Package

**DESCRIPTION**
Core application functionality shared across modules.

**PATH**
`src/backend/app/core/`

**RESPONSIBILITIES**
- Security functions (password hashing)
- Session management
- Custom exceptions
- Configuration management

**TRACE**
- SRS: FR-AUTH-001, NFR-SEC-001, NFR-SEC-002
- SDS: SDS-DES-BE-005, SDS-XCUT-SEC-001
- CAS: CAS-DC-001, CAS-DC-002, CAS-DC-003

---

#### PK-BE-MODEL-001: ORM Models Package

**DESCRIPTION**
SQLAlchemy ORM model definitions.

**PATH**
`src/backend/app/models/`

**RESPONSIBILITIES**
- User model definition
- Issue model definition
- Comment model definition
- Session model definition
- Relationship definitions
- Table schema definitions

**TRACE**
- SRS: DATA-ISSUE-001, DATA-USER-001, DATA-COMMENT-001
- SDS: SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005, CAS-TC-006

---

#### PK-BE-SCHEMA-001: Pydantic Schemas Package

**DESCRIPTION**
Pydantic schemas for request/response validation.

**PATH**
`src/backend/app/schemas/`

**RESPONSIBILITIES**
- User request/response schemas
- Issue request/response schemas
- Comment request/response schemas
- Authentication schemas
- Field validation rules

**TRACE**
- SRS: All BRs
- SDS: SDS-XCUT-VAL-001
- CAS: CAS-DC-004, CAS-INT-002

---

#### PK-BE-SERVICE-001: Service Layer Package

**DESCRIPTION**
Business logic service classes.

**PATH**
`src/backend/app/services/`

**RESPONSIBILITIES**
- Authentication service
- Issue service
- Comment service
- Transaction management
- Business rule enforcement

**TRACE**
- SRS: All FRs requiring business logic
- SDS: SDS-DES-BE-003
- CAS: CAS-AC-006, CAS-IC-005

---

#### PK-BE-DB-001: Database Session Package

**DESCRIPTION**
Database session management and connection handling.

**PATH**
`src/backend/app/db/`

**RESPONSIBILITIES**
- Database engine configuration
- Session factory
- Session dependency
- Base model definition
- Connection lifecycle

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-BE-004, SDS-INT-DB-001
- CAS: CAS-IC-005, CAS-INT-006

---

## 4. Classes

> Each class defines a cohesive unit of data and behavior with clear responsibilities.

### 4.1 Frontend Classes

#### CL-FE-COMMON-001: Button Component Class

**DESCRIPTION**
Reusable button component with variant styling.

**RESPONSIBILITIES**
- Render button with appropriate styles
- Handle click events
- Support different variants (primary, secondary, danger)
- Support disabled state

**TRACE**
- SRS: NFR-USB-001
- SDS: SDS-DES-FE-002
- CAS: CAS-AC-004

---

#### CL-FE-COMMON-002: Input Component Class

**DESCRIPTION**
Reusable input form component with validation.

**RESPONSIBILITIES**
- Render input field with label
- Display validation errors
- Support different input types
- Handle value changes

**TRACE**
- SRS: NFR-USB-001
- SDS: SDS-DES-FE-002
- CAS: CAS-AC-004

---

#### CL-FE-AUTH-001: LoginForm Component Class

**DESCRIPTION**
Login form component for user authentication.

**RESPONSIBILITIES**
- Render username and password fields
- Handle form submission
- Display validation errors
- Call authentication service

**TRACE**
- SRS: FR-AUTH-002, UI-AUTH-001
- SDS: SDS-DES-FE-002
- CAS: CAS-DC-001

---

#### CL-FE-AUTH-002: RegisterForm Component Class

**DESCRIPTION**
Registration form component for new user accounts.

**RESPONSIBILITIES**
- Render username, password, and confirm password fields
- Handle form submission
- Display validation errors
- Call registration service

**TRACE**
- SRS: FR-AUTH-001, UI-AUTH-002
- SDS: SDS-DES-FE-002
- CAS: CAS-DC-001, CAS-DC-004

---

#### CL-FE-ISSUE-001: IssueList Component Class

**DESCRIPTION**
Component for displaying a list of issues.

**RESPONSIBILITIES**
- Render list of issue cards
- Support filtering and search
- Handle issue selection
- Display loading and error states

**TRACE**
- SRS: FR-ISSUE-005, FR-ISSUE-006, FR-ISSUE-007, UI-ISSUE-001
- SDS: SDS-DES-FE-002
- CAS: CAS-AC-004

---

#### CL-FE-ISSUE-002: IssueCard Component Class

**DESCRIPTION**
Component for displaying a single issue in a list.

**RESPONSIBILITIES**
- Render issue summary information
- Handle card click for navigation
- Display status and priority indicators
- Show assignee and reporter

**TRACE**
- SRS: FR-ISSUE-005, UI-ISSUE-001
- SDS: SDS-DES-FE-002
- CAS: CAS-AC-004

---

#### CL-FE-ISSUE-003: IssueDetail Component Class

**DESCRIPTION**
Component for displaying complete issue information.

**RESPONSIBILITIES**
- Render all issue fields
- Display edit/delete buttons for authorized users
- Show associated comments
- Handle issue actions

**TRACE**
- SRS: FR-ISSUE-002, FR-ISSUE-003, FR-ISSUE-004, UI-ISSUE-002
- SDS: SDS-DES-FE-002
- CAS: CAS-AC-004

---

#### CL-FE-ISSUE-004: IssueForm Component Class

**DESCRIPTION**
Form component for creating and editing issues.

**RESPONSIBILITIES**
- Render issue input fields
- Handle form submission
- Display validation errors
- Support both create and edit modes

**TRACE**
- SRS: FR-ISSUE-001, FR-ISSUE-003
- SDS: SDS-DES-FE-002
- CAS: CAS-AC-004, CAS-DC-004

---

#### CL-FE-ISSUE-005: CommentList Component Class

**DESCRIPTION**
Component for displaying and adding comments.

**RESPONSIBILITIES**
- Render list of comments
- Display comment form
- Handle comment submission
- Show comments in chronological order

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002, UI-ISSUE-002
- SDS: SDS-DES-FE-002
- CAS: CAS-AC-004

---

### 4.2 Backend Classes

#### CL-BE-CORE-001: AppException Class

**DESCRIPTION**
Base exception class for application-specific errors.

**RESPONSIBILITIES**
- Store error message
- Store HTTP status code
- Provide consistent error interface

**TRACE**
- SRS: NFR-USB-001, NFR-REL-001
- SDS: SDS-ERR-BE-001
- CAS: CAS-DC-003

---

#### CL-BE-CORE-002: UnauthorizedException Class

**DESCRIPTION**
Exception raised for authentication failures.

**RESPONSIBILITIES**
- Indicate 401 status code
- Store authentication error message

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-003
- SDS: SDS-ERR-BE-001
- CAS: CAS-DC-003

---

#### CL-BE-CORE-003: ForbiddenException Class

**DESCRIPTION**
Exception raised for authorization failures.

**RESPONSIBILITIES**
- Indicate 403 status code
- Store authorization error message

**TRACE**
- SRS: FR-ISSUE-003, FR-ISSUE-004, NFR-SEC-003
- SDS: SDS-ERR-BE-001
- CAS: CAS-DC-003

---

#### CL-BE-CORE-004: NotFoundException Class

**DESCRIPTION**
Exception raised when a requested resource is not found.

**RESPONSIBILITIES**
- Indicate 404 status code
- Store resource type information

**TRACE**
- SRS: All FRs with resource retrieval
- SDS: SDS-ERR-BE-001
- CAS: CAS-DC-003

---

#### CL-BE-CORE-005: ValidationException Class

**DESCRIPTION**
Exception raised for input validation failures.

**RESPONSIBILITIES**
- Indicate 400 status code
- Store validation error details
- Support field-specific errors

**TRACE**
- SRS: All BRs
- SDS: SDS-ERR-BE-001, SDS-XCUT-VAL-001
- CAS: CAS-DC-003, CAS-DC-004

---

#### CL-BE-MODEL-001: User Model Class

**DESCRIPTION**
SQLAlchemy model for user accounts.

**RESPONSIBILITIES**
- Define users table schema
- Store username and password hash
- Provide relationship to issues
- Provide relationship to comments
- Provide relationship to sessions

**TRACE**
- SRS: FR-AUTH-001, DATA-USER-001
- SDS: SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005

---

#### CL-BE-MODEL-002: Issue Model Class

**DESCRIPTION**
SQLAlchemy model for issues.

**RESPONSIBILITIES**
- Define issues table schema
- Store issue fields (title, description, status, priority)
- Provide relationship to comments
- Provide relationship to reporter
- Provide relationship to assignee

**TRACE**
- SRS: FR-ISSUE-001, DATA-ISSUE-001
- SDS: SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005

---

#### CL-BE-MODEL-003: Comment Model Class

**DESCRIPTION**
SQLAlchemy model for comments.

**RESPONSIBILITIES**
- Define comments table schema
- Store comment content and metadata
- Provide relationship to issue
- Provide relationship to author
- Define cascade behavior on issue deletion

**TRACE**
- SRS: FR-COMMENT-001, DATA-COMMENT-001
- SDS: SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005

---

#### CL-BE-MODEL-004: Session Model Class

**DESCRIPTION**
SQLAlchemy model for user sessions.

**RESPONSIBILITIES**
- Define sessions table schema
- Store session token and expiration
- Provide relationship to user
- Define cascade behavior on user deletion

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, NFR-SEC-002
- SDS: SDS-DES-BE-005, SDS-DES-DB-001
- CAS: CAS-DC-001, CAS-AC-007

---

#### CL-BE-SERVICE-001: BaseService Class

**DESCRIPTION**
Generic base service class providing common CRUD operations.

**RESPONSIBILITIES**
- Provide generic get operation
- Provide generic list operation
- Provide generic create operation
- Provide generic update operation
- Provide generic delete operation

**TRACE**
- SRS: All CRUD FRs
- SDS: SDS-DES-BE-003
- CAS: CAS-AC-006

---

#### CL-BE-SERVICE-002: AuthService Class

**DESCRIPTION**
Service class for authentication operations.

**RESPONSIBILITIES**
- Validate user credentials
- Create new user accounts
- Create user sessions
- Validate active sessions
- Terminate user sessions

**TRACE**
- SRS: FR-AUTH-001, FR-AUTH-002, FR-AUTH-003, FR-AUTH-004
- SDS: SDS-DES-BE-003, SDS-DES-BE-005
- CAS: CAS-AC-006, CAS-DC-001, CAS-DC-002

---

#### CL-BE-SERVICE-003: IssueService Class

**DESCRIPTION**
Service class for issue operations.

**RESPONSIBILITIES**
- List issues with filtering
- Get single issue
- Create new issue
- Update existing issue
- Delete issue
- Enforce ownership permissions

**TRACE**
- SRS: FR-ISSUE-001 to FR-ISSUE-007, BR-ISSUE-002
- SDS: SDS-DES-BE-003
- CAS: CAS-AC-006

---

#### CL-BE-SERVICE-004: CommentService Class

**DESCRIPTION**
Service class for comment operations.

**RESPONSIBILITIES**
- List comments for issue
- Create new comment
- Link comment to issue
- Return comments in chronological order

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002
- SDS: SDS-DES-BE-003
- CAS: CAS-AC-006

---

## 5. Functions

> Each function defines a specific operation with its signature.

### 5.1 Frontend Functions

#### FN-FE-CORE-001: hash_password Function

**DESCRIPTION**
Hash a plain text password using bcrypt.

**SIGNATURE**
```python
def hash_password(password: str) -> str
```

**TRACE**
- SRS: FR-AUTH-001, NFR-SEC-001
- SDS: SDS-XCUT-SEC-001
- CAS: CAS-DC-002
- CIS: DC-AUTH-002

---

#### FN-FE-CORE-002: verify_password Function

**DESCRIPTION**
Verify a plain text password against a stored hash.

**SIGNATURE**
```python
def verify_password(password: str, hashed: str) -> bool
```

**TRACE**
- SRS: FR-AUTH-002, NFR-SEC-001
- SDS: SDS-XCUT-SEC-001
- CAS: CAS-DC-002
- CIS: DC-AUTH-002

---

#### FN-FE-CORE-003: generate_session_token Function

**DESCRIPTION**
Generate a cryptographically secure session token.

**SIGNATURE**
```python
def generate_session_token() -> str
```

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, NFR-SEC-002
- SDS: SDS-XCUT-SEC-001
- CAS: CAS-DC-001
- CIS: DC-AUTH-001

---

#### FN-FE-HOOK-001: useAuth Hook Function

**DESCRIPTION**
Custom hook for accessing authentication state and actions.

**SIGNATURE**
```typescript
function useAuth(): UseAuthReturn
```

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, FR-AUTH-004
- SDS: SDS-DES-FE-003
- CAS: CAS-AC-005
- CIS: DC-STATE-002

---

#### FN-FE-HOOK-002: useIssues Hook Function

**DESCRIPTION**
Custom hook for accessing issue state and actions.

**SIGNATURE**
```typescript
function useIssues(): UseIssuesReturn
```

**TRACE**
- SRS: FR-ISSUE-001 to FR-ISSUE-007
- SDS: SDS-DES-FE-003
- CAS: CAS-AC-005
- CIS: DC-STATE-001

---

#### FN-FE-HOOK-003: useComments Hook Function

**DESCRIPTION**
Custom hook for accessing comment state and actions.

**SIGNATURE**
```typescript
function useComments(issueId: number): UseCommentsReturn
```

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002
- SDS: SDS-DES-FE-003
- CAS: CAS-AC-005

---

#### FN-FE-STATE-001: authReducer Function

**DESCRIPTION**
Reducer function for authentication state updates.

**SIGNATURE**
```typescript
function authReducer(state: AuthState, action: AuthAction): AuthState
```

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, FR-AUTH-004
- SDS: SDS-DES-FE-003
- CAS: CAS-DC-005
- CIS: DC-STATE-002

---

#### FN-FE-STATE-002: issueReducer Function

**DESCRIPTION**
Reducer function for issue state updates.

**SIGNATURE**
```typescript
function issueReducer(state: IssueState, action: IssueAction): IssueState
```

**TRACE**
- SRS: FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-FE-003
- CAS: CAS-DC-005
- CIS: DC-STATE-001

---

### 5.2 Backend Functions

#### FN-BE-DB-001: get_db Function

**DESCRIPTION**
Dependency function that provides a database session.

**SIGNATURE**
```python
def get_db() -> Generator[Session, None, None]
```

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-BE-004, SDS-INT-DB-001
- CAS: CAS-TC-005, CAS-INT-006
- CIS: DC-DATA-001

---

#### FN-BE-CORE-001: get_current_user Function

**DESCRIPTION**
Dependency function that validates session and returns current user.

**SIGNATURE**
```python
def get_current_user(db: Session = Depends(get_db), session_cookie: str = Cookie(None)) -> User
```

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002, NFR-SEC-003
- SDS: SDS-DES-BE-005
- CAS: CAS-DC-001, CAS-TC-005
- CIS: DC-AUTH-001

---

#### FN-BE-API-001: register Function

**DESCRIPTION**
API endpoint for user registration.

**SIGNATURE**
```python
def register(user_data: UserCreate, db: Session = Depends(get_db)) -> User
```

**TRACE**
- SRS: FR-AUTH-001, BR-AUTH-001, BR-AUTH-002
- SDS: SDS-DES-BE-002, SDS-DES-BE-005
- CAS: CAS-IC-001, CAS-INT-002
- STS: STS-TC-INT-001

---

#### FN-BE-API-002: login Function

**DESCRIPTION**
API endpoint for user login.

**SIGNATURE**
```python
def login(credentials: LoginRequest, db: Session = Depends(get_db)) -> User
```

**TRACE**
- SRS: FR-AUTH-002, NFR-SEC-001
- SDS: SDS-DES-BE-002, SDS-DES-BE-005
- CAS: CAS-IC-001, CAS-INT-002
- STS: STS-TC-INT-002

---

#### FN-BE-API-003: logout Function

**DESCRIPTION**
API endpoint for user logout.

**SIGNATURE**
```python
def logout(db: Session = Depends(get_db), response: Response = None) -> dict
```

**TRACE**
- SRS: FR-AUTH-004
- SDS: SDS-DES-BE-002, SDS-DES-BE-005
- CAS: CAS-IC-001
- STS: STS-TC-INT-004

---

#### FN-BE-API-004: list_issues Function

**DESCRIPTION**
API endpoint for listing issues with optional filtering.

**SIGNATURE**
```python
def list_issues(status: Optional[str], search: Optional[str], skip: int, limit: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> List[Issue]
```

**TRACE**
- SRS: FR-ISSUE-005, FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-BE-002, SDS-DES-BE-003
- CAS: CAS-IC-001, CAS-INT-001
- STS: STS-TC-INT-006

---

#### FN-BE-API-005: create_issue Function

**DESCRIPTION**
API endpoint for creating a new issue.

**SIGNATURE**
```python
def create_issue(issue_data: IssueCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Issue
```

**TRACE**
- SRS: FR-ISSUE-001
- SDS: SDS-DES-BE-002, SDS-DES-BE-003
- CAS: CAS-IC-001, CAS-INT-002
- STS: STS-TC-INT-005

---

#### FN-BE-API-006: update_issue Function

**DESCRIPTION**
API endpoint for updating an existing issue.

**SIGNATURE**
```python
def update_issue(id: int, issue_data: IssueUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Issue
```

**TRACE**
- SRS: FR-ISSUE-003, BR-ISSUE-002
- SDS: SDS-DES-BE-002, SDS-DES-BE-003
- CAS: CAS-IC-001, CAS-INT-002
- STS: STS-TC-INT-008

---

#### FN-BE-API-007: delete_issue Function

**DESCRIPTION**
API endpoint for deleting an issue.

**SIGNATURE**
```python
def delete_issue(id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict
```

**TRACE**
- SRS: FR-ISSUE-004, BR-ISSUE-002
- SDS: SDS-DES-BE-002, SDS-DES-BE-003
- CAS: CAS-IC-001
- STS: STS-TC-INT-009

---

#### FN-BE-API-008: list_comments Function

**DESCRIPTION**
API endpoint for listing comments for an issue.

**SIGNATURE**
```python
def list_comments(id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> List[Comment]
```

**TRACE**
- SRS: FR-COMMENT-002
- SDS: SDS-DES-BE-002
- CAS: CAS-IC-001, CAS-INT-001
- STS: STS-TC-INT-011

---

#### FN-BE-API-009: create_comment Function

**DESCRIPTION**
API endpoint for creating a new comment.

**SIGNATURE**
```python
def create_comment(id: int, comment_data: CommentCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Comment
```

**TRACE**
- SRS: FR-COMMENT-001
- SDS: SDS-DES-BE-002, SDS-DES-BE-003
- CAS: CAS-IC-001, CAS-INT-002
- STS: STS-TC-INT-010

---

## 6. Files

> Each file defines a physical file location and its purpose.

### 6.1 Frontend Files

#### FL-FE-001: main.tsx File

**PATH**
`src/frontend/main.tsx`

**DESCRIPTION**
Application entry point that initializes React application and mounts to DOM.

**RESPONSIBILITIES**
- Import dependencies
- Create root element
- Render App component
- Enable strict mode

**TRACE**
- SRS: All frontend FRs
- SDS: SDS-DES-FE-001
- CAS: CAS-AC-004

---

#### FL-FE-002: App.tsx File

**PATH**
`src/frontend/App.tsx`

**DESCRIPTION**
Root component that sets up providers and routing.

**RESPONSIBILITIES**
- Set up routing configuration
- Provide authentication context
- Provide API context
- Define route guards

**TRACE**
- SRS: All frontend FRs
- SDS: SDS-DES-FE-002, SDS-DES-FE-004
- CAS: CAS-AC-004, CAS-AC-005

---

#### FL-FE-003: api.ts File

**PATH**
`src/frontend/services/api.ts`

**DESCRIPTION**
Axios client configuration for API communication.

**RESPONSIBILITIES**
- Create axios instance
- Configure base URL
- Enable credentials
- Set up request interceptors
- Set up response error interceptors

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002
- SDS: SDS-INT-FE-001, SDS-ERR-FE-001
- CAS: CAS-IC-003, CAS-IC-004

---

#### FL-FE-004: auth.service.ts File

**PATH**
`src/frontend/services/auth.service.ts`

**DESCRIPTION**
Service for authentication API calls.

**RESPONSIBILITIES**
- Register API call
- Login API call
- Logout API call
- Get current user API call

**TRACE**
- SRS: FR-AUTH-001, FR-AUTH-002, FR-AUTH-004
- SDS: SDS-INT-FE-001
- CAS: CAS-INT-004

---

#### FL-FE-005: issue.service.ts File

**PATH**
`src/frontend/services/issue.service.ts`

**DESCRIPTION**
Service for issue API calls.

**RESPONSIBILITIES**
- List issues API call
- Get issue API call
- Create issue API call
- Update issue API call
- Delete issue API call

**TRACE**
- SRS: FR-ISSUE-001 to FR-ISSUE-007
- SDS: SDS-INT-FE-001
- CAS: CAS-INT-004

---

#### FL-FE-006: comment.service.ts File

**PATH**
`src/frontend/services/comment.service.ts`

**DESCRIPTION**
Service for comment API calls.

**RESPONSIBILITIES**
- List comments API call
- Create comment API call

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002
- SDS: SDS-INT-FE-001
- CAS: CAS-INT-004

---

#### FL-FE-007: authSlice.ts File

**PATH**
`src/frontend/store/authSlice.ts`

**DESCRIPTION**
Authentication state slice with reducer and actions.

**RESPONSIBILITIES**
- Define auth state interface
- Define auth action types
- Implement auth reducer
- Export actions and hooks

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, FR-AUTH-004
- SDS: SDS-DES-FE-003
- CAS: CAS-AC-005, CAS-DC-005
- CIS: DC-STATE-002

---

#### FL-FE-008: issueSlice.ts File

**PATH**
`src/frontend/store/issueSlice.ts`

**DESCRIPTION**
Issue state slice with reducer and actions.

**RESPONSIBILITIES**
- Define issue state interface
- Define issue action types
- Implement issue reducer
- Export actions and hooks

**TRACE**
- SRS: FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-FE-003
- CAS: CAS-AC-005, CAS-DC-005
- CIS: DC-STATE-001

---

### 6.2 Backend Files

#### FL-BE-001: main.py File

**PATH**
`src/backend/main.py`

**DESCRIPTION**
Backend application entry point.

**RESPONSIBILITIES**
- Create FastAPI application
- Configure CORS middleware
- Include API routers
- Define startup and shutdown events
- Run development server

**TRACE**
- SRS: All backend FRs
- SDS: SDS-DES-BE-001, SDS-XCUT-CORS-001
- CAS: CAS-IC-002

---

#### FL-BE-002: main.py File (app module)

**PATH**
`src/backend/app/main.py`

**DESCRIPTION**
FastAPI application factory.

**RESPONSIBILITIES**
- Create FastAPI app instance
- Configure middleware
- Register route handlers
- Configure exception handlers

**TRACE**
- SRS: All backend FRs
- SDS: SDS-DES-BE-001
- CAS: CAS-IC-001

---

#### FL-BE-003: security.py File

**PATH**
`src/backend/app/core/security.py`

**DESCRIPTION**
Security functions for password hashing and session token generation.

**RESPONSIBILITIES**
- Password hashing function
- Password verification function
- Session token generation function
- Cryptographic utilities

**TRACE**
- SRS: FR-AUTH-001, NFR-SEC-001, NFR-SEC-002
- SDS: SDS-XCUT-SEC-001
- CAS: CAS-DC-001, CAS-DC-002
- CIS: DC-AUTH-001, DC-AUTH-002

---

#### FL-BE-004: session.py File

**PATH**
`src/backend/app/core/session.py`

**DESCRIPTION**
Session management utilities.

**RESPONSIBILITIES**
- Session creation
- Session validation
- Session termination
- Session expiration handling

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, FR-AUTH-004, NFR-SEC-002
- SDS: SDS-DES-BE-005
- CAS: CAS-DC-001
- CIS: DC-AUTH-001

---

#### FL-BE-005: exceptions.py File

**PATH**
`src/backend/app/core/exceptions.py`

**DESCRIPTION**
Custom exception definitions.

**RESPONSIBILITIES**
- AppException base class
- UnauthorizedException class
- ForbiddenException class
- NotFoundException class
- ValidationException class

**TRACE**
- SRS: NFR-USB-001, NFR-REL-001
- SDS: SDS-ERR-BE-001
- CAS: CAS-DC-003
- CIS: DC-ERROR-001

---

#### FL-BE-006: base.py File

**PATH**
`src/backend/app/db/base.py`

**DESCRIPTION**
Database base model and session configuration.

**RESPONSIBILITIES**
- Create SQLAlchemy engine
- Create SessionLocal factory
- Define Base class for models
- Provide database initialization functions

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-BE-004, SDS-INT-DB-001
- CAS: CAS-AC-007, CAS-INT-006
- CIS: DC-DATA-001

---

#### FL-BE-007: user.py File

**PATH**
`src/backend/app/models/user.py`

**DESCRIPTION**
User ORM model definition.

**RESPONSIBILITIES**
- Define User class
- Define users table schema
- Define relationships to issues, comments, sessions
- Define string representation

**TRACE**
- SRS: FR-AUTH-001, DATA-USER-001
- SDS: SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005

---

#### FL-BE-008: issue.py File

**PATH**
`src/backend/app/models/issue.py`

**DESCRIPTION**
Issue ORM model definition.

**RESPONSIBILITIES**
- Define Issue class
- Define issues table schema
- Define relationships to comments, reporter, assignee
- Define string representation

**TRACE**
- SRS: FR-ISSUE-001, DATA-ISSUE-001
- SDS: SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005

---

#### FL-BE-009: comment.py File

**PATH**
`src/backend/app/models/comment.py`

**DESCRIPTION**
Comment ORM model definition.

**RESPONSIBILITIES**
- Define Comment class
- Define comments table schema
- Define relationships to issue, author
- Define cascade behavior

**TRACE**
- SRS: FR-COMMENT-001, DATA-COMMENT-001
- SDS: SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005
- CIS: DC-COMMENT-001, DC-DATA-002

---

#### FL-BE-010: session.py File (models)

**PATH**
`src/backend/app/models/session.py`

**DESCRIPTION**
Session ORM model definition.

**RESPONSIBILITIES**
- Define Session class
- Define sessions table schema
- Define relationship to user
- Define cascade behavior

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, NFR-SEC-002
- SDS: SDS-DES-BE-005, SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005
- CIS: DC-AUTH-001

---

#### FL-BE-011: auth.py File (schemas)

**PATH**
`src/backend/app/schemas/user.py`

**DESCRIPTION**
User-related Pydantic schemas.

**RESPONSIBILITIES**
- UserCreate schema for registration
- UserResponse schema for API responses
- LoginRequest schema for login
- Define field validation rules

**TRACE**
- SRS: FR-AUTH-001, FR-AUTH-002, BR-AUTH-001, BR-AUTH-002
- SDS: SDS-XCUT-VAL-001
- CAS: CAS-DC-004, CAS-INT-002
- CIS: DC-ERROR-002

---

#### FL-BE-012: issue.py File (schemas)

**PATH**
`src/backend/app/schemas/issue.py`

**DESCRIPTION**
Issue-related Pydantic schemas.

**RESPONSIBILITIES**
- IssueCreate schema for creation
- IssueUpdate schema for updates
- IssueResponse schema for API responses
- Define field validation rules

**TRACE**
- SRS: FR-ISSUE-001, FR-ISSUE-003, BR-ISSUE-001 to BR-ISSUE-003
- SDS: SDS-XCUT-VAL-001
- CAS: CAS-DC-004, CAS-INT-002
- CIS: DC-ERROR-002

---

#### FL-BE-013: comment.py File (schemas)

**PATH**
`src/backend/app/schemas/comment.py`

**DESCRIPTION**
Comment-related Pydantic schemas.

**RESPONSIBILITIES**
- CommentCreate schema for creation
- CommentResponse schema for API responses
- Define field validation rules

**TRACE**
- SRS: FR-COMMENT-001
- SDS: SDS-XCUT-VAL-001
- CAS: CAS-DC-004, CAS-INT-002

---

#### FL-BE-014: auth_service.py File

**PATH**
`src/backend/app/services/auth_service.py`

**DESCRIPTION**
Authentication service implementation.

**RESPONSIBILITIES**
- AuthService class
- User credential verification
- User registration
- Session creation
- Session validation
- Session termination

**TRACE**
- SRS: FR-AUTH-001 to FR-AUTH-004
- SDS: SDS-DES-BE-003, SDS-DES-BE-005
- CAS: CAS-AC-006
- CIS: DC-AUTH-001, DC-AUTH-002

---

#### FL-BE-015: issue_service.py File

**PATH**
`src/backend/app/services/issue_service.py`

**DESCRIPTION**
Issue service implementation.

**RESPONSIBILITIES**
- IssueService class
- Issue listing with filters
- Issue retrieval
- Issue creation
- Issue update
- Issue deletion
- Ownership enforcement

**TRACE**
- SRS: FR-ISSUE-001 to FR-ISSUE-007, BR-ISSUE-002
- SDS: SDS-DES-BE-003
- CAS: CAS-AC-006
- CIS: DC-ISSUE-003

---

#### FL-BE-016: comment_service.py File

**PATH**
`src/backend/app/services/comment_service.py`

**DESCRIPTION**
Comment service implementation.

**RESPONSIBILITIES**
- CommentService class
- Comment listing
- Comment creation
- Association with issues

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002
- SDS: SDS-DES-BE-003
- CAS: CAS-AC-006
- CIS: DC-COMMENT-001

---

#### FL-BE-017: auth.py File (API routes)

**PATH**
`src/backend/app/api/auth.py`

**DESCRIPTION**
Authentication API route handlers.

**RESPONSIBILITIES**
- POST /register endpoint
- POST /login endpoint
- POST /logout endpoint
- GET /me endpoint
- Session cookie management

**TRACE**
- SRS: API-AUTH-001
- SDS: SDS-DES-BE-002, SDS-INT-API-001
- CAS: CAS-IC-001, CAS-INT-001, CAS-INT-002
- STS: STS-TC-INT-001 to STS-TC-INT-004

---

#### FL-BE-018: issues.py File (API routes)

**PATH**
`src/backend/app/api/issues.py`

**DESCRIPTION**
Issue API route handlers.

**RESPONSIBILITIES**
- GET /issues endpoint (list)
- GET /issues/{id} endpoint (detail)
- POST /issues endpoint (create)
- PUT /issues/{id} endpoint (update)
- DELETE /issues/{id} endpoint (delete)

**TRACE**
- SRS: API-ISSUE-001
- SDS: SDS-DES-BE-002, SDS-INT-API-001
- CAS: CAS-IC-001, CAS-INT-001, CAS-INT-002
- STS: STS-TC-INT-005 to STS-TC-INT-009

---

#### FL-BE-019: comments.py File (API routes)

**PATH**
`src/backend/app/api/comments.py`

**DESCRIPTION**
Comment API route handlers.

**RESPONSIBILITIES**
- GET /issues/{id}/comments endpoint (list)
- POST /issues/{id}/comments endpoint (create)
- Comment nesting under issues

**TRACE**
- SRS: API-COMMENT-001
- SDS: SDS-DES-BE-002, SDS-INT-API-001
- CAS: CAS-IC-001, CAS-INT-001, CAS-INT-002
- STS: STS-TC-INT-010, STS-TC-INT-011

---

#### FL-BE-020: dependencies.py File

**PATH**
`src/backend/app/api/dependencies.py`

**DESCRIPTION**
Common FastAPI dependencies.

**RESPONSIBILITIES**
- get_db dependency
- get_current_user dependency
- Reusable dependency functions

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-003
- SDS: SDS-DES-BE-002, SDS-DES-BE-004
- CAS: CAS-TC-005, CAS-INT-006
- STS: STS-TC-INT-003

---

## 7. Traceability Matrix

### 7.1 CSS to SRS Traceability

| CSS ID            | Description           | Satisfied SRS IDs                            |
| ----------------- | --------------------- | -------------------------------------------- |
| PK-FE-001         | Main Frontend Package | All frontend FRs                             |
| PK-FE-SERVICE-001 | API Services          | All FRs requiring API communication          |
| PK-FE-HOOK-001    | Custom Hooks          | FR-AUTH-003, FR-ISSUE-006, FR-ISSUE-007      |
| PK-FE-STATE-001   | State Management      | FR-ISSUE-006, FR-ISSUE-007                   |
| PK-BE-API-001     | API Routes Package    | API-AUTH-001, API-ISSUE-001, API-COMMENT-001 |
| PK-BE-SERVICE-001 | Service Layer         | All FRs requiring business logic             |
| CL-BE-SERVICE-002 | AuthService           | FR-AUTH-001~004                              |
| CL-BE-SERVICE-003 | IssueService          | FR-ISSUE-001~007, BR-ISSUE-002               |
| FN-BE-CORE-001    | get_current_user      | FR-AUTH-003, NFR-SEC-002, NFR-SEC-003        |
| FN-BE-API-004     | list_issues           | FR-ISSUE-005~007                             |
| FL-BE-003         | security.py           | FR-AUTH-001, NFR-SEC-001, NFR-SEC-002        |

### 7.2 CSS to SDS Traceability

| CSS ID                                 | Description           | Satisfied SDS IDs               |
| -------------------------------------- | --------------------- | ------------------------------- |
| PK-FE-001                              | Main Frontend Package | SDS-DES-FE-001                  |
| PK-FE-COMMON-001                       | Common Components     | SDS-DES-FE-002                  |
| PK-FE-SERVICE-001                      | API Services          | SDS-INT-FE-001                  |
| PK-BE-API-001                          | API Routes Package    | SDS-DES-BE-002, SDS-INT-API-001 |
| PK-BE-MODEL-001                        | ORM Models            | SDS-DES-DB-001                  |
| PK-BE-SCHEMA-001                       | Pydantic Schemas      | SDS-XCUT-VAL-001                |
| PK-BE-SERVICE-001                      | Service Layer         | SDS-DES-BE-003                  |
| PK-BE-DB-001                           | Database Package      | SDS-DES-BE-004, SDS-INT-DB-001  |
| CL-BE-MODEL-001 to CL-BE-MODEL-004     | ORM Models            | SDS-DES-DB-001                  |
| CL-BE-SERVICE-001 to CL-BE-SERVICE-004 | Services              | SDS-DES-BE-003                  |
| FL-BE-003                              | security.py           | SDS-XCUT-SEC-001                |
| FL-BE-006                              | base.py               | SDS-DES-BE-004, SDS-INT-DB-001  |

### 7.3 CSS to CAS Traceability

| CSS Category | Count | Traced CAS Sections                              |
| ------------ | ----- | ------------------------------------------------ |
| Frontend PK  | 9     | CAS-AC-004, CAS-AC-005, CAS-DC-005               |
| Backend PK   | 8     | CAS-AC-006, CAS-AC-007, CAS-DC-001, CAS-DC-004   |
| Frontend CL  | 9     | CAS-AC-004, CAS-INT-003                          |
| Backend CL   | 9     | CAS-AC-007, CAS-DC-003, CAS-INT-005              |
| Frontend FN  | 7     | CAS-AC-005, CAS-DC-005                           |
| Backend FN   | 9     | CAS-TC-005, CAS-IC-001, CAS-INT-001, CAS-INT-002 |
| Frontend FL  | 8     | CAS-AC-004, CAS-IC-003, CAS-IC-004               |
| Backend FL   | 20    | All CAS sections                                 |

### 7.4 CSS to CIS Traceability

| CSS ID                           | CIS Mapping                |
| -------------------------------- | -------------------------- |
| CL-BE-SERVICE-002                | DC-AUTH-001, DC-AUTH-002   |
| CL-BE-SERVICE-003                | DC-ISSUE-003, DC-ISSUE-004 |
| PK-BE-MODEL-001                  | DC-DATA-002                |
| FN-BE-CORE-001 to FN-BE-CORE-003 | DC-AUTH-001, DC-AUTH-002   |
| FN-FE-STATE-001                  | DC-STATE-002               |
| FN-FE-STATE-002                  | DC-STATE-001               |
| PK-BE-SERVICE-001                | DC-DATA-001                |
| PK-FE-STATE-001                  | DC-STATE-001, DC-STATE-002 |
| PK-FE-SERVICE-001                | DC-ERROR-001, DC-ERROR-003 |

### 7.5 CSS to STS Traceability

| CSS Category      | Count | Traced STS Sections                |
| ----------------- | ----- | ---------------------------------- |
| Backend Functions | 9     | STS-TC-INT-001 to STS-TC-INT-011   |
| Backend Services  | 4     | STS-TC-UNIT-017 to STS-TC-UNIT-021 |
| Frontend Hooks    | 3     | STS-TC-UNIT-012 to STS-TC-UNIT-014 |
| All FL IDs        | 20    | All integration and E2E tests      |

---

## 8. Summary

### 8.1 Structural Element Counts

| Category       | Frontend | Backend | Total  |
| -------------- | -------- | ------- | ------ |
| Packages (PK)  | 9        | 8       | 17     |
| Classes (CL)   | 9        | 9       | 18     |
| Functions (FN) | 7        | 9       | 16     |
| Files (FL)     | 8        | 20      | 28     |
| **TOTAL**      | **33**   | **46**  | **79** |

### 8.2 Module Distribution

**Frontend Modules** (33 elements):
- Main Application: 2 elements
- Common Components: 2 elements
- Authentication Components: 2 elements
- Issue Components: 5 elements
- Views: 0 elements (contained in packages)
- Services: 3 elements
- Hooks: 3 elements
- State: 2 elements
- Types: 1 package

**Backend Modules** (46 elements):
- Main Application: 2 elements
- API Routes: 9 elements
- Core: 8 elements
- Models: 9 elements
- Schemas: 3 elements
- Services: 8 elements
- Database: 7 elements

---

**END OF CSS DOCUMENT**

---
