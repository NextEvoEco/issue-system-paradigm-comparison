"""
Pytest Configuration and Fixtures
Provides test fixtures and configuration for pytest test framework.
"""

import pytest
import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from tests.mocks.database import MockDatabase, reset_mock_db, get_mock_db
from tests.mocks.services import (
    MockAuthService, MockIssueService, MockCommentService
)
from tests.mocks.middleware import (
    MockAuthMiddleware, MockErrorHandlingMiddleware,
    MockCORSMiddleware, MockRequest, MockResponse
)
from tests.mocks.app import MockFastAPI, get_mock_app, reset_mock_app


@pytest.fixture(scope="function")
def mock_db():
    """Provide a fresh mock database for each test"""
    reset_mock_db()
    db = get_mock_db()
    yield db
    # Cleanup after test
    db.clear_all()


@pytest.fixture(scope="function")
def mock_auth_service(mock_db):
    """Provide auth service with mock database"""
    return MockAuthService(mock_db)


@pytest.fixture(scope="function")
def mock_issue_service(mock_db):
    """Provide issue service with mock database"""
    return MockIssueService(mock_db)


@pytest.fixture(scope="function")
def mock_comment_service(mock_db):
    """Provide comment service with mock database"""
    return MockCommentService(mock_db)


@pytest.fixture(scope="function")
def mock_app(mock_db):
    """Provide mock FastAPI application"""
    reset_mock_app()
    app = get_mock_app()
    yield app
    # Cleanup after test
    reset_mock_app()


@pytest.fixture(scope="function")
def authenticated_request(mock_app):
    """
    Provide an authenticated request context
    Returns (user_id, session_token, headers)
    """
    # Create test user
    db = get_mock_db()
    user = db.create_user(
        username="testuser",
        password_hash="hashed_password"
    )

    # Create session
    from tests.mocks.services import MockAuthService
    auth_service = MockAuthService(db)
    session = auth_service.create_session(user['id'])

    headers = {
        'Authorization': f'Bearer {session["token"]}'
    }

    return user['id'], session['token'], headers


@pytest.fixture(scope="function")
def sample_issue(mock_db):
    """Create a sample issue for testing"""
    user = mock_db.create_user("testuser", "hashed_password")
    issue = mock_db.create_issue(
        title="Test Issue",
        description="This is a test issue",
        status="Open",
        priority="Medium",
        reporter_id=user['id']
    )
    return issue, user


@pytest.fixture(scope="function")
def sample_comment(mock_db, sample_issue):
    """Create a sample comment for testing"""
    issue, user = sample_issue
    comment = mock_db.create_comment(
        issue_id=issue['id'],
        user_id=user['id'],
        text="This is a test comment"
    )
    return comment, issue, user


# Pytest configuration
def pytest_configure(config):
    """Configure pytest markers"""
    config.addinivalue_line(
        "markers", "unit: Unit tests (fast, isolated)"
    )
    config.addinivalue_line(
        "markers", "integration: Integration tests (moderate, component interactions)"
    )
    config.addinivalue_line(
        "markers", "e2e: End-to-end tests (slow, complete workflows)"
    )
    config.addinivalue_line(
        "markers", "auth: Authentication-related tests"
    )
    config.addinivalue_line(
        "markers", "issue: Issue management tests"
    )
    config.addinivalue_line(
        "markers", "comment: Comment management tests"
    )


# Test discovery settings
python_files = ["test_*.py", "*_test.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]

# Test paths
testpaths = ["tests"]
