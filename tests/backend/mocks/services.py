"""
Mock Service Layer for Backend Tests

This module provides mock service implementations
to ensure tests can run without requiring actual business logic.
"""

from typing import Optional, List
from datetime import datetime, timedelta
from unittest.mock import Mock

from .database import (
    MockDatabase,
    get_mock_db,
    reset_mock_db,
    User,
    Issue,
    Comment,
    Session
)


class MockAuthService:
    """Mock authentication service"""

    def __init__(self, db: Optional[MockDatabase] = None):
        self.db = db or get_mock_db()
        self._current_user: Optional[User] = None

    def hash_password(self, password: str) -> str:
        """Hash a password (mock implementation)"""
        return self.db.hash_password(password)

    def verify_password(self, password: str, password_hash: str) -> bool:
        """Verify a password against its hash"""
        return self.hash_password(password) == password_hash

    def register(self, username: str, password: str) -> User:
        """Register a new user"""
        # Check if username exists
        existing = self.db.get_user_by_username(username)
        if existing:
            raise ValueError("Username already exists")

        # Validate username
        if not username or len(username) < 3:
            raise ValueError("Username must be at least 3 characters")

        if len(username) > 50:
            raise ValueError("Username must be at most 50 characters")

        # Validate password
        if not password or len(password) < 8:
            raise ValueError("Password must be at least 8 characters")

        # Hash password and create user
        password_hash = self.hash_password(password)
        return self.db.create_user(username, password_hash)

    def login(self, username: str, password: str) -> tuple[User, Session]:
        """Login a user and create a session"""
        user = self.db.get_user_by_username(username)
        if not user:
            raise ValueError("Invalid credentials")

        if not self.verify_password(password, user.password_hash):
            raise ValueError("Invalid credentials")

        # Create session
        session = self.db.create_session(user.id)
        return user, session

    def logout(self, user_id: int) -> int:
        """Logout a user by deleting their sessions"""
        return self.db.delete_user_sessions(user_id)

    def get_current_user(self) -> Optional[User]:
        """Get the currently authenticated user (for testing)"""
        return self._current_user

    def set_current_user(self, user: Optional[User]):
        """Set the currently authenticated user (for testing)"""
        self._current_user = user

    def validate_session(self, token: str) -> Optional[User]:
        """Validate a session token and return the associated user"""
        session = self.db.get_session_by_token(token)
        if not session:
            return None

        user = self.db.get_user(session.user_id)
        return user


