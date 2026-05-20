---
id: s02-sds
document: Software Design Specification (SDS)
version: 1.0
status: Draft
author: Spark Tsai
created: 2026-05-17
updated: 2026-05-17
srs_version: 1.0
srs_id: s01-srs
---

# Software Design Specification (SDS)

---

## Change History

| Version | Date       | Author     | Description                  |
| ------- | ---------- | ---------- | ---------------------------- |
| 1.0     | 2026-05-17 | Spark Tsai | Initial SDS for Issue System |

---

## 1. Introduction

### 1.1 Purpose

This Software Design Specification (SDS) document describes the system architecture, design components, interfaces, and implementation strategy for the Issue Management System. It serves as the blueprint for implementation, ensuring all design decisions are traceable to the requirements defined in the SRS (s01-srs).

### 1.2 Scope

The SDS covers:
- System architecture overview
- Frontend and backend component design
- Database schema design
- API interface specifications
- Cross-cutting concerns (security, logging, validation)
- Error handling strategy
- Deployment and operations

### 1.3 References

| Document               | Location                           |
| ---------------------- | ---------------------------------- |
| SRS v1.0               | specs/srs.md                       |
| Project Initialization | docs/01-init.md                    |
| Configuration          | skills/contract-coding/config.yaml |

---

## 2. System Overview

### 2.1 Architecture Overview

#### SDS-OVW-001: System Architecture Overview

**DESCRIPTION**
The Issue Management System follows a separated frontend/backend architecture with clear layer separation.

**ARCHITECTURE DIAGRAM**
```
┌─────────────────────────────────────────────────────────┐
│                     Browser Client                      │
└────────────────────────┬────────────────────────────────┘
                         │ HTTPS
                         ▼
┌─────────────────────────────────────────────────────────┐
│                   Frontend Layer                        │
│  ┌───────────────────────────────────────────────────┐  │
│  │           React.js SPA (TypeScript)               │  │
│  │  ┌─────────┐ ┌──────────┐ ┌─────────┐ ┌────────┐  │  │
│  │  │  Views  │ │Components│ │ Services│ │ State  │  │  │
│  │  └─────────┘ └──────────┘ └─────────┘ └────────┘  │  │
│  └───────────────────────────────────────────────────┘  │
│  Vite + Tailwind CSS                                    │
└────────────────────────┬────────────────────────────────┘
                         │ REST API (JSON)
                         │ CORS-enabled
                         ▼
┌─────────────────────────────────────────────────────────┐
│                   Backend Layer                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │         FastAPI Application (Python)              │  │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────────────────┐  │  │
│  │  │   API   │ │ Services│ │    Auth Middleware  │  │  │
│  │  │ Routes  │ │ Layer   │ │                     │  │  │
│  │  └─────────┘ └─────────┘ └─────────────────────┘  │  │
│  │  ┌─────────────────────────────────────────────┐  │  │
│  │  │         Data Access Layer (SQLAlchemy)      │  │  │
│  │  └─────────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────┘
                         │ SQL
                         ▼
┌─────────────────────────────────────────────────────────┐
│                   SQLite Database                       │
│  (users, issues, comments, sessions)                    │
└─────────────────────────────────────────────────────────┘
```

**TRACEABILITY**
- Satisfies: FR-ISSUE-001 to FR-ISSUE-007, FR-AUTH-001 to FR-AUTH-004, FR-COMMENT-001 to FR-COMMENT-002
- Satisfies: NFR-PORT-001 (Independent Deployment)
- Satisfies: NFR-MAINT-001 (Code Organization)

---

#### SDS-OVW-002: Technology Stack Selection

**FRONTEND STACK**

| Technology   | Version | Purpose                 |
| ------------ | ------- | ----------------------- |
| React.js     | 18.x    | UI Framework            |
| TypeScript   | 5.x     | Type Safety             |
| Tailwind CSS | 3.x     | Styling                 |
| Vite         | 5.x     | Build Tool / Dev Server |

**TRACEABILITY**
- Satisfies: SRS Section 2.1 (Product Perspective)
- Satisfies: NFR-USB-001, NFR-USB-002 (Usability)

**BACKEND STACK**

| Technology | Version | Purpose                |
| ---------- | ------- | ---------------------- |
| Python     | 3.8+    | Runtime                |
| FastAPI    | 0.100+  | Web Framework          |
| SQLAlchemy | 2.x     | ORM                    |
| SQLite     | 3.x     | Database (development) |

**TRACEABILITY**
- Satisfies: SRS Section 2.1 (Product Perspective)
- Satisfies: NFR-PERF-001 (API Response Time)

---

#### SDS-OVW-003: Deployment Architecture

**DEPLOYMENT MODEL**

