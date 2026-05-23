---
id: r04-css
document: Coding Structure Specification (CSS)
version: 2.1
status: Draft
author: Spark Tsai
created: 2026-05-17
updated: 2026-05-23
srs_version: 1.1
srs_id: s01-srs
sds_version: 2.1
sds_id: r01-sds
cas_version: 2.1
cas_id: r02-cas
cis_version: 2.1
cis_id: r03-cis
sts_version: 1.0
sts_id: s03-sts
---

# Coding Structure Specification (CSS)

> This document defines **code structure definitions** that implement the
> **programming architecture (CAS)** based on **conceptual decisions (CIS)**
> derived from **abstract design (SDS)**.
>
> **CSS Primary Scope:**
> - **File Organization Structure** - Physical code organization and file hierarchies
> - **Package and Module Structure** - Language-specific package organization
> - **Class and Function Signatures** - Structural element definitions and interfaces
> - **Structural Responsibilities** - WHAT structural elements exist, not HOW they work
> - **Implementation Blueprint** - Concrete code structure implementing higher-level decisions
>
> **Relationship to Other Specifications:**
> - **SDS** provides abstract design → CSS provides the concrete structural implementation
> - **CAS** provides programming architecture → CSS defines the detailed structure
> - **CIS** provides conceptual decisions → CSS implements the decision outcomes
>
> This document defines **structural responsibilities (WHAT structures exist)** and contains
> **no implied behavior, logic, algorithm, or implementation detail (HOW they work)**.

---

## Change History

| Version | Date       | Author     | Description                                    |
| ------- | ---------- | ---------- | ---------------------------------------------- |
| 2.1     | 2026-05-23 | Spark Tsai | Added User Management structural elements      |
| 2.0     | 2026-05-22 | Spark Tsai | Restructured to CSS 2.1 template format        |
| 1.0     | 2026-05-17 | Spark Tsai | Initial CSS for Issue System                   |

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
| SRS v1.1      | specs/srs.md                               |
| SDS v2.1      | specs/sds.md                               |
| CAS v2.1      | specs/cas.md                               |
| CIS v2.1      | specs/cis.md                               |
| STS v1.0      | specs/sts.md                               |
| Configuration | .claude/skills/contract-coding/config.yaml |

### 1.5 Document Overview

This document is organized into three main sections:
1. Introduction - Purpose, scope, and terminology
2. Structure Overview - Structural context and hierarchy
3. Structural Elements - Packages, classes, functions, and files with detailed traceability

---

## 2. Structure Overview

> This section describes **structural context and hierarchy only**.
> It MUST NOT describe behavioral specifications or implementation details.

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

## 3. Structural Elements

> Each structural element defines **one and only one responsibility**.

### 3.1 Packages

#### PK-FE-001

**TITLE**
Main Application Package

**DESCRIPTION**
The main application package contains the application entry point and root component.

**TRACE**
- SRS: All FRs requiring frontend
- SDS: SDS-DES-FE-001
- CAS: CAS-AC-001, CAS-AC-004
- CIS: N/A

---

#### PK-FE-COMMON-001

**TITLE**
Common Components Package

**DESCRIPTION**
Reusable UI components that are shared across multiple features.

**TRACE**
- SRS: NFR-USB-001
- SDS: SDS-DES-FE-002
- CAS: CAS-AC-004
- CIS: N/A

---

#### PK-FE-AUTH-001

**TITLE**
Authentication Components Package

**DESCRIPTION**
Components related to user authentication UI.

**TRACE**
- SRS: FR-AUTH-001, FR-AUTH-002, UI-AUTH-001, UI-AUTH-002
- SDS: SDS-DES-FE-002
- CAS: CAS-DC-001
- CIS: DC-AUTH-001

---

#### PK-FE-USER-001

**TITLE**
User Management Components Package

**DESCRIPTION**
Components related to user profile management and user administration UI.

**TRACE**
- SRS: FR-USER-001 through FR-USER-007, UI-USER-001, UI-USER-002
- SDS: SDS-DES-PRES-004, SDS-DES-APP-005
- CAS: CAS-MOD-PRES-004, CAS-IC-005
- CIS: DC-USER-001, DC-USER-002, DC-USER-005

---

#### PK-FE-AUTHZ-001

**TITLE**
Authorization Components Package

**DESCRIPTION**
Components and utilities related to authorization and permission checks.

**TRACE**
- SRS: FR-AUTH-003, FR-USER-004, FR-USER-005, FR-USER-006, FR-USER-007
- SDS: SDS-DES-APP-006
- CAS: CAS-MOD-APP-006, CAS-DC-006, CAS-TC-007
- CIS: DC-AUTH-003, DC-USER-004

---

#### PK-FE-ISSUE-001

**TITLE**
Issue Components Package

**DESCRIPTION**
Components related to issue management UI.

**TRACE**
- SRS: FR-ISSUE-001 to FR-ISSUE-007, UI-ISSUE-001, UI-ISSUE-002
- SDS: SDS-DES-FE-002
- CAS: CAS-AC-004
- CIS: N/A

---

#### PK-FE-VIEW-001

**TITLE**
Views Package

**DESCRIPTION**
Page-level components that represent application routes.

**TRACE**
- SRS: All UI FRs
- SDS: SDS-DES-FE-002, SDS-DES-FE-004
- CAS: CAS-AC-004, CAS-AC-005
- CIS: N/A

---

#### PK-FE-SERVICE-001

**TITLE**
API Services Package

