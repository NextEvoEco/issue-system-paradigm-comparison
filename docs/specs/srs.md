---
id: srs
document: Software Requirements Specification
version: 1.0.0
status: Draft
author: Spark Tsai
created: 2026-05-28
updated: 2026-05-28
---

# Software Requirements Specification (SRS)

---

## Change History

| Version | Date       | Author     | Description                             |
| ------- | ---------- | ---------- | --------------------------------------- |
| 1.0.0   | 2026-05-28 | Spark Tsai | Initial SRS for Issue Management System |

---

## 1. Introduction

### 1.1 Purpose

This Software Requirements Specification (SRS) document describes the requirements for a minimum viable Issue Management System designed as a sample project for Contract Coding Skill. The system provides core issue tracking capabilities with a modern, minimalist developer-tool user interface.

The purpose of this system is to demonstrate contract-driven development practices while delivering a functional issue management platform suitable for small to medium software development teams.

### 1.2 Scope

The Issue Management System includes:

- User authentication and session management
- Issue creation, editing, deletion, and viewing
- Comment system for issue discussions
- Issue filtering and search capabilities
- Automatic database initialization with default administrator account
- Database migration support for schema evolution
- Modern responsive web UI with developer-tool aesthetic
- Separated frontend and backend architecture

The system is designed for development environments with SQLite database support, using React + TypeScript for frontend and Python FastAPI for backend.

### 1.3 Definitions, Acronyms, Abbreviations

| Term | Description                             |
| ---- | --------------------------------------- |
| CRUD | Create, Read, Update, Delete operations |
| SRS  | Software Requirements Specification     |
| UI   | User Interface                          |
| API  | Application Programming Interface       |
| TDD  | Test-Driven Development                 |
| SDS  | Software Design Specification           |
| STS  | Software Test Specification             |
| FR   | Functional Requirement                  |
| NFR  | Non-Functional Requirement              |
| CON  | Constraint                              |

### 1.4 References

- Contract Coding Skill Documentation (`.claude/skills/contract-coding/`)
- Project Objective Document (`docs/objective/t001-init.md`)
- FastAPI Documentation: https://fastapi.tiangolo.com/
- React Documentation: https://react.dev/
- Tailwind CSS Documentation: https://tailwindcss.com/

### 1.5 Document Overview

This SRS document is organized into six main sections:

1. **Introduction**: Purpose, scope, and overview of the system
2. **Overall Description**: Product perspective, functions, and user characteristics
3. **Functional Requirements**: Detailed functional requirements with Trace IDs
4. **Non-Functional Requirements**: Performance, security, reliability, and other quality attributes
5. **Business Rules**: System-specific business logic and constraints
6. **Interface Requirements**: User interface, API, and data interface specifications

---

## 2. Overall Description

### 2.1 Product Perspective

The Issue Management System is a standalone web application with separated frontend and backend architectures:

- **Frontend**: Single Page Application (SPA) using React.js + TypeScript, served independently
- **Backend**: RESTful API using Python FastAPI, served independently
- **Database**: SQLite for development environments, with migration support for future upgrades

The system operates as a 3-tier architecture:
1. Presentation Layer (React frontend)
2. Application Layer (FastAPI backend)
3. Data Layer (SQLite database)

### 2.2 Product Functions

The system provides the following core functions:

1. **User Authentication**: Login, logout, and session management
2. **Issue Management**: Create, read, update, and delete issues
3. **Comment System**: Add and view comments on issues
4. **Issue Navigation**: List, filter, and search issues
5. **Database Administration**: Initialization and migration support
6. **User Interface**: Modern responsive UI with developer-tool aesthetic

### 2.3 User Classes and Characteristics

#### Primary Users

- **Developers**: Software engineers creating and managing issues during development
- **Project Managers**: Team leads overseeing project progress and issue resolution
- **Administrators**: System administrators managing users and system configuration

#### User Characteristics

- Technical proficiency with web applications
- Familiarity with issue tracking workflows
- Experience with developer tools (Git, CLI tools, IDEs)
- Preference for keyboard shortcuts and efficiency features

### 2.4 Operating Environment

#### Frontend Environment

- **Modern Web Browsers**: Chrome, Firefox, Safari, Edge (latest 2 versions)
- **Screen Resolution**: 1280×720 minimum, responsive design for tablets
- **JavaScript Runtime**: ES6+ support required

#### Backend Environment

- **Python Runtime**: Python 3.10+
- **Web Server**: Uvicorn ASGI server
- **Database**: SQLite 3.x
- **Operating System**: Cross-platform (Windows, Linux, macOS)

#### Development Environment

- **Node.js**: 18+ for frontend build
- **Package Managers**: npm/yarn for frontend, pip for backend
- **Version Control**: Git for source control

### 2.5 Design and Implementation Constraints

#### Technology Constraints

- Frontend MUST use React.js with TypeScript
- UI styling MUST use Tailwind CSS
- Component library preference: shadcn/ui
- Backend MUST use Python FastAPI framework
- Database access MUST use SQLAlchemy ORM
- Database migrations MUST use Alembic
- Frontend build tool MUST be Vite

#### Architectural Constraints

- Frontend and backend MUST be deployed independently
- API communication MUST use RESTful architecture
- Session management MUST use server-side sessions
- Authentication MUST be session-based (not token-based)

#### Development Constraints

- Code MUST follow TDD principles (tests before implementation)
- All features MUST have corresponding unit and integration tests
- Code MUST meet quality thresholds: 95% coverage, 95% pass rate
- Database schema changes MUST be done through migrations

### 2.6 Assumptions and Dependencies

#### Assumptions

- Users have modern web browsers with JavaScript enabled
- Development team has familiarity with Python and TypeScript ecosystems
- SQLite is sufficient for initial deployment (no concurrent write contention)
- System operates in trusted network environment (no need for advanced security features)
- Single-region deployment (no multi-region requirements)