```
Development:
┌─────────────────────────────────────────┐
│  Frontend: http://localhost:5173        │
│  (Vite Dev Server with HMR)             │
├─────────────────────────────────────────┤
│  Backend:  http://localhost:8000        │
│  (FastAPI with auto-reload)             │
├─────────────────────────────────────────┤
│  Database: ./data/issue_system.db       │
│  (SQLite file)                          │
└─────────────────────────────────────────┘

Production (independent deployment):
┌──────────────────────┐      ┌──────────────────────┐
│  Frontend Server     │      │  Backend Server      │
│  (Static Files)      │      │  (Python Application)│
│  Port: 80/443        │◄────►│  Port: 8000          │
│                      │ API  │                      │
└──────────────────────┘      └──────────┬───────────┘
                                         │
                                    ┌────▼────┐
                                    │ SQLite  │
                                    │ Database│
                                    └─────────┘
```

**TRACEABILITY**
- Satisfies: NFR-PORT-001 (Independent Deployment)
- Satisfies: SRS Section 2.5 (Design and Implementation Constraints)

---

## 3. Design Components

### 3.1 Frontend Components

#### SDS-DES-FE-001: Frontend Application Structure

**DIRECTORY STRUCTURE**
```
src/frontend/
├── main.tsx                 # Application entry point
├── App.tsx                  # Root component
├── index.html               # HTML template
├── vite.config.ts           # Vite configuration
├── tsconfig.json            # TypeScript configuration
├── tailwind.config.js       # Tailwind configuration
│
├── assets/                  # Static assets
│   └── styles/
│       └── global.css       # Global styles
│
├── components/              # Reusable UI components
│   ├── common/              # Common components
│   │   ├── Button.tsx
│   │   ├── Input.tsx
│   │   ├── Select.tsx
│   │   └── Modal.tsx
│   ├── auth/                # Auth-related components
│   │   ├── LoginForm.tsx
│   │   └── RegisterForm.tsx
│   └── issues/              # Issue-related components
│       ├── IssueList.tsx
│       ├── IssueCard.tsx
│       ├── IssueDetail.tsx
│       ├── IssueForm.tsx
│       └── CommentList.tsx
│
├── views/                   # Page-level components
│   ├── LoginPage.tsx
│   ├── RegisterPage.tsx
│   ├── IssueListPage.tsx
│   └── IssueDetailPage.tsx
│
├── services/                # API service layer
│   ├── api.ts               # API client configuration
│   ├── auth.service.ts      # Authentication API calls
│   ├── issue.service.ts     # Issue API calls
│   └── comment.service.ts   # Comment API calls
│
├── hooks/                   # Custom React hooks
│   ├── useAuth.ts           # Authentication state hook
│   ├── useIssues.ts         # Issue data hook
│   └── useComments.ts       # Comment data hook
│
├── store/                   # State management
│   ├── index.ts             # Store configuration
│   ├── authSlice.ts         # Auth state slice
│   └── issueSlice.ts        # Issue state slice
│
└── types/                   # TypeScript type definitions
    ├── auth.types.ts
    ├── issue.types.ts
    └── comment.types.ts
```

**TRACEABILITY**
- Satisfies: NFR-MAINT-001 (Code Organization)
- Supports: FR-ISSUE-001 to FR-ISSUE-007, FR-AUTH-001 to FR-AUTH-004, FR-COMMENT-001 to FR-COMMENT-002

---

#### SDS-DES-FE-002: Component Architecture

**COMPONENT HIERARCHY**

```
App (Root)
├── AuthProvider (Context)
│   ├── Routes
│   │   ├── PublicRoute
│   │   │   ├── LoginPage
│   │   │   └── RegisterPage
│   │   └── ProtectedRoute
│   │       ├── IssueListPage
│   │       │   ├── IssueList
│   │       │   │   └── IssueCard (repeated)
│   │       │   ├── FilterBar
│   │       │   └── SearchBar
│   │       └── IssueDetailPage
│   │           ├── IssueDetail
│   │           │   ├── IssueHeader
│   │           │   ├── IssueMeta
│   │           │   └── IssueActions
│   │           └── CommentList
│   │               └── CommentItem (repeated)
│   └── ToastContainer
└── ApiProvider (Context)
```

**COMPONENT DESIGN PRINCIPLES**
1. **Single Responsibility**: Each component has one clear purpose
2. **Composition over Inheritance**: Components compose smaller components
3. **Props Interface**: Explicit TypeScript interfaces for props
4. **Controlled Components**: Form state managed by parent

**TRACEABILITY**
- Satisfies: NFR-MAINT-001 (Code Organization)
- Supports: UI-ISSUE-001, UI-ISSUE-002, UI-AUTH-001, UI-AUTH-002

---

#### SDS-DES-FE-003: State Management Design

**STATE MANAGEMENT APPROACH**

Using React Context API with useReducer for global state:

```typescript
// Auth State Structure
interface AuthState {
  isAuthenticated: boolean;
  user: User | null;
  sessionLoading: boolean;
}

// Issue State Structure
interface IssueState {
  issues: Issue[];
  selectedIssue: Issue | null;
  loading: boolean;
  error: string | null;
  filters: {
    status: string;
    search: string;
  };
}
```

**STATE FLOW**

```
User Action
    │
    ▼
Component Event Handler
    │
    ▼
Action Dispatch (useAuth/useIssues hook)
    │
    ▼
Reducer Processing
    │
    ▼
State Update
    │
    ▼
Component Re-render
```

