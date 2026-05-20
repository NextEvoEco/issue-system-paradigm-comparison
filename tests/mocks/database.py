"""
Mock Database Implementation
Provides in-memory database operations for testing without requiring real database connection.
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
import uuid


class MockDatabase:
    """In-memory mock database for testing"""

    def __init__(self):
        """Initialize mock database with in-memory storage"""
        self.users: Dict[int, Dict[str, Any]] = {}
        self.issues: Dict[int, Dict[str, Any]] = {}
        self.comments: Dict[int, Dict[str, Any]] = {}
        self.sessions: Dict[int, Dict[str, Any]] = {}

        # Auto-increment IDs
        self._user_id = 1
        self._issue_id = 1
        self._comment_id = 1
        self._session_id = 1

        # Transaction support
        self._transaction_active = False
        self._transaction_data: Dict[str, Dict] = {}

    def begin_transaction(self):
        """Begin a database transaction"""
        if self._transaction_active:
            raise RuntimeError("Transaction already active")
        self._transaction_active = True
        self._transaction_data = {
            'users': self.users.copy(),
            'issues': self.issues.copy(),
            'comments': self.comments.copy(),
            'sessions': self.sessions.copy(),
        }

    def commit_transaction(self):
        """Commit the current transaction"""
        if not self._transaction_active:
            raise RuntimeError("No active transaction")
        self._transaction_active = False
        self._transaction_data = {}

    def rollback_transaction(self):
        """Rollback the current transaction"""
        if not self._transaction_active:
            raise RuntimeError("No active transaction")
        self.users = self._transaction_data['users']
        self.issues = self._transaction_data['issues']
        self.comments = self._transaction_data['comments']
        self.sessions = self._transaction_data['sessions']
        self._transaction_active = False
        self._transaction_data = {}

    # User operations
    def create_user(self, username: str, password_hash: str) -> Dict[str, Any]:
        """Create a new user"""
        user_id = self._user_id
        self._user_id += 1

        user = {
            'id': user_id,
            'username': username,
            'password_hash': password_hash,
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow(),
        }
        self.users[user_id] = user
        return user.copy()

    def get_user_by_id(self, user_id: int) -> Optional[Dict[str, Any]]:
        """Get user by ID"""
        return self.users.get(user_id, None)

    def get_user_by_username(self, username: str) -> Optional[Dict[str, Any]]:
        """Get user by username"""
        for user in self.users.values():
            if user['username'] == username:
                return user.copy()
        return None

    def update_user(self, user_id: int, **kwargs) -> Optional[Dict[str, Any]]:
        """Update user fields"""
        user = self.users.get(user_id)
        if user:
            user.update(kwargs)
            user['updated_at'] = datetime.utcnow()
            return user.copy()
        return None

    def delete_user(self, user_id: int) -> bool:
        """Delete user by ID"""
        if user_id in self.users:
            del self.users[user_id]
            return True
        return False

    # Issue operations
    def create_issue(self, title: str, description: str, status: str,
                    priority: str, reporter_id: int, assignee_id: Optional[int] = None) -> Dict[str, Any]:
        """Create a new issue"""
        issue_id = self._issue_id
        self._issue_id += 1

        issue = {
            'id': issue_id,
            'title': title,
            'description': description,
            'status': status,
            'priority': priority,
            'reporter_id': reporter_id,
            'assignee_id': assignee_id,
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow(),
        }
        self.issues[issue_id] = issue
        return issue.copy()

    def get_issue_by_id(self, issue_id: int) -> Optional[Dict[str, Any]]:
        """Get issue by ID"""
        return self.issues.get(issue_id, None)

    def get_all_issues(self) -> List[Dict[str, Any]]:
        """Get all issues"""
        return [issue.copy() for issue in self.issues.values()]

    def filter_issues(self, status: Optional[str] = None,
                     search_term: Optional[str] = None) -> List[Dict[str, Any]]:
        """Filter issues by status and/or search term"""
        issues = list(self.issues.values())

        if status:
            issues = [i for i in issues if i['status'] == status]

        if search_term:
            search_lower = search_term.lower()
            issues = [i for i in issues if search_lower in i['title'].lower()]

        return [issue.copy() for issue in issues]

    def update_issue(self, issue_id: int, **kwargs) -> Optional[Dict[str, Any]]:
        """Update issue fields"""
        issue = self.issues.get(issue_id)
        if issue:
            issue.update(kwargs)
            issue['updated_at'] = datetime.utcnow()
            return issue.copy()
        return None

    def delete_issue(self, issue_id: int) -> bool:
        """Delete issue by ID (with cascade delete of comments)"""
        if issue_id in self.issues:
            # Cascade delete comments
            comments_to_delete = [
                cid for cid, comment in self.comments.items()
                if comment['issue_id'] == issue_id
            ]
            for cid in comments_to_delete:
                del self.comments[cid]

            del self.issues[issue_id]
            return True
        return False

    # Comment operations
    def create_comment(self, issue_id: int, user_id: int, text: str) -> Dict[str, Any]:
        """Create a new comment"""
        comment_id = self._comment_id
        self._comment_id += 1

        comment = {
            'id': comment_id,
            'issue_id': issue_id,
            'user_id': user_id,
            'text': text,
            'created_at': datetime.utcnow(),
        }
        self.comments[comment_id] = comment
        return comment.copy()

    def get_comments_by_issue_id(self, issue_id: int) -> List[Dict[str, Any]]:
        """Get all comments for an issue"""
        return [
            comment.copy()
            for comment in self.comments.values()
            if comment['issue_id'] == issue_id
        ]

    def delete_comment(self, comment_id: int) -> bool:
        """Delete comment by ID"""
        if comment_id in self.comments:
            del self.comments[comment_id]
            return True
        return False

    # Session operations
    def create_session(self, user_id: int, token: str,
                      expires_at: datetime) -> Dict[str, Any]:
        """Create a new session"""
        session_id = self._session_id
        self._session_id += 1

        session = {
            'id': session_id,
            'user_id': user_id,
            'token': token,
            'expires_at': expires_at,
            'created_at': datetime.utcnow(),
        }
        self.sessions[session_id] = session
        return session.copy()

    def get_session_by_token(self, token: str) -> Optional[Dict[str, Any]]:
        """Get session by token"""
        for session in self.sessions.values():
            if session['token'] == token:
                return session.copy()
        return None

    def delete_session(self, session_id: int) -> bool:
        """Delete session by ID"""
        if session_id in self.sessions:
            del self.sessions[session_id]
            return True
        return False

    def delete_sessions_by_user_id(self, user_id: int) -> int:
        """Delete all sessions for a user"""
        to_delete = [
            sid for sid, session in self.sessions.items()
            if session['user_id'] == user_id
        ]
        for sid in to_delete:
            del self.sessions[sid]
        return len(to_delete)

    def cleanup_expired_sessions(self) -> int:
        """Remove expired sessions"""
        now = datetime.utcnow()
        to_delete = [
            sid for sid, session in self.sessions.items()
            if session['expires_at'] < now
        ]
        for sid in to_delete:
            del self.sessions[sid]
        return len(to_delete)

    # Utility methods
    def clear_all(self):
        """Clear all data (for test cleanup)"""
        self.users.clear()
        self.issues.clear()
        self.comments.clear()
        self.sessions.clear()

    def count_users(self) -> int:
        """Count total users"""
        return len(self.users)

    def count_issues(self) -> int:
        """Count total issues"""
        return len(self.issues)

    def count_comments(self) -> int:
        """Count total comments"""
        return len(self.comments)

    def count_sessions(self) -> int:
        """Count total sessions"""
        return len(self.sessions)


# Global mock database instance
_mock_db = MockDatabase()


def get_mock_db() -> MockDatabase:
    """Get the global mock database instance"""
    return _mock_db


def reset_mock_db():
    """Reset the mock database to clean state"""
    global _mock_db
    _mock_db = MockDatabase()
