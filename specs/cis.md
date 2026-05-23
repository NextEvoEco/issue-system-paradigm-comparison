---
id: r03-cis
document: Conceptual Implementation Specification (CIS)
version: 2.1
status: Draft
author: Spark Tsai
created: 2026-05-22
updated: 2026-05-23
srs_version: 1.1
srs_id: s01-srs
sds_version: 2.1
sds_id: s02-sds
cas_version: 2.1
cas_id: r02-cas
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
> - **CAS** provides architectural framework �� CIS guides implementation within that framework
> - **CSS** provides detailed code structure → CIS informs the structural organization
>
> This document **does NOT define execution algorithms, detailed code logic, or specific implementation syntax**.
> It focuses on **conceptual implementation guidance** that bridges design and architecture with concrete coding.

---

## Change History

| Version | Date       | Author     | Description                                |
| ------- | ---------- | ---------- | ------------------------------------------ |
| 2.1     | 2026-05-23 | Spark Tsai | Added User Management conceptual decisions |
| 2.0     | 2026-05-22 | Spark Tsai | Refactored to v2.1 template format         |
| 1.0     | 2026-05-17 | Spark Tsai | Initial CIS for Issue System               |

---

## 1. Introduction

### 1.1 Purpose

This Conceptual Implementation Specification (CIS) document provides conceptual implementation guidance for the Issue Management System. It explains how to implement the abstract design concepts from the SDS within the architectural constraints defined by the CAS, focusing on the reasoning behind implementation approaches without prescribing specific algorithms or code syntax.

### 1.2 Scope

The CIS covers:
- **Implementation Approach** - How to conceptually implement abstract design within architectural constraints
- **Design-to-Architecture Mapping** - Mapping SDS components to CAS architectural elements
- **Integration Patterns** - How different architectural components should conceptually interact
- **Implementation Sequencing** - Conceptual order and dependencies for implementation
- **Technical Considerations** - Key technical factors to consider during implementation

The CIS excludes:
- Execution algorithms and detailed code logic (delegated to CSS and implementation)
- Abstract design concepts without implementation context (delegated to SDS)
- Programming architecture constraints (delegated to CAS)

### 1.3 Definitions, Acronyms, Abbreviations

| Term | Description                             |
| ---- | --------------------------------------- |
| CIS  | Conceptual Implementation Specification |
| DC   | Decision (conceptual decision ID)       |
| SRS  | Software Requirements Specification     |
| SDS  | Software Design Specification           |
| CAS  | Coding Architecture Specification       |
| CSS  | Code Structure Specification            |
| ORM  | Object-Relational Mapping               |

### 1.4 References

| Document      | Location                           |
| ------------- | ---------------------------------- |
| SRS v1.1      | specs/srs.md                       |
| SDS v2.1      | specs/sds.md                       |
| CAS v2.1      | specs/cas.md                       |
| Configuration | skills/contract-coding/config.yaml |

### 1.5 Document Overview

This document is organized into three main sections:
1. Introduction - Purpose, scope, and terminology
2. Conceptual Model Overview - Conceptual context, approach, and patterns
3. Implementation Guidance Structure - Conceptual guidance for implementing each domain area

---

## 2. Conceptual Model Overview

### 2.1 Conceptual Context

The Issue Management System operates as a separated frontend/backend architecture where:

- **Frontend** maintains a conceptual state of user authentication and cached issue data
- **Backend** maintains the authoritative state of all persistent data
- **Session** represents the authentication contract between frontend and backend
- **API** serves as the state synchronization mechanism

This separation enables independent development and scaling while maintaining clear state ownership boundaries.

### 2.2 Conceptual Approach

The system interprets conditions through **declarative decision structures**:

- **Authentication**: Session validity determines access permission
- **Authorization**: Ownership relationships and account status determine modification permission
- **State**: Frontend state is a cached projection of backend state
- **Integrity**: Database transactions ensure atomic state transitions

Each decision represents a conceptual rule that guides implementation without specifying execution flow.

### 2.3 Conceptual Patterns

**Session Identity Pattern**: Session token uniquely identifies a user identity across requests

**Ownership Pattern**: Resource ownership determines modification permission (reporter for issues, author for comments)

**Authorization Independence Pattern**: Authorization decisions are independent of authentication state

**Cache Invalidation Pattern**: Backend state changes invalidate corresponding frontend cache entries

**Atomic Transition Pattern**: Multi-step operations either complete entirely or rollback completely

---

## 3. Implementation Guidance Structure

> Each implementation guidance MUST be uniquely identifiable, actionable, and composable.
> Guidance order follows implementation dependencies.

### 3.1 Authentication Implementation Guidance

#### DC-AUTH-001

**TITLE**
Session-Based Authentication Implementation

**DESCRIPTION**
A user is considered authenticated when a valid session exists. A session is valid when the session token matches a stored session record, the session expiration timestamp is in the future, and the associated user account exists and is active.