**TRACEABILITY**
- Satisfies: NFR-MAINT-001 (Code Organization)
- Supports: FR-AUTH-003 (Session Validation), FR-ISSUE-006 (Filter Issues), FR-ISSUE-007 (Search Issues)

---

#### SDS-DES-FE-004: Routing Design

**ROUTE CONFIGURATION**

```typescript
const routes = [
  {
    path: '/login',
    component: LoginPage,
    public: true,
  },
  {
    path: '/register',
    component: RegisterPage,
    public: true,
  },
  {
    path: '/',
    component: IssueListPage,
    protected: true,
  },
  {
    path: '/issues/:id',
    component: IssueDetailPage,
    protected: true,
  },
  {
    path: '*',
    component: NotFoundPage,
    redirect: '/',
  },
];
```

**ROUTE GUARD STRATEGY**

```typescript
// Protected Route Component
const ProtectedRoute: React.FC<{ children: ReactNode }> = ({ children }) => {
  const { isAuthenticated } = useAuth();
  const location = useLocation();

  if (!isAuthenticated) {
    return <Navigate to="/login" state={{ from: location }} replace />;
  }

  return <>{children}</>;
};
```

**TRACEABILITY**
- Satisfies: FR-AUTH-003 (Session Validation)
- Satisfies: NFR-SEC-003 (Authorization Enforcement)

---

### 3.2 Backend Components

#### SDS-DES-BE-001: Backend Application Structure

**DIRECTORY STRUCTURE**
```
src/backend/
├── main.py                  # Application entry point
├── pyproject.toml           # Project configuration
├── requirements.txt         # Python dependencies
│
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application factory
│   ├── config.py            # Configuration management
│   │
│   ├── api/                 # API routes
│   │   ├── __init__.py
│   │   ├── dependencies.py  # Common dependencies (auth, db)
│   │   ├── auth.py          # Auth endpoints
│   │   ├── issues.py        # Issue endpoints
│   │   └── comments.py      # Comment endpoints
│   │
│   ├── core/                # Core functionality
│   │   ├── __init__.py
│   │   ├── security.py      # Password hashing, JWT
│   │   ├── session.py       # Session management
│   │   └── exceptions.py    # Custom exceptions
│   │
│   ├── models/              # SQLAlchemy models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── issue.py
│   │   ├── comment.py
│   │   └── session.py
│   │
│   ├── schemas/             # Pydantic schemas
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── issue.py
│   │   ├── comment.py
│   │   └── auth.py
│   │
│   ├── services/            # Business logic
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── issue_service.py
│   │   └── comment_service.py
│   │
│   └── db/
│       ├── __init__.py
│       ├── base.py          # Base model and session
│       └── session.py       # Database session management
│
├── tests/                   # Test directory
│   ├── unit/
│   ├── integration/
│   └── e2e/
│
└── data/                    # Data directory
    └── issue_system.db      # SQLite database file
```

**TRACEABILITY**
- Satisfies: NFR-MAINT-001 (Code Organization)
- Supports: All FRs

---

#### SDS-DES-BE-002: API Layer Design

**API ROUTE STRUCTURE**

```python
# API Router Configuration
from fastapi import APIRouter

api_router = APIRouter()

# Auth Routes (API-AUTH-001)
api_router.include_router(auth_router, prefix="/auth", tags=["Authentication"])

# Issue Routes (API-ISSUE-001)
api_router.include_router(issue_router, prefix="/issues", tags=["Issues"])

# Comment Routes (API-COMMENT-001)
api_router.include_router(comment_router, prefix="/issues/{issue_id}/comments", tags=["Comments"])
```

**ENDPOINT STRUCTURE**

```python
# Example: Issue Endpoints
@router.get("/", response_model=List[IssueResponse])
async def list_issues(
    status: Optional[str] = None,
    search: Optional[str] = None,
    skip: int = 0,
    limit: int = 20,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """GET /api/issues - List all issues with optional filtering"""
    return issue_service.list_issues(db, status, search, skip, limit)

@router.post("/", response_model=IssueResponse, status_code=201)
async def create_issue(
    issue_data: IssueCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """POST /api/issues - Create a new issue"""
    return issue_service.create_issue(db, issue_data, current_user.id)
```

**TRACEABILITY**
- Satisfies: API-AUTH-001, API-ISSUE-001, API-COMMENT-001
- Supports: FR-ISSUE-001 to FR-ISSUE-007, FR-COMMENT-001, FR-COMMENT-002

---

#### SDS-DES-BE-003: Service Layer Design

**SERVICE LAYER PATTERN**