#### Dependencies

- **External Libraries**: All dependencies specified in package.json and requirements.txt
- **Development Tools**: Node.js, Python, Git for development workflow
- **Browser APIs**: LocalStorage for session tokens, Fetch API for HTTP requests
- **Database**: SQLite for data persistence

---

## 3. Functional Requirements

> Each functional requirement MUST be uniquely identifiable, traceable, and testable.

### 3.1 Issue Management Module

#### FR-ISSUE-001

**TITLE**
Create Issue

**DESCRIPTION**
The system MUST allow authenticated users to create new issues with the following fields:
- title (required, string, max length 200)
- description (optional, text)
- status (required, enum: Open, In Progress, Done)
- priority (required, enum: Low, Medium, High, Critical)
- assignee (optional, reference to user)
- reporter (required, auto-populated from current user)

**RATIONALE**
Issue creation is the primary entry point for tracking work items in the system.

**ACCEPTANCE_CRITERIA**
- [ ] Authenticated users can access issue creation form
- [ ] Required field validation prevents submission without title, status, and priority
- [ ] Title field accepts maximum 200 characters
- [ ] Description field accepts multi-line text input
- [ ] Status dropdown shows all valid status options
- [ ] Priority dropdown shows all valid priority options
- [ ] Assignee dropdown shows available users (optional selection)
- [ ] Reporter field is auto-populated with current user and not editable
- [ ] Successful creation redirects to issue detail page
- [ ] Failed creation displays appropriate error messages

---

#### FR-ISSUE-002

**TITLE**
View Issue List

**DESCRIPTION**
The system MUST display a list of all issues in the system in a table format with columns:
- Issue ID
- Title
- Status
- Priority
- Assignee
- Reporter
- Created timestamp

The list MUST support pagination with configurable page size (default: 25 issues per page).

**RATIONALE**
Users need to browse and overview all issues in the system for project tracking.

**ACCEPTANCE_CRITERIA**
- [ ] Issue list is displayed in a compact table format
- [ ] Each column is sortable (ID, Title, Status, Priority, Assignee, Reporter, Created)
- [ ] Pagination controls are displayed at bottom of table
- [ ] Page size is configurable (25, 50, 100 per page)
- [ ] Each issue row is clickable to navigate to issue detail page
- [ ] Status and priority are visually distinguished with badges/colors
- [ ] Table maintains readable density with soft borders and subtle hover states
- [ ] Empty state shows appropriate message when no issues exist

---

#### FR-ISSUE-003

**TITLE**
View Issue Detail

**DESCRIPTION**
The system MUST display detailed information for a single issue including:
- All issue fields (title, description, status, priority, assignee, reporter)
- Creation timestamp
- Last update timestamp
- Associated comments (with author and timestamp)
- Action buttons for edit and delete (for authorized users)

**RATIONALE**
Users need to view complete issue information to understand context and history.

**ACCEPTANCE_CRITERIA**
- [ ] Issue detail page displays all issue fields in clear layout
- [ ] Title and description are prominently displayed
- [ ] Status and priority are visually distinguished with badges
- [ ] Assignee and reporter display user names with avatars
- [ ] Creation and update timestamps are formatted in human-readable format
- [ ] Comments section displays all comments in chronological order
- [ ] Each comment shows author name, avatar, and timestamp
- [ ] Edit button is visible only to reporter, assignee, or administrator
- [ ] Delete button is visible only to reporter or administrator
- [ ] 404 error is displayed for non-existent issue IDs

---

#### FR-ISSUE-004

**TITLE**
Edit Issue

**DESCRIPTION**
The system MUST allow authorized users (reporter, assignee, or administrator) to edit existing issues. All fields except reporter are editable.

**RATIONALE**
Issues need to be updated as work progresses and requirements change.

**ACCEPTANCE_CRITERIA**
- [ ] Edit button is visible only to authorized users (reporter, assignee, administrator)
- [ ] Edit form pre-populates all existing issue values
- [ ] All fields except reporter are editable
- [ ] Required field validation is enforced on submission
- [ ] Successful update redirects to issue detail page with updated values
- [ ] Failed update displays appropriate error messages
- [ ] Last update timestamp is automatically updated on save
- [ ] Concurrent edit detection prevents overwriting newer changes

---

#### FR-ISSUE-005

**TITLE**
Delete Issue

**DESCRIPTION**
The system MUST allow authorized users (reporter or administrator) to delete existing issues. Deletion MUST require confirmation and is irreversible.

**RATIONALE**
Users need ability to remove incorrect or obsolete issues from the system.

**ACCEPTANCE_CRITERIA**
- [ ] Delete button is visible only to authorized users (reporter, administrator)
- [ ] Delete action requires confirmation dialog with issue title
- [ ] Confirmed deletion permanently removes issue from database
- [ ] Associated comments are also deleted (cascade deletion)
- [ ] Successful deletion redirects to issue list page
- [ ] Failed deletion displays appropriate error message
- [ ] Deletion is logged for audit purposes

---

#### FR-ISSUE-006

**TITLE**
Filter Issues by Status

**DESCRIPTION**
The system MUST allow users to filter the issue list by status field (Open, In Progress, Done). Multiple statuses can be selected simultaneously.

**RATIONALE**
Users need to focus on specific issue states for workflow management.

**ACCEPTANCE_CRITERIA**
- [ ] Status filter is displayed above issue list table
- [ ] Filter shows checkbox options for each status value
- [ ] Multiple statuses can be selected simultaneously
- [ ] Selecting no statuses shows all issues (filter disabled)
- [ ] Filter is applied immediately on selection change
- [ ] Active filter selections are visually indicated
- [ ] Filter state is maintained across pagination
- [ ] Clear filter button resets to show all issues

---

#### FR-ISSUE-007