**DESCRIPTION**
Service layer for API communication.

**TRACE**
- SRS: All FRs requiring API communication
- SDS: SDS-INT-FE-001
- CAS: CAS-IC-003, CAS-IC-004
- CIS: N/A

---

#### PK-FE-HOOK-001

**TITLE**
Custom Hooks Package

**DESCRIPTION**
Custom React hooks for state access and mutations.

**TRACE**
- SRS: FR-AUTH-003, FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-FE-003
- CAS: CAS-AC-005, CAS-DC-005
- CIS: DC-STATE-001, DC-STATE-002

---

#### PK-FE-STATE-001

**TITLE**
State Management Package

**DESCRIPTION**
Global state management using React Context API.

**TRACE**
- SRS: FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-FE-003
- CAS: CAS-AC-005, CAS-DC-005
- CIS: DC-STATE-001, DC-STATE-002

---

#### PK-FE-TYPE-001

**TITLE**
Type Definitions Package

**DESCRIPTION**
TypeScript type definitions for frontend types.

**TRACE**
- SRS: All FRs with data interfaces
- SDS: SDS-INT-FE-001
- CAS: CAS-TC-001, CAS-INT-003
- CIS: N/A

---

#### PK-BE-001

**TITLE**
Backend Application Package

**DESCRIPTION**
The main backend application package.

**TRACE**
- SRS: All backend FRs
- SDS: SDS-DES-BE-001
- CAS: CAS-AC-001, CAS-AC-003
- CIS: N/A

---

#### PK-BE-API-001

**TITLE**
API Routes Package

**DESCRIPTION**
API endpoint route handlers.

**TRACE**
- SRS: API-AUTH-001, API-ISSUE-001, API-COMMENT-001
- SDS: SDS-DES-BE-002, SDS-INT-API-001
- CAS: CAS-AC-006, CAS-IC-001
- CIS: N/A

---

#### PK-BE-CORE-001

**TITLE**
Core Functionality Package

**DESCRIPTION**
Core application functionality shared across modules.

**TRACE**
- SRS: FR-AUTH-001, NFR-SEC-001, NFR-SEC-002
- SDS: SDS-DES-BE-005, SDS-XCUT-SEC-001
- CAS: CAS-DC-001, CAS-DC-002, CAS-DC-003
- CIS: DC-AUTH-001, DC-AUTH-002, DC-ERROR-001

---

#### PK-BE-MODEL-001

**TITLE**
ORM Models Package

**DESCRIPTION**
SQLAlchemy ORM model definitions.

**TRACE**
- SRS: DATA-ISSUE-001, DATA-USER-001, DATA-COMMENT-001
- SDS: SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005, CAS-TC-006
- CIS: DC-DATA-001, DC-DATA-002

---

#### PK-BE-SCHEMA-001

**TITLE**
Pydantic Schemas Package

**DESCRIPTION**
Pydantic schemas for request/response validation.

**TRACE**
- SRS: All BRs
- SDS: SDS-XCUT-VAL-001
- CAS: CAS-DC-004, CAS-INT-002
- CIS: DC-ERROR-002

---

#### PK-BE-SERVICE-001

**TITLE**
Service Layer Package

**DESCRIPTION**
Business logic service classes.

**TRACE**
- SRS: All FRs requiring business logic
- SDS: SDS-DES-BE-003
- CAS: CAS-AC-006, CAS-IC-005
- CIS: DC-DATA-001

---

#### PK-BE-USER-001

**TITLE**
User Management Service Package

**DESCRIPTION**
Service classes for user profile management and user administration operations.

**TRACE**
- SRS: FR-USER-001 through FR-USER-007, NFR-SEC-004
- SDS: SDS-DES-APP-005, SDS-FLW-003, SDS-FLW-004
- CAS: CAS-MOD-APP-005, CAS-IC-005, CAS-INT-API-003
- CIS: DC-USER-001, DC-USER-002, DC-USER-003, DC-USER-005

---

#### PK-BE-AUTHZ-001

**TITLE**
Authorization Service Package

**DESCRIPTION**
Service classes for authorization and permission checks.

**TRACE**
- SRS: FR-AUTH-003, FR-USER-004, FR-USER-005, FR-USER-006, FR-USER-007, NFR-SEC-003
- SDS: SDS-DES-APP-006, SDS-ERR-AUTH-001
- CAS: CAS-MOD-APP-006, CAS-DC-006, CAS-TC-007, CAS-INT-API-003
- CIS: DC-AUTH-003, DC-USER-004

---

#### PK-BE-DB-001

**TITLE**
Database Session Package

**DESCRIPTION**
Database session management and connection handling.

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-BE-004, SDS-INT-DB-001
- CAS: CAS-IC-005, CAS-INT-006
- CIS: DC-DATA-001

---

### 3.2 Classes

#### CL-FE-COMMON-001

**TITLE**
Button Component Class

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
- CIS: N/A

---

#### CL-FE-COMMON-002

**TITLE**
Input Component Class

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
- CIS: N/A

---

#### CL-FE-AUTH-001

**TITLE**
LoginForm Component Class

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
- CIS: N/A

---

#### CL-FE-AUTH-002

**TITLE**
RegisterForm Component Class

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
- CIS: N/A

---

#### CL-FE-ISSUE-001

**TITLE**
IssueList Component Class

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
- CIS: N/A

---

#### CL-FE-ISSUE-002

**TITLE**
IssueCard Component Class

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
- CIS: N/A

---

#### CL-FE-ISSUE-003