**IMPLEMENTATION APPROACH**
Session-based authentication provides server-controlled security with centralized invalidation capability. Sessions are created on successful login, validated on each protected request, and terminated on logout. The session token is transmitted via HTTP cookies for automatic inclusion with requests.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-APP-001 (Authentication Service) → CAS-MOD-APP-001 (Authentication Service Module)
- SDS SDS-XCUT-SEC-001 (Security Cross-Cutting) → CAS-IC-002 (CORS Configuration), CAS-IC-003 (Axios Client Configuration)
- CAS-DC-001 (Session-Based Authentication Design) defines the architectural pattern

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Immediate session revocation capability
- Server-controlled expiration
- Centralized authentication state management

*Disadvantages*:
- Requires database lookup on each authenticated request
- Doesn't scale horizontally without session sharing mechanism
- Increased server-side state storage

*Alternatives Considered*:
1. JWT Token-Based: Stateless but harder to revoke immediately
2. API Key: Simpler but less secure for web applications
3. OAuth 2.0: Overkill for single-tenant application

**INTEGRATION PATTERNS**
- Every protected endpoint requires session validation middleware
- Session creation occurs after successful credential validation
- Session termination occurs on explicit logout or expiration
- Frontend axios client automatically includes session cookie with each request
- Failed session validation returns 401 status code

**TRACE**
- SRS: FR-AUTH-001, FR-AUTH-002, FR-AUTH-003, FR-AUTH-004
- SDS: SDS-DES-APP-001, SDS-XCUT-SEC-001
- CAS: CAS-DC-001, CAS-INT-API-001

---

#### DC-AUTH-002

**TITLE**
Password Hashing Implementation

**DESCRIPTION**
User passwords are never stored in plain text. Passwords are hashed using the bcrypt algorithm with automatic salt generation before storage. Password verification compares the hash of the provided password against the stored hash using a constant-time comparison algorithm.

**IMPLEMENTATION APPROACH**
Password hashing occurs before storage (registration) and before verification (login). The bcrypt algorithm is intentionally slow to protect against brute-force attacks. Salt is generated automatically by the bcrypt library to protect against rainbow table attacks.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-XCUT-SEC-001 (Security Cross-Cutting) → CAS-TC-005 (FastAPI Dependency Injection)
- CAS-DC-002 (Password Hashing Requirement) defines the mandatory hashing constraint

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Database compromise doesn't reveal actual passwords
- Salt protection against rainbow table attacks
- Automatic work factor adjustment for hardware improvements

*Disadvantages*:
- Hashing is computationally expensive (intentionally)
- Password recovery requires reset flow, not retrieval
- Adds latency to login and registration operations

*Alternatives Considered*:
1. Plain Text: Simple but extremely insecure
2. Reversible Encryption: Allows recovery but vulnerable to key compromise
3. Argon2: More modern algorithm but less widely supported than bcrypt

**INTEGRATION PATTERNS**
- Password validation occurs during authentication service login method
- Password hashing occurs during user registration service method
- Password length must be validated before hashing to prevent DoS
- Hash comparison must use constant-time algorithm to prevent timing attacks
- Hashing work factor is configured via application settings

**TRACE**
- SRS: FR-AUTH-001, NFR-SEC-001
- SDS: SDS-XCUT-SEC-001
- CAS: CAS-DC-002

---

#### DC-AUTH-003

**TITLE**
Authorization Service Implementation

**DESCRIPTION**
Authorization determines what actions an authenticated user can perform on specific resources. Authorization is separated from authentication and considers account status, resource ownership, and administrative privileges. Authorization checks occur independently of session validity.

**IMPLEMENTATION APPROACH**
Authorization service provides centralized permission checking that evaluates three dimensions: account status (active/inactive), resource ownership (creator/assignee/admin), and operation type (read/write/delete). Authorization decisions return boolean allow/deny results with specific denial reasons. All protected operations route through authorization checks before business logic execution.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-APP-006 (Authorization Manager Design) → CAS-MOD-APP-006 (Authorization Service Module)
- CAS-DC-006 (Authorization/Authentication Separation) defines the separation constraint
- CAS-TC-007 (Account Status Validation) defines status validation requirements

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Clear separation between authentication (who) and authorization (what)
- Centralized authorization logic for consistency
- Independent validation of account status from session validity
- Single point for auditing permission decisions

*Disadvantages*:
- Additional service layer increases complexity
- Authorization checks on every operation add overhead
- Requires careful design of permission rules to avoid confusion

*Alternatives Considered*:
1. Combined AuthN/AuthZ: Single service for both (less separation of concerns)
2. Middleware-Based: Authorization only at middleware level (less granular)
3. Attribute-Based Access Control (ABAC): More flexible but more complex

**INTEGRATION PATTERNS**
- All service methods call authorization service before business logic
- Authorization checks account status independently from session validity
- Resource ownership validated by comparing user IDs (reporter, assignee)
- Admin privileges bypass ownership checks but not status checks
- Failed authorization returns 403 Forbidden with specific reason
- Authorization state changes (account deactivated) terminate existing sessions

**TRACE**
- SRS: FR-AUTH-003, FR-USER-004, FR-USER-005, FR-USER-006, FR-USER-007, NFR-SEC-003
- SDS: SDS-DES-APP-004, SDS-DES-APP-006, SDS-ERR-AUTH-001
- CAS: CAS-DC-006, CAS-TC-007, CAS-INT-API-003

---