**TITLE**
Search Issues by Title

**DESCRIPTION**
The system MUST allow users to search issues by title using a text search field. Search MUST perform case-insensitive substring matching.

**RATIONALE**
Users need to quickly locate specific issues by title keywords.

**ACCEPTANCE_CRITERIA**
- [ ] Search field is displayed above issue list table
- [ ] Search performs case-insensitive substring matching on title field
- [ ] Search results update as user types (debounced, 300ms delay)
- [ ] Empty search field shows all issues (search disabled)
- [ ] Active search is visually indicated in search field
- [ ] Search state is maintained across pagination
- [ ] Clear search button resets search field
- [ ] Search and filter can be used together (combined criteria)

---

### 3.2 User Authentication Module

#### FR-AUTH-001

**TITLE**
User Registration

**DESCRIPTION**
The system MUST allow new users to register with username and password. Username MUST be unique and valid (alphanumeric, underscore, hyphen only, 3-30 characters). Password MUST meet minimum security requirements (8+ characters).

**RATIONALE**
User registration enables team members to access the system.

**ACCEPTANCE_CRITERIA**
- [ ] Registration form is accessible from login page
- [ ] Username field accepts alphanumeric, underscore, and hyphen characters
- [ ] Username length is constrained to 3-30 characters
- [ ] Username uniqueness is validated before submission
- [ ] Password field requires minimum 8 characters
- [ ] Password confirmation field must match original password
- [ ] Successful registration creates user record and redirects to login
- [ ] Failed registration displays appropriate error messages
- [ ] Registration is disabled when maximum user limit is reached (configurable, default: 100 users)

---

#### FR-AUTH-002

**TITLE**
User Login

**DESCRIPTION**
The system MUST authenticate users with username and password using session-based authentication. Successful authentication MUST create a server-side session and return session identifier to client.

**RATIONALE**
Login is the primary authentication mechanism for system access.

**ACCEPTANCE_CRITERIA**
- [ ] Login form accepts username and password
- [ ] Username validation checks for user existence
- [ ] Password validation verifies credential correctness
- [ ] Successful login creates server-side session record
- [ ] Session identifier is stored in client (cookie or local storage)
- [ ] Successful login redirects to issue list page
- [ ] Failed login displays generic "Invalid credentials" error
- [ ] Login form is protected against brute force (rate limiting: 5 attempts per minute)
- [ ] Session timeout is configurable (default: 24 hours)

---

#### FR-AUTH-003

**TITLE**
User Logout

**DESCRIPTION**
The system MUST allow authenticated users to logout and terminate their session. Session identifier MUST be invalidated on server and removed from client.

**RATIONALE**
Logout provides secure session termination and prevents unauthorized access.

**ACCEPTANCE_CRITERIA**
- [ ] Logout button is accessible in navigation bar
- [ ] Logout action requires confirmation
- [ ] Confirmed logout invalidates server-side session
- [ ] Session identifier is removed from client storage
- [ ] Successful logout redirects to login page
- [ ] Unauthenticated access to protected pages redirects to login
- [ ] Logout is available from all pages (consistent navigation)

---

#### FR-AUTH-004

**TITLE**
Session Validation

**DESCRIPTION**
The system MUST validate session identifier on each authenticated request. Invalid or expired sessions MUST result in 401 Unauthorized response and redirect to login page.

**RATIONALE**
Session validation ensures only authenticated users can access protected resources.

**ACCEPTANCE_CRITERIA**
- [ ] Each API request includes session identifier in headers
- [ ] Server validates session existence and expiration on each request
- [ ] Valid sessions allow request processing
- [ ] Invalid sessions return 401 Unauthorized response
- [ ] Expired sessions return 401 Unauthorized response
- [ ] 401 responses trigger client-side redirect to login page
- [ ] Session expiration is checked on server (not client trust)
- [ ] Session activity updates last-access timestamp

---

### 3.3 Comment System Module

#### FR-COMMENT-001

**TITLE**
Add Comment to Issue

**DESCRIPTION**
The system MUST allow authenticated users to add comments to existing issues. Each comment MUST include:
- content (required, text, max length 5000 characters)
- author (required, auto-populated from current user)
- timestamp (required, auto-populated from current time)
- issue_id (required, reference to parent issue)

**RATIONALE**
Comments enable collaborative discussion and context sharing on issues.

**ACCEPTANCE_CRITERIA**
- [ ] Comment form is displayed on issue detail page
- [ ] Comment content field accepts multi-line text input
- [ ] Comment content is constrained to maximum 5000 characters
- [ ] Author field is auto-populated with current user
- [ ] Timestamp is auto-populated with current time
- [ ] Successful comment submission adds comment to issue
- [ ] New comment appears immediately in comment list (no refresh required)
- [ ] Failed comment submission displays appropriate error messages
- [ ] Comment count is updated on issue

---

#### FR-COMMENT-002

**TITLE**
View Comments

**DESCRIPTION**
The system MUST display all comments for an issue in chronological order (newest first). Each comment MUST display:
- content
- author name and avatar
- timestamp in human-readable format
- relative time (e.g., "2 hours ago")

**RATIONALE**
Viewing comments provides discussion history and context for issue resolution.

**ACCEPTANCE_CRITERIA**
- [ ] Comments are displayed in chronological order (newest first)
- [ ] Each comment shows author username and avatar
- [ ] Each comment shows timestamp in human-readable format
- [ ] Each comment shows relative time (e.g., "2 hours ago")
- [ ] Comment content is rendered with preserved line breaks
- [ ] Empty state shows appropriate message when no comments exist
- [ ] Comment list is scrollable if more than 10 comments
- [ ] Comments are visually separated with soft borders

---

### 3.4 Database Administration Module

#### FR-DB-001

**TITLE**
Initial Database Initialization

