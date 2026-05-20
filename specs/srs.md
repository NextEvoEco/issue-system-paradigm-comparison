---
id: s01-srs
document: Software Requirements Specification (SRS)
version: 1.0
status: Draft
author: Spark Tsai
created: 2026-05-17
updated: 2026-05-17
---

# Software Requirements Specification (SRS)

---

## Change History

| Version | Date       | Author     | Description                  |
| ------- | ---------- | ---------- | ---------------------------- |
| 1.0     | 2026-05-17 | Spark Tsai | Initial SRS for Issue System |

---

## 1. Introduction

### 1.1 Purpose

This Software Requirements Specification (SRS) document describes the requirements for the Issue Management System, a minimum viable product designed as a sample project for comparing different development paradigms. The system enables users to track, manage, and collaborate on issues through a web-based interface.

### 1.2 Scope

The Issue Management System includes:
- Issue management capabilities (Create, Read, Update, Delete)
- User authentication with session-based security
- Comment system for issue collaboration
- Issue listing with filtering and search functionality

The system follows a separated frontend/backend architecture with independent deployment capabilities.

### 1.3 Definitions, Acronyms, Abbreviations

| Term | Description                                      |
| ---- | ------------------------------------------------ |
| CRUD | Create, Read, Update, Delete operations          |
| SRS  | Software Requirements Specification              |
| FR   | Functional Requirement                           |
| NFR  | Non-Functional Requirement                       |
| API  | Application Programming Interface                |
| SPA  | Single Page Application                          |
| JWT  | JSON Web Token (not used; session-based instead) |

### 1.4 References

| Document               | Location                           |
| ---------------------- | ---------------------------------- |
| Project Initialization | docs/01-init.md                    |
| Configuration          | skills/contract-coding/config.yaml |

### 1.5 Document Overview

This document is organized into six main sections:
1. Introduction - Purpose, scope, and overview
2. Overall Description - Product perspective, functions, and user classes
3. Functional Requirements - Detailed functional requirements with Trace IDs
4. Non-Functional Requirements - Performance, security, reliability, etc.
5. Business Rules - System behavior constraints
6. Interface Requirements - UI, API, and data interface specifications

---

## 2. Overall Description

### 2.1 Product Perspective

The Issue Management System is a web-based application following a separated frontend/backend architecture:

- **Frontend**: React.js with TypeScript, providing a single-page application experience
- **Backend**: Python FastAPI, serving RESTful APIs
- **Database**: SQLite for development (configurable for production)

The frontend and backend are designed for independent deployment and scaling.

### 2.2 Product Functions

The system provides the following core functions:
1. **Issue Management**: Full CRUD operations for issues
2. **User Authentication**: Registration, login, session management, and logout
3. **Comment System**: Add and view comments on issues
4. **Issue Discovery**: List, filter, and search issues

### 2.3 User Classes and Characteristics

| User Class           | Description                    | Privileges                                       |
| -------------------- | ------------------------------ | ------------------------------------------------ |
| Unauthenticated User | Visitors without valid session | View login/register pages only                   |
| Authenticated User   | Users with valid session       | Create/view/edit/delete own issues, add comments |

### 2.4 Operating Environment

**Frontend**:
- Modern web browser (Chrome, Firefox, Safari, Edge)
- JavaScript enabled
- Internet connection

**Backend**:
- Python 3.8+ runtime
- SQLite database
- HTTP server

### 2.5 Design and Implementation Constraints

**Technology Constraints**:
- Frontend: React.js + TypeScript, Tailwind CSS, Vite
- Backend: Python FastAPI, SQLAlchemy
- Authentication: Session-based (no JWT)

**Architecture Constraints**:
- Frontend and backend must be independently deployable
- RESTful API design for backend services
- Stateless backend design (except session management)

### 2.6 Assumptions and Dependencies

**Assumptions**:
- Users have modern web browsers
- Network connectivity is stable
- Single-tenant deployment (no multi-tenancy required)

**Dependencies**:
- React.js ecosystem
- FastAPI framework
- SQLAlchemy ORM
- SQLite database library

---