```python
# Base Service Class
class BaseService(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    def __init__(self, model: Type[ModelType]):
        self.model = model

    def get(self, db: Session, id: int) -> Optional[ModelType]:
        return db.query(self.model).filter(self.model.id == id).first()

    def list(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> List[ModelType]:
        return db.query(self.model).offset(skip).limit(limit).all()

    def create(
        self, db: Session, obj_in: CreateSchemaType
    ) -> ModelType:
        obj_data = obj_in.dict()
        db_obj = self.model(**obj_data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

# Issue Service
class IssueService(BaseService[Issue, IssueCreate, IssueUpdate]):
    def list_issues(
        self,
        db: Session,
        status: Optional[str] = None,
        search: Optional[str] = None,
        skip: int = 0,
        limit: int = 20,
    ) -> List[Issue]:
        query = db.query(Issue)

        if status:
            query = query.filter(Issue.status == status)

        if search:
            query = query.filter(Issue.title.ilike(f"%{search}%"))

        return query.offset(skip).limit(limit).all()

    def create_issue(
        self, db: Session, issue_in: IssueCreate, reporter_id: int
    ) -> Issue:
        issue_data = issue_in.dict()
        issue_data["reporter_id"] = reporter_id
        return self.create(db, IssueCreate(**issue_data))
```

**TRACEABILITY**
- Satisfies: NFR-MAINT-001 (Code Organization)
- Supports: FR-ISSUE-006 (Filter Issues), FR-ISSUE-007 (Search Issues)

---

#### SDS-DES-BE-004: Data Access Layer Design

**DATABASE SESSION MANAGEMENT**

```python
# Database dependency
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
```

**TRANSACTION MANAGEMENT**

```python
# Service-level transaction wrapper
def with_transaction(db: Session, func: Callable) -> Any:
    """Execute function within database transaction"""
    try:
        result = func(db)
        db.commit()
        return result
    except Exception as e:
        db.rollback()
        raise
```

**TRACEABILITY**
- Satisfies: NFR-REL-002 (Data Integrity)
- Satisfies: NFR-PERF-001 (API Response Time)

---

#### SDS-DES-BE-005: Authentication Module Design

**AUTHENTICATION FLOW**

```
┌──────────────┐
│ Login Request│
│  (username,  │
│   password)  │
└──────┬───────┘
       │
       ▼
┌───────────────────────────────────┐
│  1. Validate user exists          │
│  2. Verify password hash          │
│  3. Create session record         │
│  4. Generate session token        │
└────────┬──────────────────────────┘
         │
         ▼
┌───────────────────────────────────┐
│  5. Set HttpOnly session cookie   │
│  6. Return user info              │
└───────────────────────────────────┘
```

**SESSION MANAGEMENT**

```python
# Session model
class Session(Base):
    __tablename__ = "sessions"

    id: int = Column(Integer, primary_key=True)
    token: str = Column(String(255), unique=True, nullable=False, index=True)
    user_id: int = Column(Integer, ForeignKey("users.id"), nullable=False)
    expires_at: datetime = Column(DateTime, nullable=False)
    created_at: datetime = Column(DateTime, default=datetime.utcnow)

# Session validation
def get_current_user(
    db: Session = Depends(get_db),
    session_cookie: str = Cookie(None, alias="session")
) -> User:
    if not session_cookie:
        raise UnauthorizedException("Not authenticated")

    session = db.query(Session).filter(
        Session.token == session_cookie,
        Session.expires_at > datetime.utcnow()
    ).first()

    if not session:
        raise UnauthorizedException("Invalid or expired session")

    return session.user
```

**TRACEABILITY**
- Satisfies: FR-AUTH-001, FR-AUTH-002, FR-AUTH-003, FR-AUTH-004
- Satisfies: NFR-SEC-001 (Password Storage), NFR-SEC-002 (Session Management)
- Satisfies: BR-AUTH-001, BR-AUTH-002

---

### 3.3 Database Design

#### SDS-DES-DB-001: Database Schema Design

**ENTITY RELATIONSHIP DIAGRAM**

```
┌─────────────────┐
│     User        │
├─────────────────┤
│ id (PK)         │───┐
│ username        │   │
│ password_hash   │   │
│ created_at      │   │
└─────────────────┘   │
                      │
                      │ 1:N
                      │
      ┌───────────────┼──────────────────┐
      │               │                  │
      │ N:1           │ N:1              │ 1:N
      │               │                  │
┌─────▼─────────┐ ┌───▼──────────┐ ┌───▼──────────┐
│     Issue     │ │    Session   │ │   Comment    │
├───────────────┤ ├──────────────┤ ├──────────────┤
│ id (PK)       │ │ id (PK)      │ │ id (PK)      │
│ title         │ │ token        │ │ issue_id (FK)│
│ description   │ │ user_id (FK) │ │ author_id(FK)│
│ status        │ │ expires_at   │ │ content      │
│ priority      │ │ created_at   │ │ created_at   │
│ assignee_id   │ └──────────────┘ └──────────────┘
│ reporter_id   │
│ created_at    │
│ updated_at    │
└───────────────┘
```

**TABLE DEFINITIONS**