**DESCRIPTION**
The system MUST include a database initialization mechanism that creates database schema, required tables, default data, and initial administrator account. Initialization MUST be idempotent (safe to run multiple times).

**RATIONALE**
Database initialization enables quick environment setup and deployment.

**ACCEPTANCE_CRITERIA**
- [ ] Initialization script is executable via command (`make init-db` or `python scripts/init_db.py`)
- [ ] Initialization creates database schema if not exists
- [ ] Initialization creates all required tables
- [ ] Initialization creates default data (statuses, priorities if applicable)
- [ ] Initialization creates initial administrator account (username: admin, password: passwd)
- [ ] Initialization checks for existing administrator account before creation
- [ ] Initialization is idempotent (multiple executions are safe)
- [ ] Initialization logs all operations for troubleshooting
- [ ] Failed initialization rolls back all changes

---

#### FR-DB-002

**TITLE**
Database Migration

**DESCRIPTION**
The system MUST include a database migration mechanism supporting schema version upgrades. Migration system MUST track execution history, prevent duplicate migrations, and support incremental migrations.

**RATIONALE**
Database migration enables safe schema evolution across deployments.

**ACCEPTANCE_CRITERIA**
- [ ] Migration system uses Alembic framework
- [ ] Migration command is available (`make migrate` or `alembic upgrade head`)
- [ ] Migrations are version-controlled with unique identifiers
- [ ] Migration history is tracked in database table
- [ ] Duplicate migrations are detected and prevented
- [ ] Migrations support incremental changes (upgrade and downgrade)
- [ ] Failed migrations roll back changes
- [ ] Migration logs show all executed migrations
- [ ] Migration status command shows current database version

---

#### FR-DB-003

**TITLE**
Initial Administrator Account

**DESCRIPTION**
The system MUST automatically create an initial administrator account during database initialization. Default credentials MUST be:
- username: `admin`
- password: `passwd`

The system MUST NOT recreate the account if it already exists.

**RATIONALE**
Initial administrator account provides immediate system access for initial configuration.

**ACCEPTANCE_CRITERIA**
- [ ] Administrator account is created during initialization
- [ ] Username is `admin`
- [ ] Password is `passwd` (plaintext in initialization, hashed in database)
- [ ] Account has administrator role/privileges
- [ ] Account creation is checked before execution (idempotent)
- [ ] Existing administrator account is not recreated
- [ ] Failed account creation logs error but does not fail initialization
- [ ] Administrator account can access all administrative functions

---

### 3.5 User Interface Module

#### FR-UI-001

**TITLE**
Top Horizontal Navigation

**DESCRIPTION**
The system MUST implement a top horizontal navigation bar with the following elements:
- Application logo/title (left)
- Navigation links (center): Issues, Login/Logout
- User profile indicator (right, when authenticated)

**RATIONALE**
Top navigation provides consistent access to primary application functions.

**ACCEPTANCE_CRITERIA**
- [ ] Navigation bar is fixed at top of page
- [ ] Logo/title is positioned on left side
- [ ] Navigation links are centered (Issues, Login/Logout)
- [ ] User profile indicator is positioned on right (when authenticated)
- [ ] Navigation links change based on authentication state
- [ ] Active page is indicated in navigation
- [ ] Navigation bar has soft border at bottom
- [ ] Navigation bar is responsive (collapses to hamburger menu on mobile)

---

#### FR-UI-002

**TITLE**
Responsive Design

**DESCRIPTION**
The system MUST be responsive and support desktop, tablet, and mobile screen sizes. Desktop is primary design target with mobile-first responsive enhancements.

**RATIONALE**
Responsive design ensures accessibility across various devices and screen sizes.

**ACCEPTANCE_CRITERIA**
- [ ] Desktop layout (1280×720 minimum) is primary design target
- [ ] Tablet layout (768×1024) adapts content and navigation
- [ ] Mobile layout (375×667 minimum) provides optimized experience
- [ ] Navigation adapts to hamburger menu on mobile
- [ ] Tables adapt to card layout on mobile
- [ ] Forms adapt to full-width fields on mobile
- [ ] Images and media scale appropriately
- [ ] Touch targets are minimum 44×44 pixels on mobile
- [ ] Responsive breakpoints: desktop (≥1280px), tablet (768px-1279px), mobile (<768px)

---

#### FR-UI-003

**TITLE**
Developer Tool UI Style

**DESCRIPTION**
The system MUST follow a modern minimalist developer-tool UI style inspired by Linear, Plane, and Vercel Dashboard. The UI MUST use:
- Top horizontal navigation
- Compact enterprise density
- Clean spacing and consistent margins
- Monochrome-first color palette
- Soft borders and subtle shadows
- Professional engineering-focused visual language

The system MUST avoid:
- Glassmorphism effects
- Excessive gradients
- Marketing-style SaaS visuals
- Oversized spacing

**RATIONALE**
Developer tool aesthetic provides familiar, efficient interface for technical users.

**ACCEPTANCE_CRITERIA**
- [ ] Color palette is primarily monochrome with minimal accent colors
- [ ] Typography is technical and readable (system fonts preferred)
- [ ] Spacing is consistent (4px base unit, multiples of 4)
- [ ] Borders are soft (1px, subtle contrast)
- [ ] Shadows are low and subtle (box-shadow: 0 1px 3px rgba(0,0,0,0.1))
- [ ] Hover states are subtle (background color changes, no transforms)
- [ ] Components have compact density (reduced padding, tight spacing)
- [ ] No glassmorphism or backdrop-filter effects are used
- [ ] Gradients are minimal (only for subtle accents)
- [ ] Layout is grid-based with consistent alignment

---

#### FR-UI-004

**TITLE**
Table Components

**DESCRIPTION**
The system MUST implement table components with compact layout, readable density, subtle hover state, and soft borders for issue lists and data display.

**RATIONALE**
Tables are primary data display components requiring optimized readability and interaction.