## 3. Functional Requirements

> Each functional requirement MUST be uniquely identifiable, traceable, and testable.

### 3.1 Issue Management Module

#### FR-ISSUE-001

**TITLE**
Create Issue

**DESCRIPTION**
The system SHALL allow authenticated users to create new issues with the following fields:
- Title (required, max length 200)
- Description (optional, text)
- Status (default: Open)
- Priority (default: Medium)
- Assignee (optional, references existing users)
- Reporter (auto-set to current user)

**RATIONALE**
Users need the ability to report and track issues in the system.

**ACCEPTANCE_CRITERIA**
- Given an authenticated user
- When the user navigates to the issue creation page
- And fills in required fields
- Then a new issue is created
- And the user is redirected to the issue detail page
- And the issue appears in the issue list

---

#### FR-ISSUE-002

**TITLE**
View Issue Details

**DESCRIPTION**
The system SHALL allow authenticated users to view detailed information of a specific issue including all fields and associated comments.

**RATIONALE**
Users need to view complete issue information to understand and manage issues.

**ACCEPTANCE_CRITERIA**
- Given an authenticated user
- When the user navigates to an issue detail page
- Then all issue fields are displayed
- And all comments associated with the issue are displayed
- In chronological order

---

#### FR-ISSUE-003

**TITLE**
Edit Issue

**DESCRIPTION**
The system SHALL allow authenticated users to edit issues they created or are assigned to, with all fields modifiable except Reporter.

**RATIONALE**
Users need to update issue information as status and circumstances change.

**ACCEPTANCE_CRITERIA**
- Given an authenticated user who is the reporter or assignee
- When the user edits an issue
- And submits valid changes
- Then the issue is updated
- And the modification timestamp is recorded
- And changes are visible to all users

---

#### FR-ISSUE-004

**TITLE**
Delete Issue

**DESCRIPTION**
The system SHALL allow authenticated users to delete issues they created.

**RATIONALE**
Users need the ability to remove issues that were created in error or are no longer relevant.

**ACCEPTANCE_CRITERIA**
- Given an authenticated user who is the issue reporter
- When the user deletes an issue
- Then the issue is marked as deleted or removed from the database
- And the issue no longer appears in listings
- And associated comments are also deleted

---

#### FR-ISSUE-005

**TITLE**
List All Issues

**DESCRIPTION**
The system SHALL display a list of all issues in the system to authenticated users.

**RATIONALE**
Users need to see all issues to understand project status and workload.

**ACCEPTANCE_CRITERIA**
- Given an authenticated user
- When the user navigates to the issue list page
- Then all active issues are displayed
- With title, status, priority, assignee, and reporter visible
- Paginated if more than 20 issues

---

#### FR-ISSUE-006

**TITLE**
Filter Issues by Status

**DESCRIPTION**
The system SHALL allow users to filter the issue list by status (Open, In Progress, Done).

**RATIONALE**
Users need to focus on issues in specific states to manage workflow effectively.

**ACCEPTANCE_CRITERIA**
- Given an authenticated user viewing the issue list
- When the user selects a status filter
- Then only issues with the selected status are displayed
- And the filter indication is visible
- And the filter can be cleared

---

#### FR-ISSUE-007

**TITLE**
Search Issues by Title

**DESCRIPTION**
The system SHALL allow users to search for issues by title using partial string matching.

**RATIONALE**
Users need to quickly locate specific issues by title.

**ACCEPTANCE_CRITERIA**
- Given an authenticated user viewing the issue list
- When the user enters a search term
- Then issues with titles containing the search term are displayed
- And the search is case-insensitive
- And results update as the user types (debounced 300ms)

---

### 3.2 Authentication Module

#### FR-AUTH-001

**TITLE**
User Registration

**DESCRIPTION**
The system SHALL allow unauthenticated users to register a new account with a username and password.

**RATIONALE**
New users need to create accounts to access the system.

**ACCEPTANCE_CRITERIA**
- Given an unauthenticated user
- When the user navigates to the registration page
- And provides a unique username (3-50 characters)
- And provides a password (min 8 characters)
- Then a new user account is created
- And the user is automatically logged in
- And redirected to the issue list