### 3.2 Issue Management Implementation Guidance

#### DC-ISSUE-001

**TITLE**
Issue Status Values Implementation

**DESCRIPTION**
Issue status is constrained to three valid values: Open, In Progress, Done. Status is a required field with default value Open. Any transition between status values is permitted without workflow enforcement.

**IMPLEMENTATION APPROACH**
Status is implemented as an enumerated type in both backend (Python Enum) and frontend (TypeScript enum). The three values provide sufficient granularity for MVP workflow without complexity. Free transitions allow flexibility without rigid workflow state machine.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-DATA-001 (Data Models) → CAS-INT-DATA-001 (ORM Model Definition)
- CAS-DC-004 (Schema-Based Validation) defines the validation constraint

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Simple mental model for users
- No complex workflow state machine implementation
- Easy to extend with additional values later

*Disadvantages*:
- No enforced process (can skip from Open to Done)
- Limited visibility into work progress granularity
- Potential for inconsistent status usage

*Alternatives Considered*:
1. Five Values: Add "Verified" and "Closed" for more workflow states
2. Workflow-Based: Enforce valid transitions (e.g., must go through In Progress)
3. Custom Statuses: Allow user-defined statuses

**INTEGRATION PATTERNS**
- Status field displayed with color coding in UI (Open: gray, In Progress: blue, Done: green)
- Status filter allows selecting any of the three values
- Status update accepts any valid value without transition validation
- Database constraint enforces only valid enum values
- Frontend and backend enums must stay synchronized

**TRACE**
- SRS: FR-ISSUE-001, FR-ISSUE-006, BR-ISSUE-001
- SDS: SDS-DES-DATA-001
- CAS: CAS-DC-004

---

#### DC-ISSUE-002

**TITLE**
Issue Priority Values Implementation

**DESCRIPTION**
Issue priority is constrained to three valid values: Low, Medium, High. Priority is a required field with default value Medium. Priority has no functional impact on system behavior; it is informational only for display and sorting.

**IMPLEMENTATION APPROACH**
Priority is implemented as an enumerated type in both backend and frontend. The three levels provide sufficient categorization without overwhelming complexity. Default to Medium to avoid skewing toward extreme values (bikeshedding prevention).

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-DATA-001 (Data Models) → CAS-INT-DATA-001 (ORM Model Definition)
- CAS-DC-004 (Schema-Based Validation) defines the validation constraint

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Simple prioritization scheme
- Medium default avoids bikeshedding
- Easy to understand for users

*Disadvantages*:
- No urgency-based auto-sorting or escalation
- Limited granularity for fine-grained prioritization
- Potential for most issues to be marked "High"

*Alternatives Considered*:
1. Five Levels: Add "Critical" and "Trivial" for more range
2. Numeric Priority: Allow 1-100 for precise ranking
3. Impact-Based: Link priority to business impact categories

**INTEGRATION PATTERNS**
- Priority field displayed with visual indicators in UI (Low: down arrow, Medium: dash, High: up arrow)
- Priority update accepts any valid value
- Database constraint enforces only valid enum values
- Priority does not affect any system behavior (informational only)
- Sorting by priority orders as High > Medium > Low

**TRACE**
- SRS: FR-ISSUE-001, BR-ISSUE-003
- SDS: SDS-DES-DATA-001
- CAS: CAS-DC-004

---

#### DC-ISSUE-003

**TITLE**
Issue Ownership Implementation

**DESCRIPTION**
An issue has two ownership roles: reporter (creator) and assignee (responsible party). Only the reporter can delete the issue. Both reporter and assignee can edit the issue. This dual ownership model balances data protection with collaboration flexibility.

**IMPLEMENTATION APPROACH**
Ownership is enforced at the service layer before data modification. The reporter field is immutable after creation. Authorization checks compare the authenticated user's session against the reporter and assignee fields. Permission denial returns 403 Forbidden status.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-APP-001 (Authentication Service) → CAS-MOD-APP-001 (Authentication Service Module)
- SDS SDS-DES-APP-002 (Issue Service) → CAS-MOD-APP-002 (Issue Service Module)
- CAS-AC-003 (Stateless Backend Design) enables per-request authorization

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Clear ownership model
- Prevents unauthorized deletion
- Allows collaboration through assignee edit permission

*Disadvantages*:
- No admin override capability
- Assignee cannot delete even if reporter is unavailable
- Reporter field immutability requires database constraint

*Alternatives Considered*:
1. Reporter-Only Edit: Only reporter can modify (more restrictive)
2. Any Authenticated User: Open editing model (less secure)
3. Role-Based: Admin users have special permissions (more complex)

**INTEGRATION PATTERNS**
- Edit/delete permissions validated on each request in service layer
- Frontend shows/hides action buttons based on ownership check
- Authorization check returns 403 for unauthorized modification attempts
- Reporter field immutable after creation enforced at ORM and API levels
- Session provides current user identity for ownership comparison

**TRACE**
- SRS: FR-ISSUE-003, FR-ISSUE-004, BR-ISSUE-002
- SDS: SDS-DES-APP-001
- CAS: CAS-AC-003

---

#### DC-ISSUE-004

**TITLE**
Issue Filtering Implementation