**ACCEPTANCE_CRITERIA**
- [ ] Table layout is compact (reduced padding, tight spacing)
- [ ] Table density is readable (not cramped, sufficient whitespace)
- [ ] Table borders are soft (1px, subtle contrast)
- [ ] Row hover states are subtle (background color change)
- [ ] Header row is visually distinguished (background or bold text)
- [ ] Sortable columns have visible sort indicators
- [ ] Tables support pagination controls
- [ ] Tables handle empty states with appropriate messages
- [ ] Table cells support truncation for long content (ellipsis)

---

#### FR-UI-005

**TITLE**
Form Components

**DESCRIPTION**
The system MUST implement form components with consistent spacing, minimal visual noise, and unified button/input style following the developer tool aesthetic.

**RATIONALE**
Consistent form design provides predictable user interaction patterns.

**ACCEPTANCE_CRITERIA**
- [ ] Form spacing is consistent (8px or 16px vertical rhythm)
- [ ] Input fields have unified style (border, padding, background)
- [ ] Input fields have subtle focus states (border color change)
- [ ] Buttons have unified style (padding, border-radius, typography)
- [ ] Primary buttons are visually distinguished from secondary buttons
- [ ] Form validation errors are displayed inline (red text, small)
- [ ] Required fields are indicated (asterisk or label)
- [ ] Form labels are positioned consistently (above or beside)
- [ ] Form submit buttons are positioned consistently (bottom-right)

---

#### FR-UI-006

**TITLE**
Card Components

**DESCRIPTION**
The system MUST implement card components with low shadow, restrained border radius, and clean hierarchy for displaying grouped content (issue details, user profiles).

**RATIONALE**
Cards provide visual grouping and hierarchy for related content.

**ACCEPTANCE_CRITERIA**
- [ ] Card shadows are low (box-shadow: 0 1px 3px rgba(0,0,0,0.1))
- [ ] Card border radius is restrained (4px or 6px, not rounded)
- [ ] Card borders are subtle (1px, low contrast)
- [ ] Card content is padded consistently (16px or 24px)
- [ ] Card titles are visually distinguished (bold or larger size)
- [ ] Cards can be nested (child cards have reduced visual weight)
- [ ] Card hover states are subtle (border color or shadow change)
- [ ] Empty card states have appropriate placeholder content

---

## 4. Non-Functional Requirements

### 4.1 Performance

#### NFR-PERF-001

**TITLE**
API Response Time

**DESCRIPTION**
The system MUST respond to API requests within specified time thresholds under normal load conditions.

**ACCEPTANCE_CRITERIA**
- [ ] Issue list API responds within 500ms (p95) for up to 100 issues
- [ ] Issue detail API responds within 200ms (p95)
- [ ] Issue creation API responds within 300ms (p95)
- [ ] Issue update API responds within 300ms (p95)
- [ ] Issue deletion API responds within 300ms (p95)
- [ ] Comment creation API responds within 200ms (p95)
- [ ] Login API responds within 500ms (p95)
- [ ] Logout API responds within 200ms (p95)

---

#### NFR-PERF-002

**TITLE**
Frontend Rendering Performance

**DESCRIPTION**
The system MUST render frontend pages and interactions within specified time thresholds.

**ACCEPTANCE_CRITERIA**
- [ ] Initial page load completes within 3 seconds (p95) on 3G connection
- [ ] Issue list page renders within 1 second (p95) after data load
- [ ] Issue detail page renders within 500ms (p95) after data load
- [ ] Form interactions (focus, blur, validation) complete within 100ms
- [ ] Page transitions complete within 300ms (p95)
- [ ] Search filter updates complete within 200ms (p95) after debounce
- [ ] Lighthouse Performance Score is ≥90

---

#### NFR-PERF-003

**TITLE**
Database Query Performance

**DESCRIPTION**
The system MUST execute database queries within specified time thresholds.

**ACCEPTANCE_CRITERIA**
- [ ] Simple SELECT queries (single table, indexed column) complete within 50ms (p95)
- [ ] JOIN queries (2-3 tables) complete within 100ms (p95)
- [ ] INSERT queries complete within 100ms (p95)
- [ ] UPDATE queries complete within 100ms (p95)
- [ ] DELETE queries complete within 100ms (p95)
- [ ] Database indexes are defined for all foreign keys and frequently filtered columns
- [ ] Query execution plans are reviewed for optimization

---

#### NFR-PERF-004

**TITLE**
Scalability Requirements

**DESCRIPTION**
The system MUST support specified concurrent user and data volumes for development environment.

**ACCEPTANCE_CRITERIA**
- [ ] System supports 10 concurrent users in development environment
- [ ] System supports 1000 issues in database without performance degradation
- [ ] System supports 100 comments per issue without performance degradation
- [ ] System supports 100 registered users without performance degradation
- [ ] Database file size remains under 100MB for 1000 issues
- [ ] API response times remain within thresholds at maximum capacity

---

### 4.2 Security

#### NFR-SEC-001

**TITLE**
Password Storage

**DESCRIPTION**
The system MUST store user passwords using secure one-way hashing algorithm (bcrypt, scrypt, or Argon2) with appropriate salt and work factor.

**ACCEPTANCE_CRITERIA**
- [ ] Passwords are hashed using bcrypt with minimum 12 work factor
- [ ] Each password has unique salt
- [ ] Plain-text passwords are never stored in database
- [ ] Plain-text passwords are never logged or displayed
- [ ] Password hashing is performed before database storage
- [ ] Password comparison uses constant-time algorithm (timing attack safe)

---

#### NFR-SEC-002

**TITLE**
Session Management

**DESCRIPTION**
The system MUST implement secure session management with server-side session storage, secure session identifiers, and appropriate session timeout.