---

#### FR-AUTH-002

**TITLE**
User Login

**DESCRIPTION**
The system SHALL allow unauthenticated users to log in with existing username and password credentials.

**RATIONALE**
Registered users need to authenticate to access the system.

**ACCEPTANCE_CRITERIA**
- Given an unauthenticated user
- When the user navigates to the login page
- And provides valid username and password
- Then a session is created
- And the user is authenticated
- And redirected to the issue list
- And session cookie is set

---

#### FR-AUTH-003

**TITLE**
Session Validation

**DESCRIPTION**
The system SHALL validate user sessions on each authenticated request and reject requests with invalid or expired sessions.

**RATIONALE**
Session validation ensures that only authenticated users can access protected resources.

**ACCEPTANCE_CRITERIA**
- Given a user with an active session
- When the user makes an authenticated request
- Then the session is validated
- And the request proceeds if valid
- Or returns 401 Unauthorized if invalid/expired

---

#### FR-AUTH-004

**TITLE**
User Logout

**DESCRIPTION**
The system SHALL allow authenticated users to log out, terminating their session.

**RATIONALE**
Users need the ability to securely end their session.

**ACCEPTANCE_CRITERIA**
- Given an authenticated user
- When the user clicks logout
- Then the session is terminated
- And the session cookie is cleared
- And the user is redirected to the login page

---

### 3.3 Comment Module

#### FR-COMMENT-001

**TITLE**
Add Comment to Issue

**DESCRIPTION**
The system SHALL allow authenticated users to add text comments to any issue.

**RATIONALE**
Comments enable collaboration and discussion around issues.

**ACCEPTANCE_CRITERIA**
- Given an authenticated user viewing an issue
- When the user enters comment text and submits
- Then a new comment is created
- Linked to the issue
- With author set to the current user
- And timestamp recorded
- And the comment appears in the issue's comment list

---

#### FR-COMMENT-002

**TITLE**
Display Comments

**DESCRIPTION**
The system SHALL display all comments for an issue showing author username and creation timestamp.

**RATIONALE**
Users need to see the conversation history related to an issue.

**ACCEPTANCE_CRITERIA**
- Given an authenticated user viewing an issue
- When the issue detail page loads
- Then all comments are displayed
- In chronological order (oldest first)
- Each showing author username and creation timestamp
- With comment body text

---

## 4. Non-Functional Requirements

### 4.1 Performance

#### NFR-PERF-001

**TITLE**
API Response Time

**DESCRIPTION**
The system SHALL respond to API requests within 500ms for 95% of requests under normal load.

**ACCEPTANCE_CRITERIA**
- API endpoint response time < 500ms for 95th percentile
- Measured under 100 concurrent users
- Excluding database migrations and bulk operations

---

#### NFR-PERF-002

**TITLE**
Page Load Time

**DESCRIPTION**
The frontend application SHALL load the initial page within 2 seconds on standard broadband connection.

**ACCEPTANCE_CRITERIA**
- First Contentful Paint < 1 second
- Time to Interactive < 2 seconds
- Measured on 3G connection simulation

---

### 4.2 Security

#### NFR-SEC-001

**TITLE**
Password Storage

**DESCRIPTION**
The system SHALL store user passwords using a secure hashing algorithm (bcrypt, Argon2, or similar) with appropriate salt.

**ACCEPTANCE_CRITERIA**
- Passwords are hashed before storage
- Hashing algorithm uses salt
- Plaintext passwords are never stored
- Hashing algorithm is industry-standard

---

#### NFR-SEC-002

**TITLE**
Session Management

**DESCRIPTION**
The system SHALL implement secure session management with HttpOnly cookies and CSRF protection.

**ACCEPTANCE_CRITERIA**
- Session cookies are HttpOnly
- Session cookies have Secure flag in production
- CSRF tokens are validated for state-changing operations
- Sessions expire after reasonable inactivity period

---

#### NFR-SEC-003

**TITLE**
Authorization Enforcement

**DESCRIPTION**
The system SHALL enforce authorization rules on all API endpoints, preventing unauthorized access.