**TITLE**
IssueDetail Component Class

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
- CIS: N/A

---

#### CL-FE-ISSUE-004

**TITLE**
IssueForm Component Class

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
- CIS: N/A

---

#### CL-FE-ISSUE-005

**TITLE**
CommentList Component Class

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
- CIS: N/A

---

#### CL-FE-USER-001

**TITLE**
UserProfilePage Component Class

**DESCRIPTION**
Page component for viewing and editing user profile information.

**RESPONSIBILITIES**
- Display user profile information (username, email, account status, creation date)
- Render profile edit form for authorized users
- Handle profile update operations
- Display password change option
- Show account deletion option

**TRACE**
- SRS: FR-USER-001, FR-USER-004, FR-USER-005, UI-USER-001
- SDS: SDS-DES-PRES-004, SDS-FLW-003
- CAS: CAS-MOD-PRES-004, CAS-INT-API-003
- CIS: DC-USER-002

---

#### CL-FE-USER-002

**TITLE**
UserListPage Component Class

**DESCRIPTION**
Page component for displaying list of all users with search functionality.

**RESPONSIBILITIES**
- Render list of all registered users
- Display username, email, and account status for each user
- Support search by username or email
- Handle pagination for large user lists
- Support filtering by account status

**TRACE**
- SRS: FR-USER-002, FR-USER-003, UI-USER-002
- SDS: SDS-DES-PRES-004, SDS-DES-APP-005
- CAS: CAS-MOD-PRES-004, CAS-IC-005
- CIS: DC-USER-005

---

#### CL-FE-USER-003

**TITLE**
UserForm Component Class

**DESCRIPTION**
Form component for creating and editing user profile information.

**RESPONSIBILITIES**
- Render username and email input fields
- Handle form validation and submission
- Display validation errors
- Support both create and edit modes
- Enforce username and email uniqueness constraints

**TRACE**
- SRS: FR-USER-004, BR-USER-001, BR-USER-002
- SDS: SDS-DES-PRES-004, SDS-XCUT-VAL-001
- CAS: CAS-DC-004, CAS-IC-005
- CIS: DC-USER-002

---

#### CL-FE-USER-004

**TITLE**
ChangePasswordForm Component Class

**DESCRIPTION**
Form component for changing user password with current password verification.

**RESPONSIBILITIES**
- Render current password, new password, and confirm password fields
- Handle password change submission
- Display validation errors
- Enforce password strength requirements
- Show success confirmation after password change

**TRACE**
- SRS: FR-USER-005, BR-USER-003, NFR-SEC-001
- SDS: SDS-DES-PRES-004, SDS-FLW-003
- CAS: CAS-DC-002, CAS-IC-005
- CIS: DC-USER-003

---

#### CL-FE-USER-005

**TITLE**
UserAdminPanel Component Class

**DESCRIPTION**
Administrative panel component for user account management operations.

**RESPONSIBILITIES**
- Display user administration controls
- Handle account status activation/deactivation
- Support user deletion with confirmation
- Show administrative actions for authorized users
- Display user account management options

**TRACE**
- SRS: FR-USER-006, FR-USER-007, NFR-SEC-003
- SDS: SDS-DES-PRES-004, SDS-FLW-004, SDS-ERR-USER-001
- CAS: CAS-MOD-PRES-004, CAS-INT-API-003
- CIS: DC-USER-005

---

#### CL-FE-AUTHZ-001

**TITLE**
ProtectedRoute Component Class

**DESCRIPTION**
Route guard component that enforces authentication and authorization requirements.

**RESPONSIBILITIES**
- Check authentication status before rendering protected components
- Verify user permissions for protected resources
- Redirect unauthorized users to appropriate pages
- Handle account status validation
- Display authorization error messages

**TRACE**
- SRS: FR-AUTH-003, FR-USER-004, FR-USER-006, NFR-SEC-003
- SDS: SDS-DES-APP-006, SDS-ERR-AUTH-001
- CAS: CAS-DC-006, CAS-TC-007
- CIS: DC-AUTH-003, DC-USER-004

---

#### CL-BE-CORE-001

**TITLE**
AppException Class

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
- CIS: DC-ERROR-001

---

#### CL-BE-CORE-002

**TITLE**
UnauthorizedException Class

**DESCRIPTION**
Exception raised for authentication failures.

**RESPONSIBILITIES**
- Indicate 401 status code
- Store authentication error message

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-003
- SDS: SDS-ERR-BE-001
- CAS: CAS-DC-003
- CIS: DC-ERROR-003

---

#### CL-BE-CORE-003

**TITLE**
ForbiddenException Class

**DESCRIPTION**
Exception raised for authorization failures.

**RESPONSIBILITIES**
- Indicate 403 status code
- Store authorization error message

**TRACE**
- SRS: FR-ISSUE-003, FR-ISSUE-004, NFR-SEC-003
- SDS: SDS-ERR-BE-001
- CAS: CAS-DC-003
- CIS: N/A

---

#### CL-BE-CORE-004

**TITLE**
NotFoundException Class

**DESCRIPTION**
Exception raised when a requested resource is not found.

**RESPONSIBILITIES**
- Indicate 404 status code
- Store resource type information

**TRACE**
- SRS: All FRs with resource retrieval
- SDS: SDS-ERR-BE-001
- CAS: CAS-DC-003
- CIS: N/A

---

#### CL-BE-CORE-005

**TITLE**
ValidationException Class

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
- CIS: DC-ERROR-002

---