**ACCEPTANCE_CRITERIA**
- [ ] Session identifiers are generated using cryptographically secure random generator
- [ ] Session identifiers are minimum 128 bits (16 bytes) in length
- [ ] Session identifiers are stored securely on client (HttpOnly cookie or local storage)
- [ ] Sessions expire after 24 hours of inactivity (configurable)
- [ ] Sessions are invalidated on logout
- [ ] Session expiration is checked on each request
- [ ] Concurrent sessions per user are limited (default: 3 sessions)

---

#### NFR-SEC-003

**TITLE**
SQL Injection Prevention

**DESCRIPTION**
The system MUST prevent SQL injection attacks through proper parameterized queries and input validation.

**ACCEPTANCE_CRITERIA**
- [ ] All database queries use parameterized queries (SQLAlchemy ORM)
- [ ] User input is validated before database operations
- [ ] Special SQL characters are escaped in user input
- [ ] ORM-level escaping is used (not manual escaping)
- [ ] Dynamic SQL queries are avoided (prefer ORM query building)
- [ ] Database user permissions are minimized (no DROP, GRANT, etc.)

---

#### NFR-SEC-004

**TITLE**
Cross-Site Scripting (XSS) Prevention

**DESCRIPTION**
The system MUST prevent XSS attacks through proper input sanitization and output encoding.

**ACCEPTANCE_CRITERIA**
- [ ] User input is sanitized on submission (HTML tag removal)
- [ ] Output content is HTML-encoded before rendering
- [ ] React's automatic escaping is leveraged (no dangerouslySetInnerHTML)
- [ ] Content-Security-Policy headers are configured
- [ ] XSS vulnerabilities are tested in security tests
- [ ] User-generated content is not executed as JavaScript

---

#### NFR-SEC-005

**TITLE**
Cross-Site Request Forgery (CSRF) Prevention

**DESCRIPTION**
The system MUST implement CSRF protection for state-changing operations.

**ACCEPTANCE_CRITERIA**
- [ ] CSRF tokens are generated for each session
- [ ] CSRF tokens are validated on state-changing requests (POST, PUT, DELETE)
- [ ] CSRF tokens are included in forms and AJAX requests
- [ ] CSRF tokens are rotated after login
- [ ] SameSite cookie attribute is configured (Strict or Lax)

---

#### NFR-SEC-006

**TITLE**
Authentication Rate Limiting

**DESCRIPTION**
The system MUST implement rate limiting for authentication endpoints to prevent brute force attacks.

**ACCEPTANCE_CRITERIA**
- [ ] Login endpoint is rate-limited to 5 attempts per minute per IP address
- [ ] Registration endpoint is rate-limited to 3 attempts per hour per IP address
- [ ] Rate limit violations return 429 Too Many Requests status
- [ ] Rate limit is implemented using backend counter (not client-side)
- [ ] Rate limit expiration is enforced
- [ ] Rate limit status is communicated in response headers

---

### 4.3 Reliability

#### NFR-REL-001

**TITLE**
System Availability

**DESCRIPTION**
The system MUST maintain specified availability for development environment operations.

**ACCEPTANCE_CRITERIA**
- [ ] System uptime is 99% during business hours (9 AM - 5 PM, weekdays)
- [ ] Planned maintenance windows are communicated in advance
- [ ] Unplanned downtime is restored within 1 hour
- [ ] System health check endpoint responds within 200ms
- [ ] Database connectivity is monitored and alerts on failure
- [ ] API service is automatically restarted on crash

---

#### NFR-REL-002

**TITLE**
Data Integrity

**DESCRIPTION**
The system MUST maintain data integrity through database constraints, transactions, and validation.

**ACCEPTANCE_CRITERIA**
- [ ] Foreign key constraints prevent orphan records
- [ ] Unique constraints prevent duplicate records
- [ ] Not-null constraints prevent missing required data
- [ ] Database transactions ensure atomicity (all-or-nothing operations)
- [ ] Rollback is performed on operation failure
- [ ] Input validation is performed before database operations
- [ ] Data consistency is verified with integration tests

---

#### NFR-REL-003

**TITLE**
Error Handling

**DESCRIPTION**
The system MUST handle errors gracefully with appropriate logging, user feedback, and recovery mechanisms.

**ACCEPTANCE_CRITERIA**
- [ ] All exceptions are caught and logged with stack traces
- [ ] User-friendly error messages are displayed (no technical details)
- [ ] HTTP status codes are used appropriately (400, 401, 403, 404, 500, etc.)
- [ ] API errors return structured JSON responses
- [ ] Critical errors trigger administrator notifications
- [ ] Error logs include timestamp, severity, and context
- [ ] Frontend handles API errors gracefully (retry, logout, redirect)

---

#### NFR-REL-004

**TITLE**
Backup and Recovery

**DESCRIPTION**
The system MUST support database backup and recovery for development environment.

**ACCEPTANCE_CRITERIA**
- [ ] Database backup command is available (`make backup` or `python scripts/backup_db.py`)
- [ ] Backups create timestamped backup files
- [ ] Backup files are stored in designated backup directory
- [ ] Database restore command is available
- [ ] Restore operation is tested and documented
- [ ] Backup retention policy is configured (keep last 7 days)
- [ ] Backup failure triggers error notification

---

### 4.4 Usability

#### NFR-USA-001

**TITLE**
Learnability

**DESCRIPTION**
The system MUST be learnable for new users with minimal training, following standard web application conventions.

**ACCEPTANCE_CRITERIA**
- [ ] Standard UI patterns are used (forms, tables, navigation)
- [ ] Icons have tooltips or labels
- [ ] Action buttons have clear labels (not icon-only buttons)
- [ ] Error messages are descriptive and actionable
- [ ] Help text is provided for complex forms
- [ ] Keyboard shortcuts are documented
- [ ] First-time user onboarding is available (optional tour)

---

#### NFR-USA-002