```sql
-- Users Table (DATA-USER-001)
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Issues Table (DATA-ISSUE-001)
CREATE TABLE issues (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status VARCHAR(20) DEFAULT 'Open' CHECK(status IN ('Open', 'In Progress', 'Done')),
    priority VARCHAR(10) DEFAULT 'Medium' CHECK(priority IN ('Low', 'Medium', 'High')),
    assignee_id INTEGER REFERENCES users(id),
    reporter_id INTEGER NOT NULL REFERENCES users(id),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Comments Table (DATA-COMMENT-001)
CREATE TABLE comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    issue_id INTEGER NOT NULL REFERENCES issues(id) ON DELETE CASCADE,
    author_id INTEGER NOT NULL REFERENCES users(id),
    content TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Sessions Table
CREATE TABLE sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    token VARCHAR(255) UNIQUE NOT NULL,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    expires_at DATETIME NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

**TRACEABILITY**
- Satisfies: DATA-ISSUE-001, DATA-USER-001, DATA-COMMENT-001
- Satisfies: NFR-REL-002 (Data Integrity)
- Supports: All FRs requiring data persistence

---

#### SDS-DES-DB-002: Index Strategy

**INDEX DEFINITIONS**

```sql
-- Performance indexes
CREATE INDEX idx_issues_status ON issues(status);
CREATE INDEX idx_issues_reporter ON issues(reporter_id);
CREATE INDEX idx_issues_assignee ON issues(assignee_id);
CREATE INDEX idx_issues_created_at ON issues(created_at DESC);
CREATE INDEX idx_comments_issue_id ON comments(issue_id);
CREATE INDEX idx_sessions_token ON sessions(token);
CREATE INDEX idx_sessions_user_id ON sessions(user_id);
```

**TRACEABILITY**
- Satisfies: NFR-PERF-001 (API Response Time)
- Supports: FR-ISSUE-006 (Filter Issues), FR-ISSUE-007 (Search Issues)

---

## 4. Interface Specifications

### 4.1 API Interfaces

#### SDS-INT-API-001: RESTful API Contract

**AUTHENTICATION ENDPOINTS** (API-AUTH-001)

| Method | Endpoint           | Auth | Request Body         | Response          |
| ------ | ------------------ | ---- | -------------------- | ----------------- |
| POST   | /api/auth/register | No   | {username, password} | User              |
| POST   | /api/auth/login    | No   | {username, password} | User + Set-Cookie |
| POST   | /api/auth/logout   | Yes  | -                    | {message}         |
| GET    | /api/auth/me       | Yes  | -                    | User              |

**ISSUE ENDPOINTS** (API-ISSUE-001)

| Method | Endpoint         | Auth | Request Body            | Response    |
| ------ | ---------------- | ---- | ----------------------- | ----------- |
| GET    | /api/issues      | Yes  | status?, search?, limit | List[Issue] |
| GET    | /api/issues/{id} | Yes  | -                       | Issue       |
| POST   | /api/issues      | Yes  | IssueCreate             | Issue       |
| PUT    | /api/issues/{id} | Yes  | IssueUpdate             | Issue       |
| DELETE | /api/issues/{id} | Yes  | -                       | {message}   |

**COMMENT ENDPOINTS** (API-COMMENT-001)

| Method | Endpoint                  | Auth | Request Body | Response      |
| ------ | ------------------------- | ---- | ------------ | ------------- |
| GET    | /api/issues/{id}/comments | Yes  | -            | List[Comment] |
| POST   | /api/issues/{id}/comments | Yes  | {content}    | Comment       |

**STANDARD RESPONSE FORMAT**

```json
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

**HTTP STATUS CODES**

| Code | Usage                          |
| ---- | ------------------------------ |
| 200  | Success                        |
| 201  | Created                        |
| 400  | Bad Request (validation error) |
| 401  | Unauthorized                   |
| 403  | Forbidden                      |
| 404  | Not Found                      |
| 409  | Conflict (duplicate)           |
| 500  | Internal Server Error          |

**TRACEABILITY**
- Satisfies: API-AUTH-001, API-ISSUE-001, API-COMMENT-001
- Supports: All FRs

---

### 4.2 Frontend Component Interfaces

#### SDS-INT-FE-001: Frontend Component Interfaces

**SERVICE LAYER INTERFACES**

```typescript
// Auth Service Interface
interface IAuthService {
  register(data: RegisterRequest): Promise<User>;
  login(data: LoginRequest): Promise<User>;
  logout(): Promise<void>;
  getCurrentUser(): Promise<User>;
}

// Issue Service Interface
interface IIssueService {
  list(filters: IssueFilters): Promise<Issue[]>;
  get(id: number): Promise<Issue>;
  create(data: IssueCreate): Promise<Issue>;
  update(id: number, data: IssueUpdate): Promise<Issue>;
  delete(id: number): Promise<void>;
}

// Comment Service Interface
interface ICommentService {
  list(issueId: number): Promise<Comment[]>;
  create(issueId: number, data: CommentCreate): Promise<Comment>;
}
```

**HOOK INTERFACES**