#### CL-BE-MODEL-001

**TITLE**
User Model Class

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
- CIS: N/A

---

#### CL-BE-MODEL-002

**TITLE**
Issue Model Class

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
- CIS: N/A

---

#### CL-BE-MODEL-003

**TITLE**
Comment Model Class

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
- CIS: DC-COMMENT-001, DC-DATA-002

---

#### CL-BE-MODEL-004

**TITLE**
Session Model Class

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
- CIS: DC-AUTH-001

---

#### CL-BE-SERVICE-001

**TITLE**
BaseService Class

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
- CIS: N/A

---

#### CL-BE-SERVICE-002

**TITLE**
AuthService Class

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
- CIS: DC-AUTH-001, DC-AUTH-002

---

#### CL-BE-SERVICE-003

**TITLE**
IssueService Class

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
- CIS: DC-ISSUE-003, DC-ISSUE-004

---

#### CL-BE-SERVICE-004

**TITLE**
CommentService Class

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
- CIS: DC-COMMENT-001, DC-COMMENT-002

---

#### CL-BE-USER-001

**TITLE**
UserService Class

**DESCRIPTION**
Service class for user profile management and user administration operations.

**RESPONSIBILITIES**
- Retrieve user profile information
- Update user profile with authorization checks
- Change user password with current password verification
- List all users with pagination and search
- Update user account status
- Handle user deletion (soft and hard delete)
- Enforce username and email uniqueness constraints
- Coordinate with authorization service for permission checks

**TRACE**
- SRS: FR-USER-001 through FR-USER-007, NFR-SEC-004
- SDS: SDS-DES-APP-005, SDS-FLW-003, SDS-FLW-004
- CAS: CAS-MOD-APP-005, CAS-IC-005, CAS-INT-API-003
- CIS: DC-USER-001, DC-USER-002, DC-USER-003, DC-USER-005

---

#### CL-BE-AUTHZ-001

**TITLE**
AuthorizationService Class

**DESCRIPTION**
Service class for authorization checks and permission validation.

**RESPONSIBILITIES**
- Validate user permissions for protected operations
- Check resource ownership (users can only edit their own profiles)
- Verify administrative privileges for admin-only operations
- Validate account status independently of session validity
- Coordinate with authentication service for session validation
- Return authorization decisions with specific denial reasons

**TRACE**
- SRS: FR-AUTH-003, FR-USER-004, FR-USER-005, FR-USER-006, FR-USER-007, NFR-SEC-003
- SDS: SDS-DES-APP-006, SDS-ERR-AUTH-001
- CAS: CAS-MOD-APP-006, CAS-DC-006, CAS-TC-007, CAS-INT-API-003
- CIS: DC-AUTH-003, DC-USER-004

---

### 3.3 Functions

#### FN-FE-HOOK-001

**TITLE**
useAuth Hook Function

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

#### FN-FE-HOOK-002

**TITLE**
useIssues Hook Function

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

#### FN-FE-HOOK-003

**TITLE**
useComments Hook Function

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
- CIS: N/A

---

#### FN-FE-HOOK-004

**TITLE**
useUsers Hook Function

**DESCRIPTION**
Custom hook for accessing user state and actions.

**SIGNATURE**
```typescript
function useUsers(): UseUsersReturn
```

**TRACE**
- SRS: FR-USER-001 through FR-USER-007
- SDS: SDS-DES-PRES-004
- CAS: CAS-AC-005
- CIS: DC-USER-001, DC-USER-002

---

#### FN-FE-SERVICE-001

**TITLE**
getUserProfile Function

**DESCRIPTION**
Service function to retrieve user profile information.

**SIGNATURE**
```typescript
function getUserProfile(userId: number): Promise<UserProfile>
```

**TRACE**
- SRS: FR-USER-001
- SDS: SDS-INT-PRES-001
- CAS: CAS-INT-PRES-002, CAS-INT-API-001
- CIS: DC-USER-002

---

#### FN-FE-SERVICE-002

**TITLE**
updateUserProfile Function

**DESCRIPTION**
Service function to update user profile information.

**SIGNATURE**
```typescript
function updateUserProfile(userId: number, profileData: UserProfileUpdate): Promise<UserProfile>
```

**TRACE**
- SRS: FR-USER-004
- SDS: SDS-INT-PRES-001, SDS-FLW-003
- CAS: CAS-INT-PRES-002, CAS-INT-API-001
- CIS: DC-USER-002

---

#### FN-FE-SERVICE-003

**TITLE**
changePassword Function

**DESCRIPTION**
Service function to change user password with current password verification.

**SIGNATURE**
```typescript
function changePassword(currentPassword: string, newPassword: string): Promise<void>
```

**TRACE**
- SRS: FR-USER-005
- SDS: SDS-INT-PRES-001, SDS-FLW-003
- CAS: CAS-INT-PRES-002, CAS-INT-API-001
- CIS: DC-USER-003

---

#### FN-FE-SERVICE-004

**TITLE**
listUsers Function

**DESCRIPTION**
Service function to retrieve list of all users with search capabilities.

**SIGNATURE**
```typescript
function listUsers(search?: string, skip?: number, limit?: number): Promise<UserList>
```

**TRACE**
- SRS: FR-USER-002, FR-USER-003
- SDS: SDS-INT-PRES-001, SDS-DES-APP-005
- CAS: CAS-INT-PRES-002, CAS-INT-API-001
- CIS: DC-USER-005

---

#### FN-FE-SERVICE-005