**ACCEPTANCE_CRITERIA**
- Unauthenticated requests to protected endpoints return 401
- Unauthorized actions return 403
- Users can only edit/delete their own issues
- Session validation occurs on every protected request

---

### 4.3 Reliability

#### NFR-REL-001

**TITLE**
System Availability

**DESCRIPTION**
The system SHALL maintain 99% uptime during business hours for the development environment.

**ACCEPTANCE_CRITERIA**
- System is accessible 99% of monitored time
- Graceful handling of database connection failures
- Automatic recovery from transient failures

---

#### NFR-REL-002

**TITLE**
Data Integrity

**DESCRIPTION**
The system SHALL maintain data integrity through database transactions and validation.

**ACCEPTANCE_CRITERIA**
- Related operations are wrapped in transactions
- Failed operations roll back completely
- No orphaned records (e.g., comments without valid issue)
- Referential integrity enforced

---

### 4.4 Usability

#### NFR-USB-001

**TITLE**
User Interface Clarity

**DESCRIPTION**
The system SHALL provide a clear and intuitive interface with visible action buttons and form fields.

**ACCEPTANCE_CRITERIA**
- All actions have clearly labeled buttons
- Required fields are marked
- Error messages are descriptive
- Success actions provide feedback

---

#### NFR-USB-002

**TITLE**
Responsive Design

**DESCRIPTION**
The system SHALL be usable on desktop and tablet screen sizes (1024px and above).

**ACCEPTANCE_CRITERIA**
- Layout is functional at 1024px width
- No horizontal scrolling at minimum width
- Touch targets are at least 44x44 pixels

---

### 4.5 Maintainability

#### NFR-MAINT-001

**TITLE**
Code Organization

**DESCRIPTION**
The codebase SHALL follow modular architecture with clear separation of concerns.

**ACCEPTANCE_CRITERIA**
- Frontend components are modular and reusable
- Backend follows MVC or similar pattern
- Business logic is separated from presentation
- Clear naming conventions throughout

---

### 4.6 Portability

#### NFR-PORT-001

**TITLE**
Independent Deployment

**DESCRIPTION**
The frontend and backend SHALL be deployable independently on different hosts/ports.

**ACCEPTANCE_CRITERIA**
- Frontend can be served from static file server
- Backend API is accessible via CORS configuration
- API base URL is configurable
- No hardcoded localhost dependencies

---

## 5. Business Rules

#### BR-ISSUE-001

**DESCRIPTION**
Issue status transitions follow this pattern: Open → In Progress → Done. Reverse transitions are also allowed.

**ACCEPTANCE_CRITERIA**
- Status can be changed to any valid value
- Status transitions are not restricted by workflow
- All status values are always available

---

#### BR-ISSUE-002

**DESCRIPTION**
Only the issue reporter can delete an issue.

**ACCEPTANCE_CRITERIA**
- Delete action is only available to the reporter
- Assignees cannot delete issues
- Unauthenticated users cannot delete

---

#### BR-ISSUE-003

**DESCRIPTION**
Issue priority levels are: Low, Medium, High. Medium is the default.

**ACCEPTANCE_CRITERIA**
- Priority field accepts only these three values
- Default value is Medium when not specified
- Priority is displayed with appropriate visual indicators

---

#### BR-AUTH-001

**DESCRIPTION**
Usernames must be unique and between 3-50 characters.

**ACCEPTANCE_CRITERIA**
- Registration with duplicate username fails with error
- Username length is validated
- Alphanumeric characters allowed

---

#### BR-AUTH-002

**DESCRIPTION**
Passwords must be at least 8 characters long.

**ACCEPTANCE_CRITERIA**
- Registration fails if password < 8 characters
- Error message indicates minimum length requirement

---

## 6. Interface Requirements

### 6.1. User Interface

#### UI-ISSUE-001

**DESCRIPTION**
The issue list page displays issues in a table or card format with title, status, priority, assignee, and reporter columns.

**ACCEPTANCE_CRITERIA**
- All specified fields are visible
- Status is color-coded
- Rows are clickable to view details
- Filter and search controls are prominent