class MockIssueService:
    """Mock issue service"""

    def __init__(self, db: Optional[MockDatabase] = None):
        self.db = db or get_mock_db()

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
        # Validate title
        if not title or not title.strip():
            raise ValueError("Title is required")

        if len(title) > 200:
            raise ValueError("Title must be at most 200 characters")

        # Validate status
        valid_statuses = ['Open', 'In Progress', 'Done']
        if status not in valid_statuses:
            raise ValueError(f"Status must be one of: {', '.join(valid_statuses)}")

        # Validate priority
        valid_priorities = ['Low', 'Medium', 'High']
        if priority not in valid_priorities:
            raise ValueError(f"Priority must be one of: {', '.join(valid_priorities)}")

        # Validate assignee exists if provided
        if assignee_id and not self.db.get_user(assignee_id):
            raise ValueError("Assignee not found")

        # Validate reporter exists
        if not self.db.get_user(reporter_id):
            raise ValueError("Reporter not found")

        return self.db.create_issue(
            title=title.strip(),
            reporter_id=reporter_id,
            description=description.strip() if description else None,
            status=status,
            priority=priority,
            assignee_id=assignee_id
        )

    def get_issue(self, issue_id: int) -> Optional[Issue]:
        """Get an issue by ID"""
        return self.db.get_issue(issue_id)

    def list_issues(
        self,
        status: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[Issue]:
        """List issues with optional filtering"""
        return self.db.list_issues(status=status, search=search)

    def update_issue(
        self,
        issue_id: int,
        user_id: int,
        **updates
    ) -> Optional[Issue]:
        """Update an issue"""
        issue = self.db.get_issue(issue_id)
        if not issue:
            raise ValueError("Issue not found")

        # Check permission: only reporter or assignee can edit
        if issue.reporter_id != user_id and issue.assignee_id != user_id:
            raise ValueError("Permission denied")

        # Validate status if provided
        if 'status' in updates:
            valid_statuses = ['Open', 'In Progress', 'Done']
            if updates['status'] not in valid_statuses:
                raise ValueError(f"Status must be one of: {', '.join(valid_statuses)}")

        # Validate priority if provided
        if 'priority' in updates:
            valid_priorities = ['Low', 'Medium', 'High']
            if updates['priority'] not in valid_priorities:
                raise ValueError(f"Priority must be one of: {', '.join(valid_priorities)}")

        # Validate title if provided
        if 'title' in updates:
            if not updates['title'] or not updates['title'].strip():
                raise ValueError("Title cannot be empty")
            if len(updates['title']) > 200:
                raise ValueError("Title must be at most 200 characters")
            updates['title'] = updates['title'].strip()

        return self.db.update_issue(issue_id, **updates)

    def delete_issue(self, issue_id: int, user_id: int) -> bool:
        """Delete an issue"""
        issue = self.db.get_issue(issue_id)
        if not issue:
            raise ValueError("Issue not found")

        # Check permission: only reporter can delete
        if issue.reporter_id != user_id:
            raise ValueError("Permission denied")

        return self.db.delete_issue(issue_id)


class MockCommentService:
    """Mock comment service"""

    def __init__(self, db: Optional[MockDatabase] = None):
        self.db = db or get_mock_db()

    def create_comment(self, issue_id: int, user_id: int, content: str) -> Comment:
        """Create a new comment"""
        # Validate issue exists
        issue = self.db.get_issue(issue_id)
        if not issue:
            raise ValueError("Issue not found")

        # Validate content
        if not content or not content.strip():
            raise ValueError("Content is required")

        # Validate user exists
        if not self.db.get_user(user_id):
            raise ValueError("User not found")

        return self.db.create_comment(
            issue_id=issue_id,
            user_id=user_id,
            content=content.strip()
        )

    def get_comment(self, comment_id: int) -> Optional[Comment]:
        """Get a comment by ID"""
        return self.db.get_comment(comment_id)

    def list_comments(self, issue_id: int) -> List[Comment]:
        """List all comments for an issue"""
        return self.db.list_comments(issue_id)

    def delete_comment(self, comment_id: int, user_id: int) -> bool:
        """Delete a comment (only by author)"""
        comment = self.db.get_comment(comment_id)
        if not comment:
            raise ValueError("Comment not found")

        # Check permission: only author can delete
        if comment.user_id != user_id:
            raise ValueError("Permission denied")

        return self.db.delete_comment(comment_id)


# Global service instances
_mock_auth_service: Optional[MockAuthService] = None
_mock_issue_service: Optional[MockIssueService] = None
_mock_comment_service: Optional[MockCommentService] = None


def get_mock_auth_service() -> MockAuthService:
    """Get or create the global mock auth service"""
    global _mock_auth_service
    if _mock_auth_service is None:
        _mock_auth_service = MockAuthService()
    return _mock_auth_service


def get_mock_issue_service() -> MockIssueService:
    """Get or create the global mock issue service"""
    global _mock_issue_service
    if _mock_issue_service is None:
        _mock_issue_service = MockIssueService()
    return _mock_issue_service


def get_mock_comment_service() -> MockCommentService:
    """Get or create the global mock comment service"""
    global _mock_comment_service
    if _mock_comment_service is None:
        _mock_comment_service = MockCommentService()
    return _mock_comment_service


def reset_mock_services():
    """Reset all mock services"""
    global _mock_auth_service, _mock_issue_service, _mock_comment_service
    _mock_auth_service = None
    _mock_issue_service = None
    _mock_comment_service = None
    reset_mock_db()