**TITLE**
deleteUserAccount Function

**DESCRIPTION**
Service function to delete user account with confirmation.

**SIGNATURE**
```typescript
function deleteUserAccount(userId: number, hardDelete?: boolean): Promise<void>
```

**TRACE**
- SRS: FR-USER-007
- SDS: SDS-INT-PRES-001, SDS-FLW-004
- CAS: CAS-INT-PRES-002, CAS-INT-API-001
- CIS: DC-USER-005

---

#### FN-FE-AUTHZ-001

**TITLE**
checkPermission Function

**DESCRIPTION**
Authorization utility function to check user permissions for operations.

**SIGNATURE**
```typescript
function checkPermission(user: User, resource: string, action: string): boolean
```

**TRACE**
- SRS: FR-AUTH-003, FR-USER-004, FR-USER-005, FR-USER-006, NFR-SEC-003
- SDS: SDS-DES-APP-006, SDS-ERR-AUTH-001
- CAS: CAS-DC-006, CAS-TC-007
- CIS: DC-AUTH-003, DC-USER-004

---

#### FN-FE-STATE-001

**TITLE**
authReducer Function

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

#### FN-FE-STATE-002

**TITLE**
issueReducer Function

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

#### FN-BE-DB-001

**TITLE**
get_db Function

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

#### FN-BE-CORE-001

**TITLE**
get_current_user Function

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

#### FN-BE-API-001

**TITLE**
register Function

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

#### FN-BE-API-002

**TITLE**
login Function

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

#### FN-BE-API-003

**TITLE**
logout Function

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

#### FN-BE-API-004

**TITLE**
list_issues Function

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

#### FN-BE-API-005

**TITLE**
create_issue Function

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

#### FN-BE-API-006

**TITLE**
update_issue Function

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

#### FN-BE-API-007

**TITLE**
delete_issue Function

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

#### FN-BE-API-008

**TITLE**
list_comments Function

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

#### FN-BE-API-009

**TITLE**
create_comment Function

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

#### FN-BE-API-010

**TITLE**
get_user_profile Function

**DESCRIPTION**
API endpoint for retrieving user profile information.

**SIGNATURE**
```python
def get_user_profile(id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> UserProfile
```

**TRACE**
- SRS: FR-USER-001, FR-USER-004, NFR-SEC-004
- SDS: SDS-DES-APP-005, SDS-ERR-AUTH-001
- CAS: CAS-IC-001, CAS-IC-005, CAS-INT-API-003
- STS: STS-TC-INT-012

---

#### FN-BE-API-011

**TITLE**
update_user_profile Function

**DESCRIPTION**
API endpoint for updating user profile information.

**SIGNATURE**
```python
def update_user_profile(id: int, profile_data: UserProfileUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> UserProfile
```

**TRACE**
- SRS: FR-USER-004, BR-USER-001, BR-USER-002
- SDS: SDS-DES-APP-005, SDS-FLW-003, SDS-ERR-USER-001
- CAS: CAS-IC-001, CAS-IC-005, CAS-INT-API-003
- STS: STS-TC-INT-013

---

#### FN-BE-API-012

**TITLE**
change_password Function

**DESCRIPTION**
API endpoint for changing user password with current password verification.

**SIGNATURE**
```python
def change_password(password_data: PasswordChange, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict
```

**TRACE**
- SRS: FR-USER-005, BR-USER-003, NFR-SEC-001
- SDS: SDS-DES-APP-005, SDS-FLW-003, SDS-ERR-USER-001
- CAS: CAS-IC-001, CAS-IC-005, CAS-INT-API-003
- STS: STS-TC-INT-014

---

#### FN-BE-API-013

**TITLE**
list_users Function

**DESCRIPTION**
API endpoint for listing all users with search and pagination.

**SIGNATURE**
```python
def list_users(search: Optional[str], skip: int, limit: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> List[User]
```

**TRACE**
- SRS: FR-USER-002, FR-USER-003
- SDS: SDS-DES-APP-005
- CAS: CAS-IC-001, CAS-IC-005
- STS: STS-TC-INT-015

---

#### FN-BE-API-014

**TITLE**
update_user_status Function

**DESCRIPTION**
API endpoint for updating user account status (admin only).

**SIGNATURE**
```python
def update_user_status(id: int, status_data: UserStatusUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> User
```

**TRACE**
- SRS: FR-USER-006, NFR-SEC-003
- SDS: SDS-DES-APP-005, SDS-ERR-AUTH-001, SDS-ERR-USER-001
- CAS: CAS-IC-001, CAS-IC-005, CAS-INT-API-003
- STS: STS-TC-INT-016

---

#### FN-BE-API-015

**TITLE**
delete_user Function

**DESCRIPTION**
API endpoint for deleting user account with soft/hard delete option.

**SIGNATURE**
```python
def delete_user(id: int, hard_delete: bool = False, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict
```

**TRACE**
- SRS: FR-USER-007, BR-USER-003, NFR-SEC-004
- SDS: SDS-DES-APP-005, SDS-FLW-004, SDS-ERR-USER-001
- CAS: CAS-IC-001, CAS-IC-005, CAS-INT-API-003
- STS: STS-TC-INT-017

---

#### FN-BE-AUTHZ-001

**TITLE**
check_user_permission Function

**DESCRIPTION**
Authorization function to check if user can perform operation on resource.

**SIGNATURE**
```python
def check_user_permission(user: User, resource: str, resource_id: int, action: str) -> bool
```

