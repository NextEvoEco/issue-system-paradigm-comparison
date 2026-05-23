"""
Mock Service Implementations
Provides mock service implementations for testing business logic without real dependencies.
"""

import hashlib
import secrets
import string
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List

from tests.mocks.database import get_mock_db, MockDatabase


class MockAuthService:
    """Mock authentication service"""

    def __init__(self, db: Optional[MockDatabase] = None):
        """Initialize with mock database"""
        self.db = db or get_mock_db()

    def hash_password(self, password: str) -> str:
        """
        Hash password using bcrypt-like algorithm
        For testing, we use a simpler hash but still secure
        """
        salt = secrets.token_hex(16)
        pwd_hash = hashlib.sha256(f"{password}{salt}".encode()).hexdigest()
        return f"{salt}${pwd_hash}"

    def verify_password(self, password: str, password_hash: str) -> bool:
        """Verify password against hash"""
        try:
            salt, hash_value = password_hash.split('$')
            pwd_hash = hashlib.sha256(f"{password}{salt}".encode()).hexdigest()
            return pwd_hash == hash_value
        except (ValueError, AttributeError):
            return False

    def generate_token(self) -> str:
        """Generate cryptographically secure session token"""
        return secrets.token_urlsafe(32)

    def create_session(self, user_id: int, expires_hours: int = 24) -> Dict[str, Any]:
        """Create session with expiration"""
        token = self.generate_token()
        expires_at = datetime.utcnow() + timedelta(hours=expires_hours)

        session = self.db.create_session(
            user_id=user_id,
            token=token,
            expires_at=expires_at
        )
        return session

    def validate_session(self, token: str) -> Optional[Dict[str, Any]]:
        """Validate session token"""
        session = self.db.get_session_by_token(token)
        if not session:
            return None

        # Check expiration
        if datetime.utcnow() > session['expires_at']:
            self.db.delete_session(session['id'])
            return None

        return session

    def invalidate_session(self, token: str) -> bool:
        """Invalidate session by token"""
        session = self.db.get_session_by_token(token)
        if session:
            return self.db.delete_session(session['id'])
        return False

    def register_user(self, username: str, password: str) -> Optional[Dict[str, Any]]:
        """Register new user"""
        # Validate username uniqueness
        if self.db.get_user_by_username(username):
            return None

        # Hash password
        password_hash = self.hash_password(password)

        # Create user
        user = self.db.create_user(username, password_hash)
        return user

    def authenticate_user(self, username: str, password: str) -> Optional[Dict[str, Any]]:
        """Authenticate user with credentials"""
        user = self.db.get_user_by_username(username)
        if not user:
            return None

        if not self.verify_password(password, user['password_hash']):
            return None

        return user


class MockIssueService:
    """Mock issue service with business logic"""

    # Valid statuses and priorities
    VALID_STATUSES = ["Open", "In Progress", "Done"]
    VALID_PRIORITIES = ["Low", "Medium", "High", "Critical"]

    def __init__(self, db: Optional[MockDatabase] = None):
        """Initialize with mock database"""
        self.db = db or get_mock_db()

    def validate_status(self, status: str) -> bool:
        """Validate issue status"""
        return status in self.VALID_STATUSES

    def validate_priority(self, priority: str) -> bool:
        """Validate issue priority"""
        return priority in self.VALID_PRIORITIES

    def validate_title(self, title: str) -> bool:
        """Validate issue title (required, max 200 chars)"""
        return bool(title and title.strip() and len(title) <= 200)

    def create_issue(self, title: str, description: str, status: str,
                    priority: str, reporter_id: int,
                    assignee_id: Optional[int] = None) -> Optional[Dict[str, Any]]:
        """Create issue with validation"""
        # Validate inputs
        if not self.validate_title(title):
            return None

        if not self.validate_status(status):
            return None

        if not self.validate_priority(priority):
            return None

        # Validate reporter exists
        reporter = self.db.get_user_by_id(reporter_id)
        if not reporter:
            return None

        # Validate assignee exists if provided
        if assignee_id is not None:
            assignee = self.db.get_user_by_id(assignee_id)
            if not assignee:
                return None

        # Create issue
        issue = self.db.create_issue(
            title=title,
            description=description,
            status=status,
            priority=priority,
            reporter_id=reporter_id,
            assignee_id=assignee_id
        )
        return issue

    def update_issue(self, issue_id: int, user_id: int,
                    **kwargs) -> Optional[Dict[str, Any]]:
        """Update issue with validation"""
        issue = self.db.get_issue_by_id(issue_id)
        if not issue:
            return None

        # Validate status if provided
        if 'status' in kwargs:
            if not self.validate_status(kwargs['status']):
                return None

        # Validate priority if provided
        if 'priority' in kwargs:
            if not self.validate_priority(kwargs['priority']):
                return None

        # Validate title if provided
        if 'title' in kwargs:
            if not self.validate_title(kwargs['title']):
                return None

        # Reporter cannot be modified
        if 'reporter_id' in kwargs:
            del kwargs['reporter_id']

        # Update issue
        updated_issue = self.db.update_issue(issue_id, **kwargs)
        return updated_issue

    def delete_issue(self, issue_id: int, user_id: int) -> bool:
        """Delete issue (with cascade delete of comments)"""
        issue = self.db.get_issue_by_id(issue_id)
        if not issue:
            return False

        # Check if user has permission (simplified: any authenticated user)
        return self.db.delete_issue(issue_id)

    def get_issue(self, issue_id: int) -> Optional[Dict[str, Any]]:
        """Get issue by ID"""
        return self.db.get_issue_by_id(issue_id)

    def list_issues(self, status: Optional[str] = None,
                   search_term: Optional[str] = None) -> List[Dict[str, Any]]:
        """List issues with filtering"""
        # Validate status if provided
        if status and not self.validate_status(status):
            return []

        return self.db.filter_issues(status=status, search_term=search_term)