**DESCRIPTION**
When multiple filters are applied (status and search), issues matching ANY condition are returned. Search matches on title substring (case-insensitive). Status filter matches exact value. This disjunctive (OR) logic provides broader results to reduce false negatives.

**IMPLEMENTATION APPROACH**
Filtering is implemented at the database query level for efficiency. Disjunctive filtering uses SQL OR operators. Substring search uses ILIKE for case-insensitive matching. Filter parameters are optional; absence returns all issues.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-APP-002 (Issue Service) → CAS-MOD-APP-002 (Issue Service Module)
- CAS-IC-004 (Database Transaction Management) enables query optimization

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Broader result set reduces false negatives
- Substring search is forgiving of typos
- Simple query implementation

*Disadvantages*:
- May return more results than user intends
- No conjunctive (AND) filtering option
- Substring search can be slow on large datasets without indexing

*Alternatives Considered*:
1. Conjunctive (AND) Logic: All filters must match
2. Configurable Logic: User selects AND/OR behavior
3. Advanced Query: Full query language for complex filtering

**INTEGRATION PATTERNS**
- Filter API parameters are optional (status, search)
- Empty filters return all issues
- Search uses ILIKE for case-insensitive matching on title field
- Frontend displays active filter indicators
- Database indexes on title field optimize search performance

**TRACE**
- SRS: FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-APP-002
- CAS: CAS-IC-004

---

### 3.3 Comment Implementation Guidance

#### DC-COMMENT-001

**TITLE**
Comment Association Implementation

**DESCRIPTION**
A comment belongs to exactly one issue. When an issue is deleted, all associated comments are deleted (cascade). Comments are displayed in chronological order (oldest first). This association ensures data consistency and natural conversation flow.

**IMPLEMENTATION APPROACH**
Comment-issue relationship is implemented as a foreign key constraint with CASCADE deletion at the ORM level. Comment queries automatically filter by issue ID and order by creation timestamp. Cascade deletion prevents orphaned comments.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-DATA-001 (Data Models) → CAS-INT-DATA-001 (ORM Model Definition)
- CAS-IC-004 (Database Transaction Management) ensures cascade atomicity

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Clean data model without orphaned records
- Natural conversation flow through chronological ordering
- Automatic cascade prevents data inconsistency

*Disadvantages*:
- Comments lost if issue deleted (no soft delete)
- No comment recovery after issue deletion
- No reply-to structure for threaded conversations

*Alternatives Considered*:
1. Soft Delete: Comments preserved when issue deleted
2. Threaded Comments: Allow reply-to structure
3. Independent Comments: Comments can exist without issues

**INTEGRATION PATTERNS**
- Comment creation requires valid issue ID in request body
- Issue deletion cascades to comments via ORM relationship
- Comment query returns results ordered by created_at ASC
- Frontend displays comments in received order
- Comment count included in issue list response

**TRACE**
- SRS: FR-COMMENT-001, FR-COMMENT-002
- SDS: SDS-DES-DATA-001
- CAS: CAS-IC-004

---

#### DC-COMMENT-002

**TITLE**
Comment Visibility Implementation

**DESCRIPTION**
Any authenticated user can view comments on any issue. Comment visibility is not restricted based on user relationship to the issue or comment author. Authentication is required but authorization is not performed for comment viewing.

**IMPLEMENTATION APPROACH**
Comment retrieval endpoint requires valid session but does not check ownership. This promotes transparency and simplifies permission model. Comments are included in issue detail API response for efficient data loading.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-APP-001 (Authentication Service) → CAS-MOD-APP-001 (Authentication Service Module)
- CAS-DC-001 (Session-Based Authentication Design) applies authentication check

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Full transparency across team
- Simple permission model (authentication only)
- Reduced authorization check overhead

*Disadvantages*:
- No private comment capability
- No visibility restrictions for sensitive issues
- All authenticated users see all comments

*Alternatives Considered*:
1. Restricted Visibility: Only issue participants can view comments
2. Private Comments: Allow marking comments as private
3. Role-Based Visibility: Different visibility based on user role

**INTEGRATION PATTERNS**
- Comment retrieval requires authentication but no ownership check
- Frontend displays all comments for visible issues
- No conditional rendering based on user relationship
- Comments included in issue detail API response (embedded data)
- Comment creation endpoint also has open visibility

**TRACE**
- SRS: FR-COMMENT-002
- SDS: SDS-DES-APP-001
- CAS: CAS-DC-001

---

### 3.4 User Management Implementation Guidance

#### DC-USER-001

**TITLE**
User Management Service Implementation

**DESCRIPTION**
User management service provides centralized business logic for user profile operations, user administration, and account lifecycle management. The service enforces user-related business rules, coordinates profile updates, and manages user account status transitions.

**IMPLEMENTATION APPROACH**
User management service encapsulates all user-related business logic separate from authentication and authorization services. The service provides operations for profile viewing/editing, password changes, user listing/searching, and account administration. Service methods coordinate with authorization service for permission checks and data access layer for persistence.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-APP-005 (User Management Module Design) → CAS-MOD-APP-005 (User Management Service Module)
- SDS SDS-DES-APP-006 (Authorization Manager Design) → CAS-MOD-APP-006 (Authorization Service Module)
- CAS-IC-005 (User Management API Conventions) defines API patterns

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Clear separation between authentication, authorization, and user management
- Centralized business logic for user operations
- Consistent enforcement of user-related rules
- Single responsibility for user data operations