**TRACE**
- SRS: FR-AUTH-003, FR-USER-004, FR-USER-005, FR-USER-006, NFR-SEC-003
- SDS: SDS-DES-APP-006, SDS-ERR-AUTH-001
- CAS: CAS-DC-006, CAS-TC-007, CAS-INT-API-003
- CIS: DC-AUTH-003, DC-USER-004

---

#### FN-BE-AUTHZ-002

**TITLE**
verify_account_status Function

**DESCRIPTION**
Authorization function to verify account status independently of session validity.

**SIGNATURE**
```python
def verify_account_status(user: User) -> bool
```

**TRACE**
- SRS: FR-AUTH-003, FR-USER-006, BR-AUTH-003
- SDS: SDS-DES-APP-006, SDS-ERR-AUTH-001
- CAS: CAS-DC-006, CAS-TC-007
- CIS: DC-AUTH-003, DC-USER-004

---

### 3.4 Files

#### FL-FE-001

**PATH**
`src/frontend/main.tsx`

**DESCRIPTION**
Application entry point that initializes React application and mounts to DOM.

**TRACE**
- SRS: All frontend FRs
- SDS: SDS-DES-FE-001
- CAS: CAS-AC-004
- CIS: N/A

---

#### FL-FE-002

**PATH**
`src/frontend/App.tsx`

**DESCRIPTION**
Root component that sets up providers and routing.

**TRACE**
- SRS: All frontend FRs
- SDS: SDS-DES-FE-002, SDS-DES-FE-004
- CAS: CAS-AC-004, CAS-AC-005
- CIS: N/A

---

#### FL-FE-003

**PATH**
`src/frontend/services/api.ts`

**DESCRIPTION**
Axios client configuration for API communication.

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-002
- SDS: SDS-INT-FE-001, SDS-ERR-FE-001
- CAS: CAS-IC-003, CAS-IC-004
- CIS: N/A

---

#### FL-FE-004

**PATH**
`src/frontend/services/auth.service.ts`

**DESCRIPTION**
Service for authentication API calls.

**TRACE**
- SRS: FR-AUTH-001, FR-AUTH-002, FR-AUTH-004
- SDS: SDS-INT-FE-001
- CAS: CAS-INT-004
- CIS: N/A

---

#### FL-FE-005

**PATH**
`src/frontend/services/issue.service.ts`

**DESCRIPTION**
Service for issue API calls.

**TRACE**
- SRS: FR-ISSUE-001 to FR-ISSUE-007
- SDS: SDS-INT-FE-001
- CAS: CAS-INT-004
- CIS: N/A

---

#### FL-FE-006

**PATH**
`src/frontend/services/comment.service.ts`

**DESCRIPTION**
Service for comment API calls.

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002
- SDS: SDS-INT-FE-001
- CAS: CAS-INT-004
- CIS: N/A

---

#### FL-FE-007

**PATH**
`src/frontend/store/authSlice.ts`

**DESCRIPTION**
Authentication state slice with reducer and actions.

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, FR-AUTH-004
- SDS: SDS-DES-FE-003
- CAS: CAS-AC-005, CAS-DC-005
- CIS: DC-STATE-002

---

#### FL-FE-008

**PATH**
`src/frontend/store/issueSlice.ts`

**DESCRIPTION**
Issue state slice with reducer and actions.

**TRACE**
- SRS: FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-FE-003
- CAS: CAS-AC-005, CAS-DC-005
- CIS: DC-STATE-001

---

#### FL-FE-009

**PATH**
`src/frontend/services/user.service.ts`

**DESCRIPTION**
Service for user management API calls.

**TRACE**
- SRS: FR-USER-001 through FR-USER-007
- SDS: SDS-INT-PRES-001
- CAS: CAS-INT-PRES-002, CAS-INT-API-001
- CIS: DC-USER-001, DC-USER-002, DC-USER-005

---

#### FL-FE-010

**PATH**
`src/frontend/store/userSlice.ts`

**DESCRIPTION**
User state slice with reducer and actions for user management.

**TRACE**
- SRS: FR-USER-001 through FR-USER-007
- SDS: SDS-DES-PRES-004
- CAS: CAS-AC-005, CAS-DC-005
- CIS: DC-USER-001, DC-USER-002

---

#### FL-FE-011

**PATH**
`src/frontend/components/auth/ProtectedRoute.tsx`

**DESCRIPTION**
Route guard component for authentication and authorization.

**TRACE**
- SRS: FR-AUTH-003, FR-USER-004, NFR-SEC-003
- SDS: SDS-DES-APP-006, SDS-ERR-AUTH-001
- CAS: CAS-DC-006, CAS-TC-007
- CIS: DC-AUTH-003, DC-USER-004

---

#### FL-FE-012

**PATH**
`src/frontend/views/UserProfilePage.tsx`

**DESCRIPTION**
Page component for viewing and editing user profile.

**TRACE**
- SRS: FR-USER-001, FR-USER-004, UI-USER-001
- SDS: SDS-DES-PRES-004, SDS-FLW-003
- CAS: CAS-MOD-PRES-004, CAS-INT-API-003
- CIS: DC-USER-002

---

#### FL-FE-013

**PATH**
`src/frontend/views/UserListPage.tsx`

**DESCRIPTION**
Page component for displaying list of users with search.

**TRACE**
- SRS: FR-USER-002, FR-USER-003, UI-USER-002
- SDS: SDS-DES-PRES-004, SDS-DES-APP-005
- CAS: CAS-MOD-PRES-004, CAS-IC-005
- CIS: DC-USER-005