---

#### UI-ISSUE-002

**DESCRIPTION**
The issue detail page displays all issue fields and an associated comments section.

**ACCEPTANCE_CRITERIA**
- All issue fields are displayed
- Edit and Delete buttons are visible for authorized users
- Comments section is below issue details
- Add comment form is at bottom of comments section

---

#### UI-AUTH-001

**DESCRIPTION**
The login page provides username and password fields with a link to registration.

**ACCEPTANCE_CRITERIA**
- Username and password fields are present
- Login button submits the form
- Link to registration page is visible
- Validation errors are displayed inline

---

#### UI-AUTH-002

**DESCRIPTION**
The registration page provides username, password, and confirm password fields.

**ACCEPTANCE_CRITERIA**
- All required fields are present
- Password confirmation matching is validated
- Submit button creates the account
- Link to login page is visible

---

### 6.2 API Interfaces

#### API-AUTH-001

**DESCRIPTION**
Authentication endpoints for user registration, login, and logout.

**ENDPOINTS**
- POST /api/auth/register - Create new user account
- POST /api/auth/login - Authenticate and create session
- POST /api/auth/logout - Terminate session
- GET /api/auth/me - Get current user info

**DATA_FORMAT**
JSON request/response bodies

**ERROR_HANDLING**
- 400 Bad Request for validation errors
- 401 Unauthorized for invalid credentials
- 409 Conflict for duplicate username

---

#### API-ISSUE-001

**DESCRIPTION**
Issue CRUD endpoints for managing issues.

**ENDPOINTS**
- GET /api/issues - List all issues with optional filtering
- GET /api/issues/{id} - Get issue details
- POST /api/issues - Create new issue
- PUT /api/issues/{id} - Update issue
- DELETE /api/issues/{id} - Delete issue

**DATA_FORMAT**
JSON request/response bodies

**ERROR_HANDLING**
- 400 Bad Request for validation errors
- 401 Unauthorized for missing/invalid session
- 403 Forbidden for unauthorized operations
- 404 Not Found for non-existent issue

---

#### API-COMMENT-001

**DESCRIPTION**
Comment endpoints for adding and retrieving comments.

**ENDPOINTS**
- GET /api/issues/{id}/comments - Get comments for an issue
- POST /api/issues/{id}/comments - Add comment to issue

**DATA_FORMAT**
JSON request/response bodies

**ERROR_HANDLING**
- 400 Bad Request for validation errors
- 401 Unauthorized for missing/invalid session
- 404 Not Found for non-existent issue

---

### 6.3 Data Interfaces

#### DATA-ISSUE-001

**DESCRIPTION**
Issue data schema for storage and API transfer.

**DATA_SCHEMA**
```json
{
  "id": "integer (auto-generated)",
  "title": "string (required, max 200)",
  "description": "string (optional, text)",
  "status": "enum (Open, In Progress, Done)",
  "priority": "enum (Low, Medium, High)",
  "assignee_id": "integer (optional, foreign key)",
  "reporter_id": "integer (required, foreign key)",
  "created_at": "datetime (auto-generated)",
  "updated_at": "datetime (auto-updated)"
}
```

**DIRECTION**
Bidirectional (API ↔ Database)

---

#### DATA-USER-001

**DESCRIPTION**
User data schema for authentication and ownership.

**DATA_SCHEMA**
```json
{
  "id": "integer (auto-generated)",
  "username": "string (unique, 3-50 chars)",
  "password_hash": "string (bcrypt hash)",
  "created_at": "datetime (auto-generated)"
}
```

**DIRECTION**
Write-only for password (API → Database only), read for other fields

---

#### DATA-COMMENT-001

**DESCRIPTION**
Comment data schema for issue comments.

**DATA_SCHEMA**
```json
{
  "id": "integer (auto-generated)",
  "issue_id": "integer (required, foreign key)",
  "author_id": "integer (required, foreign key)",
  "content": "string (required, text)",
  "created_at": "datetime (auto-generated)"
}
```

**DIRECTION**
Bidirectional (API ↔ Database)

---
