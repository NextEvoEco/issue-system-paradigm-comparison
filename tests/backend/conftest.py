"""
Pytest Configuration and Setup for Backend Tests
"""

import pytest
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from tests.backend.mocks.database import get_mock_db, reset_mock_db
from tests.backend.mocks.services import get_mock_services
from tests.backend.mocks.app import get_mock_app, reset_mock_app
from tests.backend.mocks.middleware import MockRequest


@pytest.fixture(scope="function")
def mock_db():
    """Fixture providing fresh mock database for each test"""
    reset_mock_db()
    return get_mock_db()


@pytest.fixture(scope="function")
def mock_services(mock_db):
    """Fixture providing mock services with fresh database"""
    return get_mock_services(mock_db)


@pytest.fixture(scope="function")
def mock_app(mock_services):
    """Fixture providing fresh mock app for each test with consistent services"""
    reset_mock_app()
    app = get_mock_app()
    # Use the same services instance to ensure session consistency
    app.services = mock_services
    app.auth_middleware.auth_service = mock_services['auth']
    return app


@pytest.fixture(scope="function")
def authenticated_request():
    """Fixture providing authenticated request"""
    request = MockRequest()
    request.method = "GET"
    request.url = "/api/issues"
    request.headers = {
        'Authorization': 'Bearer valid_token_123',
        'Content-Type': 'application/json'
    }

    return request


@pytest.fixture(scope="function")
def unauthenticated_request():
    """Fixture providing unauthenticated request"""
    request = MockRequest()
    request.method = "GET"
    request.url = "/api/issues"
    request.headers = {
        'Content-Type': 'application/json'
    }

    return request


@pytest.fixture(scope="session")
def sample_user_data():
    """Fixture providing sample user data"""
    return {
        'username': 'testuser',
        'password': 'Test1234',
        'email': 'test@example.com'
    }


@pytest.fixture(scope="session")
def sample_issue_data():
    """Fixture providing sample issue data"""
    return {
        'title': 'Test Issue',
        'description': 'This is a test issue',
        'status': 'open'
    }


@pytest.fixture(scope="session")
def sample_comment_data():
    """Fixture providing sample comment data"""
    return {
        'content': 'This is a test comment'
    }


def pytest_configure(config):
    """Pytest configuration hook"""
    config.addinivalue_line(
        "markers", "unit: Unit test markers"
    )
    config.addinivalue_line(
        "markers", "integration: Integration test markers"
    )
    config.addinivalue_line(
        "markers", "e2e: End-to-end test markers"
    )