---

#### FL-FE-014

**PATH**
`src/frontend/components/user/UserForm.tsx`

**DESCRIPTION**
Form component for editing user profile information.

**TRACE**
- SRS: FR-USER-004, UI-USER-001
- SDS: SDS-DES-PRES-004, SDS-XCUT-VAL-001
- CAS: CAS-DC-004, CAS-IC-005
- CIS: DC-USER-002

---

#### FL-FE-015

**PATH**
`src/frontend/components/user/ChangePasswordForm.tsx`

**DESCRIPTION**
Form component for changing user password.

**TRACE**
- SRS: FR-USER-005, UI-USER-001
- SDS: SDS-DES-PRES-004, SDS-FLW-003
- CAS: CAS-DC-002, CAS-IC-005
- CIS: DC-USER-003

---

#### FL-FE-016

**PATH**
`src/frontend/components/user/UserAdminPanel.tsx`

**DESCRIPTION**
Administrative panel component for user account management.

**TRACE**
- SRS: FR-USER-006, FR-USER-007, UI-USER-002
- SDS: SDS-DES-PRES-004, SDS-FLW-004
- CAS: CAS-MOD-PRES-004, CAS-INT-API-003
- CIS: DC-USER-005

---

#### FL-BE-001

**PATH**
`src/backend/main.py`

**DESCRIPTION**
Backend application entry point.

**TRACE**
- SRS: All backend FRs
- SDS: SDS-DES-BE-001, SDS-XCUT-CORS-001
- CAS: CAS-IC-002
- CIS: N/A

---

#### FL-BE-002

**PATH**
`src/backend/app/main.py`

**DESCRIPTION**
FastAPI application factory.

**TRACE**
- SRS: All backend FRs
- SDS: SDS-DES-BE-001
- CAS: CAS-IC-001
- CIS: N/A

---

#### FL-BE-003

**PATH**
`src/backend/app/core/security.py`

**DESCRIPTION**
Security functions for password hashing and session token generation.

**TRACE**
- SRS: FR-AUTH-001, NFR-SEC-001, NFR-SEC-002
- SDS: SDS-XCUT-SEC-001
- CAS: CAS-DC-001, CAS-DC-002
- CIS: DC-AUTH-001, DC-AUTH-002

---

#### FL-BE-004

**PATH**
`src/backend/app/core/session.py`

**DESCRIPTION**
Session management utilities.

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, FR-AUTH-004, NFR-SEC-002
- SDS: SDS-DES-BE-005
- CAS: CAS-DC-001
- CIS: DC-AUTH-001

---

#### FL-BE-005

**PATH**
`src/backend/app/core/exceptions.py`

**DESCRIPTION**
Custom exception definitions.

**TRACE**
- SRS: NFR-USB-001, NFR-REL-001
- SDS: SDS-ERR-BE-001
- CAS: CAS-DC-003
- CIS: DC-ERROR-001

---

#### FL-BE-006

**PATH**
`src/backend/app/db/base.py`

**DESCRIPTION**
Database base model and session configuration.

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-BE-004, SDS-INT-DB-001
- CAS: CAS-AC-007, CAS-INT-006
- CIS: DC-DATA-001

---

#### FL-BE-007

**PATH**
`src/backend/app/models/user.py`

**DESCRIPTION**
User ORM model definition.

**TRACE**
- SRS: FR-AUTH-001, DATA-USER-001
- SDS: SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005
- CIS: N/A

---

#### FL-BE-008

**PATH**
`src/backend/app/models/issue.py`

**DESCRIPTION**
Issue ORM model definition.

**TRACE**
- SRS: FR-ISSUE-001, DATA-ISSUE-001
- SDS: SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005
- CIS: N/A

---

#### FL-BE-009

**PATH**
`src/backend/app/models/comment.py`

**DESCRIPTION**
Comment ORM model definition.

**TRACE**
- SRS: FR-COMMENT-001, DATA-COMMENT-001
- SDS: SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005
- CIS: DC-COMMENT-001, DC-DATA-002

---

#### FL-BE-010

**PATH**
`src/backend/app/models/session.py`

**DESCRIPTION**
Session ORM model definition.

**TRACE**
- SRS: FR-AUTH-002, FR-AUTH-003, NFR-SEC-002
- SDS: SDS-DES-BE-005, SDS-DES-DB-001
- CAS: CAS-AC-007, CAS-INT-005
- CIS: DC-AUTH-001

---

#### FL-BE-011

**PATH**
`src/backend/app/schemas/user.py`

**DESCRIPTION**
User-related Pydantic schemas.

**TRACE**
- SRS: FR-AUTH-001, FR-AUTH-002, BR-AUTH-001, BR-AUTH-002
- SDS: SDS-XCUT-VAL-001
- CAS: CAS-DC-004, CAS-INT-002
- CIS: DC-ERROR-002

---

#### FL-BE-012

**PATH**
`src/backend/app/schemas/issue.py`

**DESCRIPTION**
Issue-related Pydantic schemas.

**TRACE**
- SRS: FR-ISSUE-001, FR-ISSUE-003, BR-ISSUE-001 to BR-ISSUE-003
- SDS: SDS-XCUT-VAL-001
- CAS: CAS-DC-004, CAS-INT-002
- CIS: DC-ERROR-002

---

#### FL-BE-013

**PATH**
`src/backend/app/schemas/comment.py`

**DESCRIPTION**
Comment-related Pydantic schemas.