*Disadvantages*:
- Additional service layer increases architectural complexity
- Requires careful coordination with authorization service
- Potential for business logic duplication if not well-designed

*Alternatives Considered*:
1. Combined Auth/User Service: Single service for both (less separation)
2. Controller-Based Logic: Business logic in API controllers (less testable)
3. User-Centric Design: User object contains all logic (less modular)

**INTEGRATION PATTERNS**
- All user operations flow through user management service
- Profile updates require authorization check (self or admin)
- Password changes require current password verification
- Account status updates restricted to administrators
- User listing supports pagination and search parameters
- Service methods execute within database transaction boundaries
- Email uniqueness enforced at service and database levels

**TRACE**
- SRS: FR-USER-001 through FR-USER-007, NFR-SEC-004
- SDS: SDS-DES-APP-005, SDS-FLW-003, SDS-FLW-004, SDS-ERR-USER-001
- CAS: CAS-MOD-APP-005, CAS-IC-005

---

#### DC-USER-002

**TITLE**
User Profile Self-Service Implementation

**DESCRIPTION**
Users can view and edit their own profiles through self-service operations. Profile viewing requires authentication or admin privilege. Profile editing requires authentication and ownership (user can only edit own profile) or admin privilege. Username and email changes must preserve uniqueness constraints.

**IMPLEMENTATION APPROACH**
Self-service profile operations are implemented as service methods that combine authentication verification with authorization checks. Profile viewing is permitted for authenticated users viewing their own profile or administrators viewing any profile. Profile editing is permitted for users editing their own profile or administrators. Username and email changes trigger uniqueness validation before persistence.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-APP-005 (User Management Module Design) → CAS-MOD-APP-005 (User Management Service Module)
- SDS SDS-DES-APP-006 (Authorization Manager Design) → CAS-MOD-APP-006 (Authorization Service Module)
- CAS-INT-API-003 (User Management Authorization Contract) defines permission rules

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Empowers users to manage their own information
- Reduces administrative overhead
- Clear permission model for profile operations

*Disadvantages*:
- Users can make undesirable changes (username changes, etc.)
- Uniqueness validation adds complexity
- Email changes require confirmation flow

*Alternatives Considered*:
1. Read-Only Profiles: Only admins can edit profiles (more restrictive)
2. Approval Workflow: Profile changes require admin approval (more complex)
3. Limited Self-Service: Users can edit only some fields (less flexible)

**INTEGRATION PATTERNS**
- Profile GET endpoint requires authentication or admin role
- Profile PUT/PATCH endpoint requires ownership or admin role
- Username changes validated for uniqueness before persistence
- Email changes validated for uniqueness and confirmed via token
- Profile updates trigger cache invalidation for affected user data
- Frontend provides validation feedback before submission

**TRACE**
- SRS: FR-USER-001, FR-USER-004, FR-USER-005, NFR-SEC-004
- SDS: SDS-DES-APP-005, SDS-FLW-003, SDS-ERR-USER-001
- CAS: CAS-INT-API-003

---

#### DC-USER-003

**TITLE**
Password Change Implementation

**DESCRIPTION**
Password changes require current password verification to prevent unauthorized modifications. Password changes are restricted to account owners only (not even administrators can change user passwords directly). New passwords are hashed using bcrypt before storage. Password changes invalidate all existing sessions for security.

**IMPLEMENTATION APPROACH**
Password change operation validates current password before accepting new password. Current password verification uses the same hashing algorithm as authentication (bcrypt). New password is hashed immediately after validation. All existing sessions for the user are terminated after successful password change to prevent session hijacking.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-APP-005 (User Management Module Design) → CAS-MOD-APP-005 (User Management Service Module)
- SDS SDS-XCUT-SEC-001 (Security Cross-Cutting) → CAS-DC-002 (Password Hashing Requirement)
- CAS-IC-005 (User Management API Conventions) defines password change rules

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Prevents unauthorized password changes
- Session invalidation prevents post-change access
- Admins cannot change passwords (reduces abuse vector)

*Disadvantages*:
- Users who forget passwords must use reset flow
- Session invalidation forces re-login on all devices
- No admin override for locked accounts

*Alternatives Considered*:
1. Admin Password Reset: Admins can reset passwords (more flexible but less secure)
2. Keep Sessions Active: Allow existing sessions after password change (less secure)
3. No Current Password: Allow password changes without verification (less secure)

**INTEGRATION PATTERNS**
- Password change endpoint requires ownership authentication
- Current password verified before processing change
- New password hashed using bcrypt with automatic salt
- All user sessions terminated after successful password change
- Frontend forces re-login after password change completion
- Password strength validation applied to new password

**TRACE**
- SRS: FR-USER-005, BR-USER-003, NFR-SEC-001, NFR-SEC-004
- SDS: SDS-DES-APP-005, SDS-FLW-003, SDS-ERR-USER-001
- CAS: CAS-DC-002, CAS-IC-005