**TITLE**
Efficiency

**DESCRIPTION**
The system MUST enable efficient task completion for common workflows (issue creation, navigation, search).

**ACCEPTANCE_CRITERIA**
- [ ] Issue creation is accessible within 3 clicks from any page
- [ ] Issue search is accessible from any page
- [ ] Keyboard shortcuts are available for common actions
- [ ] Form submission uses Enter key (standard convention)
- [ ] Pagination supports keyboard navigation
- [ ] Filter and search combinations work efficiently
- [ ] Common tasks are documented with step counts

---

#### NFR-USA-003

**TITLE**
Accessibility

**DESCRIPTION**
The system MUST be accessible to users with disabilities, following WCAG 2.1 AA guidelines.

**ACCEPTANCE_CRITERIA**
- [ ] All images have alt text
- [ ] Form inputs have associated labels
- [ ] Color contrast ratios meet WCAG AA standards (4.5:1 for text)
- [ ] Keyboard navigation is possible for all interactions
- [ ] Focus indicators are visible for keyboard users
- [ ] Screen reader compatibility is tested
- [ ] ARIA attributes are used for dynamic content
- [ ] Font sizes are resizable (up to 200%)

---

#### NFR-USA-004

**TITLE**
Error Feedback

**DESCRIPTION**
The system MUST provide clear, actionable error feedback for user errors.

**ACCEPTANCE_CRITERIA**
- [ ] Validation errors are displayed inline with fields
- [ ] Error messages are specific (not "Invalid input" but "Username is required")
- [ ] Error messages suggest corrective actions
- [ ] API errors are displayed with user-friendly messages
- [ ] Network errors are handled with retry options
- [ ] Error states are visually distinguished (red, bold)
- [ ] Error notifications are dismissible

---

### 4.5 Maintainability

#### NFR-MAINT-001

**TITLE**
Code Quality

**DESCRIPTION**
The system MUST maintain code quality standards through testing, documentation, and code review.

**ACCEPTANCE_CRITERIA**
- [ ] Test coverage is ≥95% for source code
- [ ] Test pass rate is ≥95%
- [ ] Code is reviewed before merge
- [ ] Code follows style guides (Python PEP 8, TypeScript ESLint)
- [ ] Code is documented with docstrings and comments
- [ ] Complex functions have explanatory comments
- [ ] Magic numbers and strings are replaced with constants
- [ ] Functions have single responsibility

---

#### NFR-MAINT-002

**TITLE**
Technical Documentation

**DESCRIPTION**
The system MUST include comprehensive technical documentation for setup, development, and deployment.

**ACCEPTANCE_CRATERIA**
- [ ] README.md exists with setup instructions
- [ ] API documentation is available (OpenAPI/Swagger)
- [ ] Database schema is documented
- [ ] Environment variables are documented
- [ ] Development workflow is documented
- [ ] Deployment process is documented
- [ ] Troubleshooting guide is available
- [ ] Documentation is kept up-to-date with code changes

---

#### NFR-MAINT-003

**TITLE**
Configuration Management

**DESCRIPTION**
The system MUST support externalized configuration for environment-specific settings.

**ACCEPTANCE_CRITERIA**
- [ ] Configuration is externalized (not hardcoded)
- [ ] Environment variables are used for sensitive data
- [ ] Configuration files are exampled (.env.example)
- [ ] Default values are provided for all configuration
- [ ] Configuration validation is performed on startup
- [ ] Configuration changes do not require code restart (where possible)
- [ ] Configuration is documented

---

### 4.6 Portability

#### NFR-POR-001

**TITLE**
Cross-Platform Support

**DESCRIPTION**
The system MUST run on multiple operating systems (Windows, Linux, macOS).

**ACCEPTANCE_CRITERIA**
- [ ] Frontend builds successfully on Windows, Linux, macOS
- [ ] Backend runs successfully on Windows, Linux, macOS
- [ ] Database initialization works on all platforms
- [ ] File paths are handled correctly (path separators)
- [ ] Dependencies are cross-platform compatible
- [ ] Documentation includes platform-specific notes

---

#### NFR-POR-002

**TITLE**
Browser Compatibility

**DESCRIPTION**
The system MUST work on major web browsers (Chrome, Firefox, Safari, Edge) with latest 2 versions.

**ACCEPTANCE_CRITERIA**
- [ ] Application functions correctly on Chrome (latest 2 versions)
- [ ] Application functions correctly on Firefox (latest 2 versions)
- [ ] Application functions correctly on Safari (latest 2 versions)
- [ ] Application functions correctly on Edge (latest 2 versions)
- [ ] CSS features are progressively enhanced (fallbacks for older browsers)
- [ ] JavaScript features are transpiled for browser compatibility
- [ ] Browser-specific bugs are documented and worked around

---

## 5. Business Rules

#### BR-001

**DESCRIPTION**
Issue status transitions MUST follow valid state machine transitions:
- Open → In Progress
- Open → Done
- In Progress → Done
- In Progress → Open
- Done → Open
- Done → In Progress

Invalid transitions:
- Open → Open (no change)
- Any status → invalid status (non-existent status)

**ACCEPTANCE_CRITERIA**
- [ ] Status change is validated before update
- [ ] Invalid transitions are rejected with error message
- [ ] Valid transitions are logged for audit
- [ ] Status history is tracked (optional)

---

#### BR-002

**DESCRIPTION**
Issue deletion MUST be restricted to:
- Issue reporter (user who created the issue)
- Administrator users

Assignees CANNOT delete issues they are assigned to (unless they are also the reporter).

**ACCEPTANCE_CRITERIA**
- [ ] Delete permission is checked before deletion
- [ ] Reporter can delete own issues
- [ ] Administrator can delete any issue
- [ ] Assignee cannot delete assigned issues (unless reporter or admin)
- [ ] Unauthorized deletion attempts return 403 Forbidden
- [ ] Successful deletion is logged with user and timestamp