```typescript
// useAuth Hook Interface
interface UseAuthReturn {
  isAuthenticated: boolean;
  user: User | null;
  loading: boolean;
  login: (credentials: LoginRequest) => Promise<void>;
  logout: () => Promise<void>;
  register: (data: RegisterRequest) => Promise<void>;
}

// useIssues Hook Interface
interface UseIssuesReturn {
  issues: Issue[];
  loading: boolean;
  error: string | null;
  filters: IssueFilters;
  setFilters: (filters: Partial<IssueFilters>) => void;
  createIssue: (data: IssueCreate) => Promise<void>;
  updateIssue: (id: number, data: IssueUpdate) => Promise<void>;
  deleteIssue: (id: number) => Promise<void>;
}
```

**TRACEABILITY**
- Satisfies: NFR-MAINT-001 (Code Organization)
- Supports: All frontend FRs

---

### 4.3 Database Interfaces

#### SDS-INT-DB-001: Database Connection Interface

**DATABASE CONNECTION INTERFACE**

```python
class DatabaseManager:
    """Database connection and session management"""

    def __init__(self, database_url: str):
        self.engine = create_engine(database_url)
        self.SessionLocal = sessionmaker(
            bind=self.engine,
            autocommit=False,
            autoflush=False
        )

    def get_session(self) -> Generator[Session, None, None]:
        """Get database session with automatic cleanup"""
        session = self.SessionLocal()
        try:
            yield session
        finally:
            session.close()

    def init_db(self):
        """Initialize database tables"""
        Base.metadata.create_all(bind=self.engine)

    def drop_db(self):
        """Drop all database tables"""
        Base.metadata.drop_all(bind=self.engine)
```

**TRACEABILITY**
- Satisfies: NFR-REL-001 (System Availability)
- Satisfies: NFR-REL-002 (Data Integrity)

---

## 5. Cross-Cutting Concerns

### 5.1 Security

#### SDS-XCUT-SEC-001: Security Implementation

**PASSWORD HASHING**

```python
import bcrypt

def hash_password(password: str) -> str:
    """Hash password using bcrypt"""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def verify_password(password: str, hashed: str) -> bool:
    """Verify password against hash"""
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
```

**SESSION TOKEN GENERATION**

```python
import secrets

def generate_session_token() -> str:
    """Generate cryptographically secure session token"""
    return secrets.token_urlsafe(32)
```

**CSRF PROTECTION**

```python
from fastapi.security import CSRFProtect

csrf = CSRFProtect(secret=os.getenv("SECRET_KEY"))

# Applied to all state-changing operations
@router.post("/issues")
@csrf.protect
async def create_issue(...):
    ...
```

**TRACEABILITY**
- Satisfies: NFR-SEC-001 (Password Storage)
- Satisfies: NFR-SEC-002 (Session Management)
- Satisfies: NFR-SEC-003 (Authorization Enforcement)

---

### 5.2 Logging

#### SDS-XCUT-LOG-001: Logging Strategy

**LOGGING CONFIGURATION**

```python
import logging
from datetime import datetime

# Configure structured logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
```

**LOG LEVELS**

| Level    | Usage                          |
| -------- | ------------------------------ |
| DEBUG    | Detailed debugging information |
| INFO     | General informational messages |
| WARN     | Warning messages               |
| ERROR    | Error events                   |
| CRITICAL | Critical system failures       |

**TRACEABILITY**
- Satisfies: NFR-MAINT-001 (Code Organization)
- Satisfies: NFR-REL-001 (System Availability)

---

### 5.3 Input Validation

#### SDS-XCUT-VAL-001: Input Validation Framework

**PYDANTIC SCHEMA VALIDATION**

```python
from pydantic import BaseModel, Field, validator

class IssueCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    status: str = Field(default="Open", regex="^(Open|In Progress|Done)$")
    priority: str = Field(default="Medium", regex="^(Low|Medium|High)$")
    assignee_id: Optional[int] = None

    @validator('title')
    def title_not_empty(cls, v):
        if not v.strip():
            raise ValueError('Title cannot be empty')
        return v
```

**FRONTEND VALIDATION**

```typescript
// Validation utilities
export const validators = {
  username: (value: string) => {
    if (value.length < 3 || value.length > 50) {
      return 'Username must be between 3-50 characters';
    }
    if (!/^[a-zA-Z0-9_]+$/.test(value)) {
      return 'Username can only contain letters, numbers, and underscores';
    }
    return null;
  },
  password: (value: string) => {
    if (value.length < 8) {
      return 'Password must be at least 8 characters';
    }
    return null;
  }
};
```

**TRACEABILITY**
- Satisfies: BR-ISSUE-001, BR-ISSUE-002, BR-ISSUE-003
- Satisfies: BR-AUTH-001, BR-AUTH-002

---

### 5.4 CORS Configuration

#### SDS-XCUT-CORS-001: CORS Configuration

**CORS MIDDLEWARE SETUP**

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Development
        "https://example.com",    # Production
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**TRACEABILITY**
- Satisfies: NFR-PORT-001 (Independent Deployment)

---

## 6. Error Handling

### 6.1 Frontend Error Handling

#### SDS-ERR-FE-001: Frontend Error Handling

**ERROR BOUNDARY COMPONENT**