---

#### DC-USER-004

**TITLE**
Account Status Validation Implementation

**DESCRIPTION**
Account status (active/inactive) is validated independently of session validity on all protected operations. Inactive accounts cannot access resources regardless of session validity. Account status changes to inactive terminate all existing sessions. This ensures that account deactivation immediately revokes access.

**IMPLEMENTATION APPROACH**
Account status validation occurs in the authorization service, independently from authentication session checks. Protected operations validate both session validity (authentication) and account status (authorization). Status change to inactive triggers immediate session termination for all user sessions. Status validation cannot be bypassed by valid session tokens.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-APP-006 (Authorization Manager Design) → CAS-MOD-APP-006 (Authorization Service Module)
- CAS-DC-006 (Authorization/Authentication Separation) defines independence requirement
- CAS-TC-007 (Account Status Validation) defines validation constraints

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Immediate access revocation on account deactivation
- Clear security boundary independent of session state
- Prevents inactive accounts from accessing resources

*Disadvantages*:
- Additional database query on every protected request
- Cannot be bypassed for convenience
- Requires careful synchronization of status state

*Alternatives Considered*:
1. Session-Dependent Status: Status only checked on session creation (less secure)
2. Cache Status: Cache status to reduce database load (potential staleness)
3. Admin Override: Allow admins to bypass status checks (security risk)

**INTEGRATION PATTERNS**
- Authorization service validates account status on every protected request
- Inactive status returns 403 Forbidden (not 401 Unauthorized)
- Account deactivation cascades to terminate all user sessions
- Status changes trigger immediate cache invalidation
- Frontend redirects inactive users to account suspended page

**TRACE**
- SRS: FR-AUTH-003, FR-USER-006, BR-AUTH-003
- SDS: SDS-DES-APP-004, SDS-DES-APP-006, SDS-ERR-AUTH-001
- CAS: CAS-DC-006, CAS-TC-007

---

#### DC-USER-005

**TITLE**
User Administration Implementation

**DESCRIPTION**
Administrative user operations include viewing all users, searching users, deactivating/reactivating accounts, and deleting users. Administrative operations require admin role verification. User deletion supports soft delete to preserve data integrity and hard delete for complete removal.

**IMPLEMENTATION APPROACH**
Administrative operations are implemented as dedicated service methods with admin role verification. User listing and searching support pagination for large datasets. Account status changes (activate/deactivate) trigger session termination. User deletion supports soft delete (marks user as deleted, preserves data) and hard delete (removes user and cascades to related data).

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-APP-005 (User Management Module Design) → CAS-MOD-APP-005 (User Management Service Module)
- SDS SDS-DES-APP-006 (Authorization Manager Design) → CAS-MOD-APP-006 (Authorization Service Module)
- SDS-FLW-004 (User Account Deletion Flow) → deletion operation patterns

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Centralized administrative operations
- Consistent permission checks for admin functions
- Data preservation through soft delete option

*Disadvantages*:
- Requires role-based access control implementation
- Admin operations need careful audit logging
- Hard delete cascades can remove significant data

*Alternatives Considered*:
1. Controller-Based Admin: Admin logic in API controllers (less testable)
2. Direct Database: Admin operations bypass service layer (less secure)
3. Super User: Single superuser instead of role-based (less scalable)

**INTEGRATION PATTERNS**
- All admin operations require admin role verification
- User listing supports pagination (page, page_size parameters)
- User search supports username and email filtering
- Account deactivation terminates all user sessions
- User deletion requires explicit confirmation
- Soft delete preserves user data with deleted flag
- Hard delete cascades to sessions, issues, and comments
- Admin operations logged for audit trail

**TRACE**
- SRS: FR-USER-006, FR-USER-007, NFR-SEC-003, NFR-SEC-004
- SDS: SDS-DES-APP-005, SDS-FLW-004, SDS-ERR-USER-001
- CAS: CAS-MOD-APP-005, CAS-IC-005, CAS-INT-API-003

---

### 3.5 State Management Implementation Guidance

#### DC-STATE-001

**TITLE**
Frontend State Caching Implementation

**DESCRIPTION**
Frontend maintains cached copies of issue lists and issue details. Cache is synchronized with backend on user actions and periodic refresh. Cache is invalidated on mutation operations to ensure consistency with authoritative backend state.

**IMPLEMENTATION APPROACH**
State management uses React Context with useReducer for predictable updates. Cache is stored as plain JavaScript objects. Mutations (create/update/delete) update local cache optimistically and re-sync with backend. Periodic refresh ensures consistency across multiple browser tabs.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-PRES-004 (State Management) → CAS-MOD-PRES-002 (State Management Module)
- CAS-DC-005 (Reducer Pattern for State Updates) defines the update mechanism

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Faster UI response for cached data
- Reduced server load through caching
- Offline capability for cached data

*Disadvantages*:
- Potential cache inconsistency
- Complexity of cache invalidation logic
- Memory usage for large cached datasets

*Alternatives Considered*:
1. No Caching: Always fetch from backend (simpler but slower)
2. Optimistic Updates: Assume success, rollback on failure
3. Real-Time Sync: WebSocket-based state synchronization

