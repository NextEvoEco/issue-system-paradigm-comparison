"""
Mock Database for Backend Tests

This module provides in-memory mock database implementations
to ensure tests can run without requiring actual SQLite database.
"""

from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any
from dataclasses import dataclass, field
from unittest.mock import Mock, MagicMock
import hashlib
import secrets


@dataclass
class User:
    """User model matching SDS specification"""
    id: int
    username: str
    password_hash: str
    created_at: datetime


@dataclass
class Issue:
    """Issue model matching SDS specification"""
    id: int
    title: str
    description: Optional[str]
    status: str  # 'Open', 'In Progress', 'Done'
    priority: str  # 'Low', 'Medium', 'High'
    assignee_id: Optional[int]
    reporter_id: int
    created_at: datetime
    updated_at: datetime


@dataclass
class Comment:
    """Comment model matching SDS specification"""
    id: int
    issue_id: int
    user_id: int
    content: str
    created_at: datetime


@dataclass
class Session:
    """Session model matching SDS specification"""
    id: int
    token: str
    user_id: int
    expires_at: datetime


class MockDatabase:
    """
    In-memory mock database with CRUD operations
    matching the SQLAlchemy models defined in SDS.
    """

    def __init__(self):
        # Initialize storage
        self._users: Dict[int, User] = {}
        self._issues: Dict[int, Issue] = {}
        self._comments: Dict[int, Comment] = {}
        self._sessions: Dict[int, Session] = {}

        # Auto-increment counters
        self._user_id_counter = 0
        self._issue_id_counter = 0
        self._comment_id_counter = 0
        self._session_id_counter = 0

        # Initialize with test data
        self._init_test_data()

    def _init_test_data(self):
        """Initialize database with test data"""
        # Create test users
        password_hash = self.hash_password('password123')
        self.create_user('testuser', password_hash)
        self.create_user('admin', password_hash)

        # Create test issues
        user = self.get_user_by_username('testuser')
        admin = self.get_user_by_username('admin')

        self.create_issue(
            title='Test Issue 1',
            description='This is a test issue',
            status='Open',
            priority='Medium',
            assignee_id=user.id,
            reporter_id=user.id
        )

        self.create_issue(
            title='Test Issue 2',
            description='Another test issue',
            status='In Progress',
            priority='High',
            assignee_id=admin.id,
            reporter_id=user.id
        )

        # Create test comments
        issue = self.get_issue(1)
        self.create_comment(
            issue_id=issue.id,
            user_id=user.id,
            content='This is a test comment'
        )

    @staticmethod
    def hash_password(password: str) -> str:
        """Mock password hashing using SHA-256 (bcrypt replacement for tests)"""
        return hashlib.sha256(password.encode()).hexdigest()

    # User CRUD operations
    def create_user(self, username: str, password_hash: str) -> User:
        """Create a new user"""
        self._user_id_counter += 1
        user = User(
            id=self._user_id_counter,
            username=username,
            password_hash=password_hash,
            created_at=datetime.utcnow()
        )
        self._users[user.id] = user
        return user

    def get_user(self, user_id: int) -> Optional[User]:
        """Get user by ID"""
        return self._users.get(user_id)

    def get_user_by_username(self, username: str) -> Optional[User]:
        """Get user by username"""
        for user in self._users.values():
            if user.username == username:
                return user
        return None

    def update_user(self, user_id: int, **kwargs) -> Optional[User]:
        """Update user fields"""
        user = self._users.get(user_id)
        if user:
            for key, value in kwargs.items():
                if hasattr(user, key):
                    setattr(user, key, value)
        return user

    def delete_user(self, user_id: int) -> bool:
        """Delete user (cascade delete related data)"""
        if user_id in self._users:
            # Delete user's sessions
            sessions_to_delete = [
                sid for sid, session in self._sessions.items()
                if session.user_id == user_id
            ]
            for sid in sessions_to_delete:
                del self._sessions[sid]

            # Delete user's issues
            issues_to_delete = [
                iid for iid, issue in self._issues.items()
                if issue.reporter_id == user_id or issue.assignee_id == user_id
            ]
            for iid in issues_to_delete:
                self.delete_issue(iid)

            # Delete user's comments
            comments_to_delete = [
                cid for cid, comment in self._comments.items()
                if comment.user_id == user_id
            ]
            for cid in comments_to_delete:
                del self._comments[cid]

            del self._users[user_id]
            return True
        return False

    # Issue CRUD operations
    def create_issue(
        self,
        title: str,
        reporter_id: int,
        description: Optional[str] = None,
        status: str = 'Open',
        priority: str = 'Medium',
        assignee_id: Optional[int] = None
    ) -> Issue:
        """Create a new issue"""
        self._issue_id_counter += 1
        now = datetime.utcnow()
        issue = Issue(
            id=self._issue_id_counter,
            title=title,
            description=description,
            status=status,
            priority=priority,
            assignee_id=assignee_id,
            reporter_id=reporter_id,
            created_at=now,
            updated_at=now
        )
        self._issues[issue.id] = issue
        return issue

    def get_issue(self, issue_id: int) -> Optional[Issue]:
        """Get issue by ID"""
        return self._issues.get(issue_id)

    def list_issues(
        self,
        status: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[Issue]:
        """List issues with optional filtering"""
        issues = list(self._issues.values())

        if status:
            issues = [i for i in issues if i.status == status]

        if search:
            search_lower = search.lower()
            issues = [i for i in issues if search_lower in i.title.lower()]

        return issues

    def update_issue(self, issue_id: int, **kwargs) -> Optional[Issue]:
        """Update issue fields"""
        issue = self._issues.get(issue_id)
        if issue:
            for key, value in kwargs.items():
                if hasattr(issue, key):
                    setattr(issue, key, value)
            issue.updated_at = datetime.utcnow()
        return issue

    def delete_issue(self, issue_id: int) -> bool:
        """Delete issue with cascade delete of comments"""
        if issue_id in self._issues:
            # Cascade delete comments
            comments_to_delete = [
                cid for cid, comment in self._comments.items()
                if comment.issue_id == issue_id
            ]
            for cid in comments_to_delete:
                del self._comments[cid]

            del self._issues[issue_id]
            return True
        return False

    # Comment CRUD operations
    def create_comment(self, issue_id: int, user_id: int, content: str) -> Comment:
        """Create a new comment"""
        self._comment_id_counter += 1
        comment = Comment(
            id=self._comment_id_counter,
            issue_id=issue_id,
            user_id=user_id,
            content=content,
            created_at=datetime.utcnow()
        )
        self._comments[comment.id] = comment
        return comment

    def get_comment(self, comment_id: int) -> Optional[Comment]:
        """Get comment by ID"""
        return self._comments.get(comment_id)

    def list_comments(self, issue_id: int) -> List[Comment]:
        """List all comments for an issue"""
        return [
            comment for comment in self._comments.values()
            if comment.issue_id == issue_id
        ]

    def delete_comment(self, comment_id: int) -> bool:
        """Delete a comment"""
        if comment_id in self._comments:
            del self._comments[comment_id]
            return True
        return False

    # Session operations
    def create_session(self, user_id: int, duration_hours: int = 24) -> Session:
        """Create a new session"""
        self._session_id_counter += 1
        token = secrets.token_urlsafe(32)
        expires_at = datetime.utcnow() + timedelta(hours=duration_hours)

        session = Session(
            id=self._session_id_counter,
            token=token,
            user_id=user_id,
            expires_at=expires_at
        )
        self._sessions[session.id] = session
        return session

    def get_session_by_token(self, token: str) -> Optional[Session]:
        """Get session by token"""
        for session in self._sessions.values():
            if session.token == token:
                # Check if expired
                if session.expires_at > datetime.utcnow():
                    return session
        return None

    def delete_session(self, session_id: int) -> bool:
        """Delete a session"""
        if session_id in self._sessions:
            del self._sessions[session_id]
            return True
        return False

    def delete_user_sessions(self, user_id: int) -> int:
        """Delete all sessions for a user (logout)"""
        sessions_to_delete = [
            sid for sid, session in self._sessions.items()
            if session.user_id == user_id
        ]
        for sid in sessions_to_delete:
            del self._sessions[sid]
        return len(sessions_to_delete)

    def cleanup_expired_sessions(self) -> int:
        """Remove expired sessions"""
        now = datetime.utcnow()
        sessions_to_delete = [
            sid for sid, session in self._sessions.items()
            if session.expires_at <= now
        ]
        for sid in sessions_to_delete:
            del self._sessions[sid]
        return len(sessions_to_delete)

    # Utility methods
    def reset(self):
        """Reset database to initial state"""
        self._users.clear()
        self._issues.clear()
        self._comments.clear()
        self._sessions.clear()
        self._user_id_counter = 0
        self._issue_id_counter = 0
        self._comment_id_counter = 0
        self._session_id_counter = 0
        self._init_test_data()

    def clear_all(self):
        """Clear all data without reinitializing"""
        self._users.clear()
        self._issues.clear()
        self._comments.clear()
        self._sessions.clear()


# Global mock database instance
_mock_db: Optional[MockDatabase] = None


def get_mock_db() -> MockDatabase:
    """Get or create the global mock database instance"""
    global _mock_db
    if _mock_db is None:
        _mock_db = MockDatabase()
    return _mock_db


def reset_mock_db():
    """Reset the mock database to initial state"""
    global _mock_db
    if _mock_db:
        _mock_db.reset()


def clear_mock_db():
    """Clear all data from mock database"""
    global _mock_db
    if _mock_db:
        _mock_db.clear_all()