**TRACE**
- SRS: FR-COMMENT-001
- SDS: SDS-XCUT-VAL-001
- CAS: CAS-DC-004, CAS-INT-002
- CIS: N/A

---

#### FL-BE-014

**PATH**
`src/backend/app/services/auth_service.py`

**DESCRIPTION**
Authentication service implementation.

**TRACE**
- SRS: FR-AUTH-001 to FR-AUTH-004
- SDS: SDS-DES-BE-003, SDS-DES-BE-005
- CAS: CAS-AC-006
- CIS: DC-AUTH-001, DC-AUTH-002

---

#### FL-BE-015

**PATH**
`src/backend/app/services/issue_service.py`

**DESCRIPTION**
Issue service implementation.

**TRACE**
- SRS: FR-ISSUE-001 to FR-ISSUE-007, BR-ISSUE-002
- SDS: SDS-DES-BE-003
- CAS: CAS-AC-006
- CIS: DC-ISSUE-003, DC-ISSUE-004

---

#### FL-BE-016

**PATH**
`src/backend/app/services/comment_service.py`

**DESCRIPTION**
Comment service implementation.

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002
- SDS: SDS-DES-BE-003
- CAS: CAS-AC-006
- CIS: DC-COMMENT-001

---

#### FL-BE-017

**PATH**
`src/backend/app/api/auth.py`

**DESCRIPTION**
Authentication API route handlers.

**TRACE**
- SRS: API-AUTH-001
- SDS: SDS-DES-BE-002, SDS-INT-API-001
- CAS: CAS-IC-001, CAS-INT-001, CAS-INT-002
- STS: STS-TC-INT-001 to STS-TC-INT-004

---

#### FL-BE-018

**PATH**
`src/backend/app/api/issues.py`

**DESCRIPTION**
Issue API route handlers.

**TRACE**
- SRS: API-ISSUE-001
- SDS: SDS-DES-BE-002, SDS-INT-API-001
- CAS: CAS-IC-001, CAS-INT-001, CAS-INT-002
- STS: STS-TC-INT-005 to STS-TC-INT-009

---

#### FL-BE-019

**PATH**
`src/backend/app/api/comments.py`

**DESCRIPTION**
Comment API route handlers.

**TRACE**
- SRS: API-COMMENT-001
- SDS: SDS-DES-BE-002, SDS-INT-API-001
- CAS: CAS-IC-001, CAS-INT-001, CAS-INT-002
- STS: STS-TC-INT-010, STS-TC-INT-011

---

#### FL-BE-020

**PATH**
`src/backend/app/api/dependencies.py`

**DESCRIPTION**
Common FastAPI dependencies.

**TRACE**
- SRS: FR-AUTH-003, NFR-SEC-003
- SDS: SDS-DES-BE-002, SDS-DES-BE-004
- CAS: CAS-TC-005, CAS-INT-006
- STS: STS-TC-INT-003

---

#### FL-BE-021

**PATH**
`src/backend/app/services/user_service.py`

**DESCRIPTION**
User management service implementation.

**TRACE**
- SRS: FR-USER-001 through FR-USER-007, NFR-SEC-004
- SDS: SDS-DES-APP-005, SDS-FLW-003, SDS-FLW-004
- CAS: CAS-MOD-APP-005, CAS-IC-005, CAS-INT-API-003
- CIS: DC-USER-001, DC-USER-002, DC-USER-003, DC-USER-005

---

#### FL-BE-022

**PATH**
`src/backend/app/services/authz_service.py`

**DESCRIPTION**
Authorization service implementation.

**TRACE**
- SRS: FR-AUTH-003, FR-USER-004, FR-USER-005, FR-USER-006, FR-USER-007, NFR-SEC-003
- SDS: SDS-DES-APP-006, SDS-ERR-AUTH-001
- CAS: CAS-MOD-APP-006, CAS-DC-006, CAS-TC-007, CAS-INT-API-003
- CIS: DC-AUTH-003, DC-USER-004

---

#### FL-BE-023

**PATH**
`src/backend/app/api/users.py`

**DESCRIPTION**
User management API route handlers.

**TRACE**
- SRS: API-USER-001
- SDS: SDS-DES-APP-005, SDS-INT-API-001
- CAS: CAS-IC-001, CAS-IC-005, CAS-INT-API-003
- STS: STS-TC-INT-012 through STS-TC-INT-017

---

#### FL-BE-024

**PATH**
`src/backend/app/schemas/user.py`

**DESCRIPTION**
User-related Pydantic schemas with soft delete support.

**TRACE**
- SRS: FR-USER-001, FR-USER-004, FR-USER-005, BR-USER-001, BR-USER-002, BR-USER-003, DATA-USER-001
- SDS: SDS-XCUT-VAL-001, SDS-DES-DATA-001
- CAS: CAS-DC-004, CAS-INT-002, CAS-INT-DATA-001
- CIS: DC-ERROR-002

---

#### FL-BE-025

**PATH**
`src/backend/app/models/user.py`

**DESCRIPTION**
User ORM model with soft delete support.

**TRACE**
- SRS: FR-AUTH-001, FR-USER-007, DATA-USER-001
- SDS: SDS-DES-DATA-001, SDS-DES-APP-005
- CAS: CAS-AC-007, CAS-INT-DATA-001
- CIS: DC-DATA-001, DC-DATA-002, DC-USER-005

---

**END OF CSS DOCUMENT**


**END OF CSS DOCUMENT**
