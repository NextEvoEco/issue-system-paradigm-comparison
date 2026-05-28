"""
Mock Service Implementations for Testing
Simulates business logic services with mock dependencies
"""

from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
from hashlib import sha256
import secrets
import re


class MockAuthService:
    """Mock authentication service for testing"""

    def __init__(self, mock_db):
        self.db = mock_db
        self.current_sessions: Dict[str, Dict] = {}

    def validate_username(self, username: str) -> tuple[bool, Optional[str]]:
        """Validate username according to business rules"""
        if not username:
            return False, "Username is required"

        if len(username) < 3:
            return False, "Username must be at least 3 characters"

        if len(username) > 30:
            return False, "Username must not exceed 30 characters"

        if not re.match(r'^[a-zA-Z0-9_-]+$', username):
            return False, "Username can only contain letters, numbers, underscores, and hyphens"

        # Check uniqueness
        if self.db.exists('users', username=username):
            return False, "Username already exists"

        return True, None

    def validate_password(self, password: str) -> tuple[bool, Optional[str]]:
        """Validate password according to security requirements"""
        if not password:
            return False, "Password is required"

        if len(password) < 8:
            return False, "Password must be at least 8 characters"

        # Check for at least one letter and one number
        if not re.search(r'[A-Za-z]', password):
            return False, "Password must contain at least one letter"

        if not re.search(r'[0-9]', password):
            return False, "Password must contain at least one number"

        return True, None

    def hash_password(self, password: str) -> str:
        """Hash password using SHA-256"""
        return sha256(password.encode()).hexdigest()

    def verify_password(self, password: str, hashed_password: str) -> bool:
        """Verify password against hash"""
        return self.hash_password(password) == hashed_password

    def generate_token(self) -> str:
        """Generate secure session token"""
        return secrets.token_urlsafe(32)

    def create_session(self, user_id: int) -> Dict[str, Any]:
        """Create a new session for user"""
        token = self.generate_token()
        expires_at = datetime.utcnow() + timedelta(hours=24)

        session_data = {
            'user_id': user_id,
            'token': token,
            'expires_at': expires_at,
            'created_at': datetime.utcnow()
        }

        self.current_sessions[token] = session_data
        return session_data

    def validate_session(self, token: str) -> Optional[Dict[str, Any]]:
        """Validate session token"""
        if not token or token not in self.current_sessions:
            return None

        session = self.current_sessions[token]

        # Check expiration
        if datetime.utcnow() > session['expires_at']:
            del self.current_sessions[token]
            return None

        return session

    def destroy_session(self, token: str) -> bool:
        """Destroy a session"""
        if token in self.current_sessions:
            del self.current_sessions[token]
            return True
        return False


class MockIssueService:
    """Mock issue service for testing"""

    def __init__(self, mock_db):
        self.db = mock_db
        self.valid_statuses = ['open', 'in_progress', 'resolved', 'closed']
        self.valid_transitions = {
            'open': ['in_progress', 'closed'],
            'in_progress': ['resolved', 'open'],
            'resolved': ['closed', 'in_progress'],
            'closed': ['open']
        }

    def is_valid_status_transition(self, current_status: str, new_status: str) -> bool:
        """Check if status transition is valid"""
        return new_status in self.valid_transitions.get(current_status, [])

    def can_user_edit_issue(self, user_id: int, issue: Dict[str, Any]) -> bool:
        """Check if user can edit issue (author or admin)"""
        # For testing purposes, user can edit if they are the author
        return issue.get('created_by') == user_id

    def can_user_delete_issue(self, user_id: int, issue: Dict[str, Any]) -> bool:
        """Check if user can delete issue (author only)"""
        # For testing purposes, only author can delete
        return issue.get('created_by') == user_id

    def filter_issues(self, filters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Filter issues based on criteria"""
        query = self.db.query('issues')

        # Apply filters
        if 'status' in filters:
            query = [i for i in query if i['status'] == filters['status']]

        if 'author' in filters:
            query = [i for i in query if i['created_by'] == filters['author']]

        if 'search' in filters:
            search_term = filters['search'].lower()
            query = [i for i in query if
                    search_term in i.get('title', '').lower() or
                    search_term in i.get('description', '').lower()]

        return query

    def sort_issues(self, issues: List[Dict[str, Any]], sort_by: str) -> List[Dict[str, Any]]:
        """Sort issues by field"""
        reverse = sort_by.startswith('-')
        field = sort_by.lstrip('-')

        return sorted(issues, key=lambda x: x.get(field, ''), reverse=reverse)


class MockCommentService:
    """Mock comment service for testing"""

    def __init__(self, mock_db):
        self.db = mock_db

    def can_user_create_comment(self, user_id: int, issue: Dict[str, Any]) -> bool:
        """Check if user can create comment on issue"""
        # For testing purposes, any authenticated user can comment
        return user_id is not None

    def can_user_edit_comment(self, user_id: int, comment: Dict[str, Any]) -> bool:
        """Check if user can edit comment (author only)"""
        return comment.get('created_by') == user_id

    def can_user_delete_comment(self, user_id: int, comment: Dict[str, Any]) -> bool:
        """Check if user can delete comment (author only)"""
        return comment.get('created_by') == user_id

    def get_comments_by_issue(self, issue_id: int) -> List[Dict[str, Any]]:
        """Get all comments for an issue"""
        return self.db.find('issue_comments', issue_id=issue_id)

    def format_comment_date(self, date: datetime) -> str:
        """Format comment date for display"""
        now = datetime.utcnow()
        diff = now - date

        if diff.days > 7:
            return date.strftime('%Y-%m-%d')
        elif diff.days > 0:
            return f"{diff.days} day(s) ago"
        elif diff.seconds >= 3600:
            hours = diff.seconds // 3600
            return f"{hours} hour(s) ago"
        elif diff.seconds >= 60:
            minutes = diff.seconds // 60
            return f"{minutes} minute(s) ago"
        else:
            return "Just now"


class MockUserService:
    """Mock user service for testing"""

    def __init__(self, mock_db):
        self.db = mock_db

    def get_user_by_username(self, username: str) -> Optional[Dict[str, Any]]:
        """Get user by username"""
        users = self.db.find('users', username=username)
        return users[0] if users else None

    def get_user_by_id(self, user_id: int) -> Optional[Dict[str, Any]]:
        """Get user by ID"""
        return self.db.get('users', user_id)

    def create_user(self, username: str, password: str, email: str = None) -> Dict[str, Any]:
        """Create a new user"""
        hashed_password = sha256(password.encode()).hexdigest()

        user_data = {
            'username': username,
            'password': hashed_password,
            'email': email or f"{username}@example.com",
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }

        return self.db.add('users', user_data)


def get_mock_services(mock_db):
    """Factory function to get all mock services"""
    return {
        'auth': MockAuthService(mock_db),
        'issue': MockIssueService(mock_db),
        'comment': MockCommentService(mock_db),
        'user': MockUserService(mock_db)
    }