**INTEGRATION PATTERNS**
- Frontend state initialized from backend on app load
- Mutations (create/update/delete) update local cache immediately
- List views filter cached data client-side
- Refresh action re-syncs with backend
- Cache invalidation occurs on mutation operations

**TRACE**
- SRS: FR-ISSUE-005, FR-ISSUE-006, FR-ISSUE-007
- SDS: SDS-DES-PRES-004
- CAS: CAS-DC-005

---

#### DC-STATE-002

**TITLE**
Authentication State Implementation

**DESCRIPTION**
Frontend maintains authentication state (isAuthenticated, user). Protected routes are inaccessible when not authenticated. Unauthenticated routes are inaccessible when authenticated. This provides clear UX flow and prevents unauthorized access.

**IMPLEMENTATION APPROACH**
Authentication state stored in React Context with localStorage persistence. Route guards check authentication state before rendering protected components. Auth state changes trigger route re-evaluation and automatic redirects.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-PRES-004 (Authentication Component) → CAS-MOD-PRES-001 (Issue Management Module)
- CAS-AC-003 (Stateless Backend Design) enables frontend-only auth routing

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Clear separation of public/protected UI
- Single source of truth for auth state
- Persistent auth across page reloads

*Disadvantages*:
- Frontend-only enforcement (backend validates too)
- Requires redirect on auth state change
- localStorage vulnerable to XSS (mitigated by httpOnly cookies)

*Alternatives Considered*:
1. Component-Level Guards: Check auth within each component
2. Backend-Only Routing: All routes accessible, backend rejects
3. Mixed Mode: Some routes have conditional visibility

**INTEGRATION PATTERNS**
- Protected routes redirect to login if not authenticated
- Login/register routes redirect to home if authenticated
- Auth state persisted across page reloads via localStorage
- Auth state changes trigger route re-evaluation
- Session validation occurs on each protected API request

**TRACE**
- SRS: FR-AUTH-003, FR-AUTH-004
- SDS: SDS-DES-PRES-004
- CAS: CAS-AC-003

---

### 3.6 Data Integrity Implementation Guidance

#### DC-DATA-001

**TITLE**
Transaction Boundary Implementation

**DESCRIPTION**
Each service method that modifies data executes within a database transaction. Successful operations commit; failed operations rollback. Transaction scope is limited to the service method to ensure atomicity of multi-step operations.

**IMPLEMENTATION APPROACH**
Database transactions managed via SQLAlchemy session. Each service method accepts a database session parameter. Transaction begins on session creation. Successful operations commit explicitly; exceptions trigger automatic rollback. Service layer defines transaction boundaries.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-APP-001, SDS-DES-APP-002, SDS-DES-APP-003 (Service Layer) → CAS-MOD-APP-001 through CAS-MOD-APP-003 (Service Modules)
- CAS-IC-004 (Database Transaction Management) defines the transaction pattern

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Atomic operations prevent data corruption
- Clear transaction scope at service layer
- Automatic rollback on exceptions

*Disadvantages*:
- Longer transaction duration for complex operations
- Database connection held during execution
- Potential for deadlocks in concurrent operations

*Alternatives Considered*:
1. Request-Level Transactions: Single transaction for entire HTTP request
2. Manual Transactions: Explicit transaction control in API routes
3. Saga Pattern: Distributed transactions for multi-service operations

**INTEGRATION PATTERNS**
- Service methods accept database session as dependency injection parameter
- Database commit occurs after successful operation completion
- Database rollback occurs on exception (automatic)
- No partial updates are persisted (all-or-nothing)
- API layer creates session per request

**TRACE**
- SRS: NFR-REL-002
- SDS: SDS-DES-APP-001, SDS-DES-APP-002, SDS-DES-APP-003, SDS-ERR-DATA-001
- CAS: CAS-IC-004

---

#### DC-DATA-002

**TITLE**
Cascade Deletion Implementation

**DESCRIPTION**
When an entity is deleted, related entities are automatically deleted. Comments cascade on issue deletion. Sessions cascade on user deletion. Cascades are defined at the ORM relationship level to ensure referential integrity and prevent orphaned records.

**IMPLEMENTATION APPROACH**
Cascade behavior defined in SQLAlchemy relationship definitions using cascade="all, delete-orphan". Database-level foreign key constraints with ON DELETE CASCADE provide additional safety. Application explicitly accounts for cascading data in delete operations.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-DATA-001 (Data Models) → CAS-INT-DATA-001 (ORM Model Definition)
- CAS-IC-004 (Database Transaction Management) ensures cascade atomicity

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- No orphaned records
- Declarative cascade definition at model level
- Database-level cascades ensure consistency

*Disadvantages*:
- Data loss if deletion is unintended
- No soft delete option
- Cascading deletes can be slow for deep hierarchies

*Alternatives Considered*:
1. Restrict Deletion: Prevent deletion if related entities exist
2. Nullify References: Set foreign keys to NULL on deletion
3. Soft Delete: Mark records as deleted without removing

**INTEGRATION PATTERNS**
- ORM relationships define cascade behavior
- Delete operations must account for cascading data
- Frontend should confirm deletion actions with user
- No recovery of cascaded data after deletion
- Cascade operations occur within transaction boundary