```typescript
interface ErrorBoundaryState {
  hasError: boolean;
  error: Error | null;
}

class ErrorBoundary extends Component<
  PropsWithChildren<{}>,
  ErrorBoundaryState
> {
  constructor(props: PropsWithChildren<{}>) {
    super(props);
    this.state = { hasError: false, error: null };
  }

  static getDerivedStateFromError(error: Error) {
    return { hasError: true, error };
  }

  componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    logger.error('React Error Boundary caught:', error, errorInfo);
  }

  render() {
    if (this.state.hasError) {
      return <ErrorFallback error={this.state.error} />;
    }
    return this.props.children;
  }
}
```

**API ERROR HANDLING**

```typescript
// API error interceptor
const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_URL,
  withCredentials: true,
});

apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Redirect to login
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);
```

**TRACEABILITY**
- Satisfies: NFR-REL-001 (System Availability)
- Satisfies: NFR-USB-001 (User Interface Clarity)

---

### 6.2 Backend Error Handling

#### SDS-ERR-BE-001: Backend Error Handling

**CUSTOM EXCEPTIONS**

```python
class AppException(Exception):
    """Base application exception"""

    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code

class UnauthorizedException(AppException):
    def __init__(self, message: str = "Unauthorized"):
        super().__init__(message, 401)

class ForbiddenException(AppException):
    def __init__(self, message: str = "Forbidden"):
        super().__init__(message, 403)

class NotFoundException(AppException):
    def __init__(self, resource: str = "Resource"):
        super().__init__(f"{resource} not found", 404)

class ValidationException(AppException):
    def __init__(self, message: str = "Validation error"):
        super().__init__(message, 400)
```

**GLOBAL ERROR HANDLER**

```python
from fastapi import Request, status
from fastapi.responses import JSONResponse

@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": exc.__class__.__name__,
                "message": exc.message
            },
            "status": "error"
        }
    )
```

**TRACEABILITY**
- Satisfies: NFR-REL-001 (System Availability)
- Satisfies: NFR-USB-001 (User Interface Clarity)

---

### 6.3 Database Error Handling

#### SDS-ERR-DB-001: Database Error Handling

**DATABASE EXCEPTION HANDLING**

```python
from sqlalchemy.exc import IntegrityError, OperationalError

def handle_db_error(error: Exception) -> AppException:
    """Convert database errors to application exceptions"""

    if isinstance(error, IntegrityError):
        if "unique" in str(error).lower():
            if "username" in str(error).lower():
                return ValidationException("Username already exists")
        if "foreign key" in str(error).lower():
            return ValidationException("Referenced resource does not exist")

    elif isinstance(error, OperationalError):
        logger.error(f"Database operational error: {error}")
        return AppException("Database error occurred", 500)

    return AppException("Database error", 500)
```

**TRACEABILITY**
- Satisfies: NFR-REL-001 (System Availability)
- Satisfies: NFR-REL-002 (Data Integrity)

---

## 7. Operations and Deployment

### 7.1 Development Environment

#### SDS-OPS-DEV-001: Development Environment Setup

**FRONTEND DEV ENVIRONMENT**

```bash
# Install dependencies
npm install

# Development server (port 5173)
npm run dev

# Type checking
npm run type-check

# Linting
npm run lint

# Build for production
npm run build
```

**BACKEND DEV ENVIRONMENT**

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Development server (port 8000 with auto-reload)
uvicorn app.main:app --reload --port 8000

# Run tests
pytest

# Run with coverage
pytest --cov=app tests/
```

**TRACEABILITY**
- Satisfies: NFR-MAINT-001 (Code Organization)

---

### 7.2 Build Process

#### SDS-OPS-BUILD-001: Build Process

**FRONTEND BUILD (VITE)**

```javascript
// vite.config.ts
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
  build: {
    outDir: 'dist',
    sourcemap: true,
    rollupOptions: {
      output: {
        manualChunks: {
          vendor: ['react', 'react-dom'],
          router: ['react-router-dom'],
        },
      },
    },
  },
});
```

**BACKEND BUILD**

```toml
# pyproject.toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "issue-system"
version = "1.0.0"
description = "Issue Management System"
requires-python = ">=3.8"

[tool.hatch.build.targets.wheel]
packages = ["app"]
```

**TRACEABILITY**
- Satisfies: NFR-PERF-002 (Page Load Time)

---

### 7.3 Deployment Strategy

#### SDS-OPS-DEP-001: Deployment Strategy

**FRONTEND DEPLOYMENT**

```bash
# Build for production
npm run build

# Deploy dist/ directory to static file server
# Options:
# - Nginx/Apache static hosting
# - Vercel/Netlify
# - AWS S3 + CloudFront
```

**BACKEND DEPLOYMENT**

```bash
# Options:
# - Docker container
# - Direct Python deployment with Gunicorn
# - Cloud platforms (Railway, Render, AWS)