class MockCommentService:
    """Mock comment service with business logic"""

    def __init__(self, db: Optional[MockDatabase] = None):
        """Initialize with mock database"""
        self.db = db or get_mock_db()

    def validate_comment_text(self, text: str) -> bool:
        """Validate comment text (required, not empty)"""
        return bool(text and text.strip())

    def create_comment(self, issue_id: int, user_id: int,
                      text: str) -> Optional[Dict[str, Any]]:
        """Create comment with validation"""
        # Validate text
        if not self.validate_comment_text(text):
            return None

        # Validate issue exists
        issue = self.db.get_issue_by_id(issue_id)
        if not issue:
            return None

        # Validate user exists
        user = self.db.get_user_by_id(user_id)
        if not user:
            return None

        # Create comment
        comment = self.db.create_comment(
            issue_id=issue_id,
            user_id=user_id,
            text=text.strip()
        )
        return comment

    def get_comments(self, issue_id: int) -> List[Dict[str, Any]]:
        """Get comments for issue"""
        # Validate issue exists
        issue = self.db.get_issue_by_id(issue_id)
        if not issue:
            return []

        comments = self.db.get_comments_by_issue_id(issue_id)
        # Sort chronologically (oldest first)
        return sorted(comments, key=lambda c: c['created_at'])


class MockValidationService:
    """Mock validation service for form validation"""

    # Username validation
    USERNAME_MIN_LENGTH = 3
    USERNAME_MAX_LENGTH = 50
    USERNAME_ALLOWED_CHARS = set(string.ascii_letters + string.digits + '_-')

    @classmethod
    def validate_username(cls, username: str) -> tuple[bool, Optional[str]]:
        """
        Validate username format
        Returns: (is_valid, error_message)
        """
        if not username:
            return False, "Username is required"

        if len(username) < cls.USERNAME_MIN_LENGTH:
            return False, f"Username must be at least {cls.USERNAME_MIN_LENGTH} characters"

        if len(username) > cls.USERNAME_MAX_LENGTH:
            return False, f"Username must not exceed {cls.USERNAME_MAX_LENGTH} characters"

        if not all(c in cls.USERNAME_ALLOWED_CHARS for c in username):
            return False, "Username can only contain letters, numbers, hyphens, and underscores"

        return True, None

    @classmethod
    def validate_password(cls, password: str) -> tuple[bool, Optional[str]]:
        """
        Validate password strength
        Returns: (is_valid, error_message)
        """
        if not password:
            return False, "Password is required"

        if len(password) < 8:
            return False, "Password must be at least 8 characters"

        if len(password) > 128:
            return False, "Password must not exceed 128 characters"

        return True, None

    @classmethod
    def validate_email(cls, email: str) -> tuple[bool, Optional[str]]:
        """
        Validate email format
        Returns: (is_valid, error_message)
        """
        if not email:
            return True, None  # Email is optional

        # Basic email validation
        if '@' not in email:
            return False, "Email must contain @ symbol"

        parts = email.split('@')
        if len(parts) != 2 or not parts[0] or not parts[1]:
            return False, "Invalid email format"

        if '.' not in parts[1]:
            return False, "Email domain must contain extension"

        return True, None


def format_timestamp(dt: Optional[datetime]) -> Optional[str]:
    """Format datetime for display"""
    if dt is None:
        return ""
    return dt.strftime("%B %d, %Y %I:%M %p")