**TRACE**
- SRS: FR-ISSUE-004, NFR-REL-002
- SDS: SDS-DES-DATA-001
- CAS: CAS-IC-004

---

### 3.7 Error Handling Implementation Guidance

#### DC-ERROR-001

**TITLE**
Error Response Implementation

**DESCRIPTION**
All error responses follow a consistent structure with error code, human-readable message, and optional details. HTTP status codes indicate error category. Error messages are sanitized for client consumption to prevent information leakage.

**IMPLEMENTATION APPROACH**
Error handling uses FastAPI exception handlers. Standardized error structure defined in response schema. HTTP status codes map to error categories (400: client error, 401: auth, 403: forbidden, 404: not found, 500: server error). Error messages sanitized to exclude internal details.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-ERR-APP-001 (Backend Error Handling) → CAS-DC-003 (Exception-Based Error Handling)
- SDS SDS-INT-API-001 (API Interface) → CAS-INT-API-001 (Standardized Response Format)

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Predictable error handling for frontend
- Security through sanitization
- Clear error categorization via HTTP codes

*Disadvantages*:
- Generic messages may obscure root cause
- Error codes must be documented
- Sanitization can hinder debugging

*Alternatives Considered*:
1. Per-Endpoint Error Format: Custom error structure per endpoint
2. Detailed Errors: Include stack traces (development only)
3. Status Only: Only HTTP code, no structured response

**INTEGRATION PATTERNS**
- Frontend can parse errors generically
- Error codes map to user-facing messages
- Validation errors include field-level details
- 401 errors trigger automatic redirect to login
- 500 errors logged server-side but return generic message

**TRACE**
- SRS: NFR-USB-001, NFR-REL-001
- SDS: SDS-ERR-APP-001, SDS-INT-API-001
- CAS: CAS-DC-003, CAS-INT-API-001

---

#### DC-ERROR-002

**TITLE**
Validation Error Implementation

**DESCRIPTION**
Input validation errors specify which fields failed validation and why. Multiple validation errors are returned together. Validation occurs before business logic execution. This provides clear user feedback and allows batch correction.

**IMPLEMENTATION APPROACH**
Validation performed using Pydantic schemas. Schema definitions define validation rules. Multiple validation errors collected and returned as array. Validation occurs before service layer invocation. Field-specific error messages guide correction.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-XCUT-VAL-001 (Input Validation) → CAS-DC-004 (Schema-Based Validation)
- CAS-INT-API-002 (Request Schema Definition) enables validation

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Precise error location for user feedback
- Batch error correction (all errors returned together)
- Declarative validation rules

*Disadvantages*:
- More complex error structure
- Requires schema definitions for all inputs
- Validation logic separate from business logic

*Alternatives Considered*:
1. Generic Validation Error: Single message for all validation failures
2. First-Error-Only: Return only first validation error encountered
3. Deferred Validation: Validate during business logic execution

**INTEGRATION PATTERNS**
- Frontend displays errors inline with form fields
- Multiple errors displayed simultaneously
- Schema definitions define validation rules
- Validation errors have 400 status code
- Field names in error response match API schema

**TRACE**
- SRS: BR-ISSUE-001, BR-ISSUE-002, BR-ISSUE-003, BR-AUTH-001, BR-AUTH-002, UI-ISSUE-001
- SDS: SDS-XCUT-VAL-001
- CAS: CAS-DC-004

---

#### DC-ERROR-003

**TITLE**
Session Expiry Implementation

**DESCRIPTION**
Requests with expired sessions return 401 Unauthorized. Frontend responds to 401 by clearing local auth state and redirecting to login. User must re-authenticate to continue. This enforces security boundaries while providing clear UX flow.

**IMPLEMENTATION APPROACH**
Session expiration checked on each request. Expired sessions trigger 401 response. Frontend axios interceptor catches 401 responses. Interceptor clears auth state and redirects to login. User must provide credentials again.

**DESIGN-TO-ARCHITECTURE MAPPING**
- SDS SDS-DES-APP-001 (Authentication Service) → CAS-MOD-APP-001 (Authentication Service Module)
- SDS SDS-ERR-PRES-001 (Frontend Error Handling) → CAS-IC-003 (Axios Client Configuration)

**TECHNICAL CONSIDERATIONS**
*Advantages*:
- Security through expiry enforcement
- Clear user action required (re-authenticate)
- Automatic cleanup of stale sessions

*Disadvantages*:
- Interruption of user workflow
- Potential data loss in unsaved forms
- User frustration with frequent re-authentication

*Alternatives Considered*:
1. Silent Refresh: Auto-refresh session before expiry
2. Graceful Extension: Extend session on user activity
3. Background Reauth: Re-authenticate without user interaction

**INTEGRATION PATTERNS**
- 401 responses trigger logout flow
- Frontend clears auth state on 401
- Unsaved form data may be lost
- User must re-enter credentials
- Session duration configurable via application settings

**TRACE**
- SRS: FR-AUTH-003, FR-AUTH-004, NFR-SEC-002
- SDS: SDS-DES-APP-001, SDS-ERR-PRES-001
- CAS: CAS-IC-003

---

**END OF CIS DOCUMENT**

---
