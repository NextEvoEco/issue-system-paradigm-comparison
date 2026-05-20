"""
Backend Test Setup

Configures the test environment for Pytest backend tests.
"""

import pytest
from datetime import datetime

# Import all mock modules
from mocks.database import (
    MockDatabase,
    get_mock_db,
    reset_mock_db,
    clear_mock_db,
    User,
    Issue,
    Comment,
    Session
)
from mocks.services import (
    MockAuthService,
    MockIssueService,
    MockCommentService,
    get_mock_auth_service,
    get_mock_issue_service,
    get_mock_comment_service,
    reset_mock_services
)
from mocks.middleware import (
    MockAuthMiddleware,
    MockErrorHandlerMiddleware,
    MockValidationMiddleware,
    MockCORSMiddleware,
    get_mock_auth_middleware,
    get_mock_error_handler,
    reset_mock_middleware
)
from mocks.app import (
    MockFastAPIApp,
    MockRequest,
    MockResponse,
    get_mock_app,
    reset_mock_app
)


# Pytest fixtures
@pytest.fixture(autouse=True)
def reset_mocks():
    """Reset all mocks before each test"""
    yield
    reset_mock_app()


@pytest.fixture
def mock_db():
    """Get a fresh mock database instance"""
    db = get_mock_db()
    db.reset()
    return db


@pytest.fixture
def mock_auth_service():
    """Get a fresh mock auth service instance"""
    reset_mock_services()
    return get_mock_auth_service()


@pytest.fixture
def mock_issue_service():
    """Get a fresh mock issue service instance"""
    reset_mock_services()
    return get_mock_issue_service()


@pytest.fixture
def mock_comment_service():
    """Get a fresh mock comment service instance"""
    reset_mock_services()
    return get_mock_comment_service()


@pytest.fixture
def mock_app():
    """Get a fresh mock app instance"""
    reset_mock_app()
    return get_mock_app()


@pytest.fixture
def authenticated_user(mock_db, mock_auth_service):
    """Create and authenticate a test user"""
    user = mock_db.get_user_by_username('testuser')
    token = 'mock-test-token-123'
    mock_auth_service.set_current_user(user)
    return {'user': user, 'token': token}


@pytest.fixture
def sample_issue(mock_db):
    """Get a sample issue for testing"""
    return mock_db.get_issue(1)


@pytest.fixture
def sample_comment(mock_db):
    """Get a sample comment for testing"""
    return mock_db.get_comment(1)


# Helper functions for tests
def create_test_user(username: str = 'testuser', password: str = 'password123') -> User:
    """Create a test user"""
    db = get_mock_db()
    password_hash = db.hash_password(password)
    return db.create_user(username, password_hash)


def create_test_issue(
    title: str = 'Test Issue',
    reporter_id: int = 1,
    **kwargs
) -> Issue:
    """Create a test issue"""
    db = get_mock_db()
    return db.create_issue(title, reporter_id, **kwargs)


def create_test_comment(
    issue_id: int = 1,
    user_id: int = 1,
    content: str = 'Test comment'
) -> Comment:
    """Create a test comment"""
    db = get_mock_db()
    return db.create_comment(issue_id, user_id, content)


def create_test_session(user_id: int = 1) -> Session:
    """Create a test session"""
    db = get_mock_db()
    return db.create_session(user_id)


def make_mock_request(
    method: str,
    path: str,
    headers: dict = None,
    body: dict = None,
    params: dict = None,
    query_params: dict = None
) -> MockRequest:
    """Create a mock request object"""
    return MockRequest(
        method=method,
        path=path,
        headers=headers or {},
        body=body,
        params=params or {},
        query_params=query_params or {}
    )


# Export for use in tests
__all__ = [
    # Database
    'MockDatabase',
    'get_mock_db',
    'reset_mock_db',
    'clear_mock_db',
    'User',
    'Issue',
    'Comment',
    'Session',
    # Services
    'MockAuthService',
    'MockIssueService',
    'MockCommentService',
    'get_mock_auth_service',
    'get_mock_issue_service',
    'get_mock_comment_service',
    'reset_mock_services',
    # Middleware
    'MockAuthMiddleware',
    'MockErrorHandlerMiddleware',
    'MockValidationMiddleware',
    'MockCORSMiddleware',
    'get_mock_auth_middleware',
    'get_mock_error_handler',
    'reset_mock_middleware',
    # App
    'MockFastAPIApp',
    'MockRequest',
    'MockResponse',
    'get_mock_app',
    'reset_mock_app',
    # Helper functions
    'create_test_user',
    'create_test_issue',
    'create_test_comment',
    'create_test_session',
    'make_mock_request',
]