# Example: Gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000
```

**ENVIRONMENT VARIABLES**

```bash
# .env.example
DATABASE_URL=sqlite:///./data/issue_system.db
SECRET_KEY=<your-secret-key>
FRONTEND_URL=http://localhost:5173
ENVIRONMENT=development
```

**TRACEABILITY**
- Satisfies: NFR-PORT-001 (Independent Deployment)
- Satisfies: NFR-REL-001 (System Availability)

---

## 8. Traceability Matrix

### 8.1 SDS to SRS Traceability

| SDS ID            | Description             | Satisfied SRS IDs                                            |
| ----------------- | ----------------------- | ------------------------------------------------------------ |
| SDS-OVW-001       | System Architecture     | All FRs, NFR-PORT-001, NFR-MAINT-001                         |
| SDS-OVW-002       | Technology Stack        | SRS Section 2.1, NFR-USB-001/002                             |
| SDS-OVW-003       | Deployment Architecture | NFR-PORT-001, SRS Section 2.5                                |
| SDS-DES-FE-001    | Frontend Structure      | NFR-MAINT-001, All UI FRs                                    |
| SDS-DES-FE-002    | Component Architecture  | NFR-MAINT-001, UI-ISSUE-001/002, UI-AUTH-001/002             |
| SDS-DES-FE-003    | State Management        | NFR-MAINT-001, FR-AUTH-003, FR-ISSUE-006/007                 |
| SDS-DES-FE-004    | Routing Design          | FR-AUTH-003, NFR-SEC-003                                     |
| SDS-DES-BE-001    | Backend Structure       | NFR-MAINT-001, All FRs                                       |
| SDS-DES-BE-002    | API Layer Design        | API-AUTH-001, API-ISSUE-001, API-COMMENT-001                 |
| SDS-DES-BE-003    | Service Layer           | NFR-MAINT-001, FR-ISSUE-006/007                              |
| SDS-DES-BE-004    | Data Access Layer       | NFR-REL-002, NFR-PERF-001                                    |
| SDS-DES-BE-005    | Authentication Module   | FR-AUTH-001~004, NFR-SEC-001~003, BR-AUTH-001/002            |
| SDS-DES-DB-001    | Database Schema         | DATA-ISSUE-001, DATA-USER-001, DATA-COMMENT-001, NFR-REL-002 |
| SDS-DES-DB-002    | Index Strategy          | NFR-PERF-001, FR-ISSUE-006/007                               |
| SDS-INT-API-001   | RESTful API Contract    | API-AUTH-001, API-ISSUE-001, API-COMMENT-001                 |
| SDS-INT-FE-001    | Frontend Interfaces     | NFR-MAINT-001, All frontend FRs                              |
| SDS-INT-DB-001    | Database Connection     | NFR-REL-001, NFR-REL-002                                     |
| SDS-XCUT-SEC-001  | Security Implementation | NFR-SEC-001~003                                              |
| SDS-XCUT-LOG-001  | Logging Strategy        | NFR-MAINT-001, NFR-REL-001                                   |
| SDS-XCUT-VAL-001  | Input Validation        | BR-ISSUE-001~003, BR-AUTH-001/002                            |
| SDS-XCUT-CORS-001 | CORS Configuration      | NFR-PORT-001                                                 |
| SDS-ERR-FE-001    | Frontend Error Handling | NFR-REL-001, NFR-USB-001                                     |
| SDS-ERR-BE-001    | Backend Error Handling  | NFR-REL-001, NFR-USB-001                                     |
| SDS-ERR-DB-001    | Database Error Handling | NFR-REL-001, NFR-REL-002                                     |
| SDS-OPS-DEV-001   | Dev Environment Setup   | NFR-MAINT-001                                                |
| SDS-OPS-BUILD-001 | Build Process           | NFR-PERF-002                                                 |
| SDS-OPS-DEP-001   | Deployment Strategy     | NFR-PORT-001, NFR-REL-001                                    |

---

## 9. Design Decisions

### 9.1 Architectural Decisions

| Decision                   | Rationale                                                            |
| -------------------------- | -------------------------------------------------------------------- |
| Separated Frontend/Backend | Enables independent deployment, technology flexibility (SDS-OVW-001) |
| Session-based Auth         | Simpler than JWT for this scope, meets requirements (SDS-DES-BE-005) |
| SQLite for Dev             | Zero configuration, file-based, sufficient for MVP (SDS-DES-DB-001)  |
| React + TypeScript         | Industry standard, type safety improves quality (SDS-OVW-002)        |
| FastAPI                    | Modern Python framework, async support, auto OpenAPI (SDS-OVW-002)   |
| Tailwind CSS               | Utility-first, rapid development, small bundle size (SDS-OVW-002)    |

### 9.2 Technology Justification

| Technology  | Chosen For                                              | Alternatives Considered |
| ----------- | ------------------------------------------------------- | ----------------------- |
| React       | Ecosystem maturity, component model, TypeScript support | Vue, Svelte             |
| FastAPI     | Performance, auto-validation, async support             | Flask, Django REST      |
| SQLAlchemy  | ORM capability, database abstraction                    | SQLModel, raw SQL       |
| Vite        | Fast HMR, modern build tool, optimized bundles          | Webpack                 |
| Context API | Built-in, sufficient for this scope                     | Redux, Zustand          |

---

**END OF SDS DOCUMENT**

---