---

#### BR-003

**DESCRIPTION**
Issue editing MUST be restricted to:
- Issue reporter (user who created the issue)
- Issue assignee (user assigned to the issue)
- Administrator users

Other users CANNOT edit issues.

**ACCEPTANCE_CRITERIA**
- [ ] Edit permission is checked before update
- [ ] Reporter can edit own issues
- [ ] Assignee can edit assigned issues
- [ ] Administrator can edit any issue
- [ ] Unauthorized edit attempts return 403 Forbidden
- [ ] Successful edit is logged with user and timestamp

---

#### BR-004

**DESCRIPTION**
Issue assignment MUST respect user existence and uniqueness:
- Assignee must be an existing registered user
- Assignee can be unassigned (null value allowed)
- Multiple users can be assigned to same issue (future: many-to-many)

**ACCEPTANCE_CRITERIA**
- [ ] Assignee existence is validated before assignment
- [ ] Non-existent user assignment is rejected
- [ ] Unassignment (null) is allowed
- [ ] Assignment history is tracked (optional)
- [ ] Assignment notifications are sent (optional, future feature)

---

#### BR-005

**DESCRIPTION**
Priority levels MUST follow defined order and severity:
- Critical > High > Medium > Low
- Default priority for new issues is Medium (unless explicitly set)

**ACCEPTANCE_CRITERIA**
- [ ] Priority values are constrained to defined set
- [ ] Priority comparison follows defined order
- [ ] Default priority is Medium
- [ ] Priority changes are logged (optional)
- [ ] Priority-based sorting is supported

---

#### BR-006

**DESCRIPTION**
Username uniqueness MUST be enforced:
- Usernames are case-insensitive unique
- Username validation allows alphanumeric, underscore, hyphen only
- Username length is constrained to 3-30 characters

**ACCEPTANCE_CRITERIA**
- [ ] Username uniqueness is checked before registration
- [ ] Case-insensitive comparison is used (User123 == user123)
- [ ] Invalid characters are rejected in validation
- [ ] Length constraints are enforced
- [ ] Taken usernames return specific error message

---

## 6. Interface Requirements

### 6.1 User Interface

#### UI-001

**DESCRIPTION**
The user interface MUST provide a consistent, responsive, and accessible interface following the developer tool aesthetic.

**ACCEPTANCE_CRITERIA**
- [ ] UI components are visually consistent (colors, typography, spacing)
- [ ] UI is responsive across devices (desktop, tablet, mobile)
- [ ] UI meets WCAG 2.1 AA accessibility standards
- [ ] UI follows developer tool aesthetic (minimalist, monochrome)
- [ ] UI provides keyboard shortcuts for common actions
- [ ] UI displays loading states for async operations
- [ ] UI handles empty states with appropriate messages

---

### 6.2 API Interfaces

#### API-001

**DESCRIPTION**
The system MUST provide RESTful API endpoints for all frontend operations.

**ENDPOINTS**

**Authentication**:
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout
- `GET /api/auth/me` - Get current user

**Issues**:
- `GET /api/issues` - List issues (with filtering and pagination)
- `GET /api/issues/:id` - Get issue detail
- `POST /api/issues` - Create issue
- `PUT /api/issues/:id` - Update issue
- `DELETE /api/issues/:id` - Delete issue

**Comments**:
- `GET /api/issues/:id/comments` - List comments for issue
- `POST /api/issues/:id/comments` - Add comment to issue

**Health**:
- `GET /api/health` - Health check endpoint

**DATA_FORMAT**
- Request format: JSON
- Response format: JSON
- Character encoding: UTF-8

**ERROR_HANDLING**
- 400 Bad Request: Invalid input or validation error
- 401 Unauthorized: Missing or invalid session
- 403 Forbidden: Insufficient permissions
- 404 Not Found: Resource not found
- 500 Internal Server Error: Server error
- Error response format: `{"error": "Error message", "details": {...}}`

**ACCEPTANCE_CRITERIA**
- [ ] All endpoints are implemented and documented
- [ ] Request/response formats are consistent
- [ ] Error responses follow specified format
- [ ] API documentation is available (OpenAPI/Swagger)
- [ ] API is tested with integration tests
- [ ] API supports CORS for frontend origin

---

### 6.3 Data Interfaces

#### DATA-001

**DESCRIPTION**
The system MUST use SQLAlchemy ORM for database access with defined schema and migrations.

**DATA_SCHEMA**

**Users Table**:
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(30) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Issues Table**:
```sql
CREATE TABLE issues (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status VARCHAR(20) NOT NULL CHECK(status IN ('Open', 'In Progress', 'Done')),
    priority VARCHAR(20) NOT NULL CHECK(priority IN ('Low', 'Medium', 'High', 'Critical')),
    assignee_id INTEGER REFERENCES users(id),
    reporter_id INTEGER NOT NULL REFERENCES users(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Comments Table**:
```sql
CREATE TABLE comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL,
    issue_id INTEGER NOT NULL REFERENCES issues(id) ON DELETE CASCADE,
    author_id INTEGER NOT NULL REFERENCES users(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Sessions Table**:
```sql
CREATE TABLE sessions (
    id VARCHAR(255) PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP NOT NULL,
    last_accessed TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**DIRECTION**
- Bidirectional ORM access (Python objects ↔ Database)
- Migrations: Python code → Database schema

**ACCEPTANCE_CRITERIA**
- [ ] Database schema is defined in SQLAlchemy models
- [ ] Foreign key constraints are defined
- [ ] Indexes are defined for foreign keys and frequently filtered columns
- [ ] Migrations are tracked with Alembic
- [ ] Database initialization script creates all tables
- [ ] Schema is documented in this SRS document
- [ ] ORM queries are tested with integration tests
