"""
Mock Middleware for Backend Tests

This module provides mock middleware implementations
to ensure tests can run without requiring actual FastAPI middleware.
"""

from typing import Optional, Callable
from functools import wraps
from unittest.mock import Mock

from .database import User, Session
from .services import MockAuthService


class MockAuthMiddleware:
    """Mock authentication middleware"""

    def __init__(self, auth_service: Optional[MockAuthService] = None):
        self.auth_service = auth_service
        self._current_user: Optional[User] = None
        self._current_token: Optional[str] = None

    def set_auth_service(self, auth_service: MockAuthService):
        """Set the auth service to use for validation"""
        self.auth_service = auth_service

    def authenticate(self, token: str) -> Optional[User]:
        """Authenticate a request by token"""
        if not self.auth_service:
            return None

        user = self.auth_service.validate_session(token)
        if user:
            self._current_user = user
            self._current_token = token
        return user

    def get_current_user(self) -> Optional[User]:
        """Get the currently authenticated user"""
        return self._current_user

    def set_current_user(self, user: Optional[User]):
        """Set the current authenticated user (for testing)"""
        self._current_user = user

    def require_auth(self, func: Callable) -> Callable:
        """Decorator that requires authentication"""
        @wraps(func)
        def wrapper(*args, **kwargs):
            if not self._current_user:
                raise PermissionError("Authentication required")
            return func(*args, **kwargs)
        return wrapper

    def reset(self):
        """Reset middleware state"""
        self._current_user = None
        self._current_token = None


class MockErrorHandlerMiddleware:
    """Mock error handler middleware"""

    def __init__(self):
        self._errors: list = []

    def handle_error(
        self,
        error: Exception,
        status_code: int = 500
    ) -> dict:
        """Handle an error and return a response dict"""
        error_response = {
            "error": {
                "message": str(error),
                "type": type(error).__name__,
                "status_code": status_code
            }
        }
        self._errors.append(error_response)
        return error_response

    def get_errors(self) -> list:
        """Get all recorded errors"""
        return self._errors

    def clear_errors(self):
        """Clear recorded errors"""
        self._errors.clear()

    def reset(self):
        """Reset middleware state"""
        self._errors.clear()


class MockValidationMiddleware:
    """Mock validation middleware"""

    @staticmethod
    def validate_username(username: str) -> tuple[bool, Optional[str]]:
        """Validate username format"""
        if not username:
            return False, "Username is required"
        if len(username) < 3:
            return False, "Username must be at least 3 characters"
        if len(username) > 50:
            return False, "Username must be at most 50 characters"
        if not username.isalnum():
            return False, "Username must be alphanumeric"
        return True, None

    @staticmethod
    def validate_password(password: str) -> tuple[bool, Optional[str]]:
        """Validate password format"""
        if not password:
            return False, "Password is required"
        if len(password) < 8:
            return False, "Password must be at least 8 characters"
        return True, None

    @staticmethod
    def validate_issue_title(title: str) -> tuple[bool, Optional[str]]:
        """Validate issue title"""
        if not title or not title.strip():
            return False, "Title is required"
        if len(title) > 200:
            return False, "Title must be at most 200 characters"
        return True, None

    @staticmethod
    def validate_issue_status(status: str) -> tuple[bool, Optional[str]]:
        """Validate issue status"""
        valid_statuses = ['Open', 'In Progress', 'Done']
        if status not in valid_statuses:
            return False, f"Status must be one of: {', '.join(valid_statuses)}"
        return True, None

    @staticmethod
    def validate_issue_priority(priority: str) -> tuple[bool, Optional[str]]:
        """Validate issue priority"""
        valid_priorities = ['Low', 'Medium', 'High']
        if priority not in valid_priorities:
            return False, f"Priority must be one of: {', '.join(valid_priorities)}"
        return True, None


class MockCORSMiddleware:
    """Mock CORS middleware for testing"""

    def __init__(self):
        self.allowed_origins = ["http://localhost:5173"]
        self.allowed_methods = ["GET", "POST", "PUT", "DELETE", "OPTIONS"]
        self.allowed_headers = ["*"]

    def is_origin_allowed(self, origin: str) -> bool:
        """Check if origin is allowed"""
        return origin in self.allowed_origins or self.allowed_headers == ["*"]

    def is_method_allowed(self, method: str) -> bool:
        """Check if method is allowed"""
        return method.upper() in self.allowed_methods


# Global middleware instances
_mock_auth_middleware: Optional[MockAuthMiddleware] = None
_mock_error_handler: Optional[MockErrorHandlerMiddleware] = None


def get_mock_auth_middleware() -> MockAuthMiddleware:
    """Get or create the global mock auth middleware"""
    global _mock_auth_middleware
    if _mock_auth_middleware is None:
        _mock_auth_middleware = MockAuthMiddleware()
    return _mock_auth_middleware


def get_mock_error_handler() -> MockErrorHandlerMiddleware:
    """Get or create the global mock error handler"""
    global _mock_error_handler
    if _mock_error_handler is None:
        _mock_error_handler = MockErrorHandlerMiddleware()
    return _mock_error_handler


def reset_mock_middleware():
    """Reset all mock middleware"""
    global _mock_auth_middleware, _mock_error_handler
    if _mock_auth_middleware:
        _mock_auth_middleware.reset()
    if _mock_error_handler:
        _mock_error_handler.reset()
