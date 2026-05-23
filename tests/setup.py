"""
Test Setup and Configuration

Provides test utilities, fixtures, and helper functions for the test suite.
This file ensures all tests can run with generated mocks without requiring source code.
"""

import pytest
from typing import Dict, Any
from tests.mocks.database import reset_mock_db, get_mock_db
from tests.mocks.app import get_mock_app, reset_mock_app
from tests.mocks.services import MockAuthService, MockValidationService


# ============== Test Fixtures ==============

@pytest.fixture(scope="function")
def clean_db():
    """Provide clean database for each test"""
    reset_mock_db()
    return get_mock_db()


@pytest.fixture(scope="function")
def mock_app(clean_db):
    """Provide fresh mock app for each test"""
    reset_mock_app()
    return get_mock_app()


@pytest.fixture(scope="function")
def auth_service(clean_db):
    """Provide auth service with clean database"""
    return MockAuthService(clean_db)


@pytest.fixture(scope="function")
def validation_service():
    """Provide validation service"""
    return MockValidationService()


# ============== Test Helper Functions ==============

def create_mock_user(db=None, username="testuser", password="password123"):
    """
    Create a mock user for testing

    Args:
        db: Mock database instance (creates new if None)
        username: Username for the test user
        password: Password for the test user

    Returns:
        dict: Created user data
    """
    if db is None:
        db = get_mock_db()

    auth_service = MockAuthService(db)
    user = auth_service.register_user(username, password)
    return user


def create_mock_issue(db, title, description="Test description", status="Open",
                     priority="Medium", reporter_id=None, assignee_id=None):
    """
    Create a mock issue for testing

    Args:
        db: Mock database instance
        title: Issue title
        description: Issue description
        status: Issue status
        priority: Issue priority
        reporter_id: Reporter user ID
        assignee_id: Assignee user ID (optional)

    Returns:
        dict: Created issue data
    """
    if reporter_id is None:
        # Create a default user if none provided
        reporter = create_mock_user(db)
        reporter_id = reporter['id']

    issue = db.create_issue(
        title=title,
        description=description,
        status=status,
        priority=priority,
        reporter_id=reporter_id,
        assignee_id=assignee_id
    )
    return issue


def create_mock_comment(db, issue_id, user_id, text="Test comment"):
    """
    Create a mock comment for testing

    Args:
        db: Mock database instance
        issue_id: Issue ID
        user_id: User ID
        text: Comment text

    Returns:
        dict: Created comment data
    """
    comment = db.create_comment(
        issue_id=issue_id,
        user_id=user_id,
        text=text
    )
    return comment


def assert_valid_response(response, expected_status=200):
    """
    Assert that response is valid and has expected status

    Args:
        response: Mock response object
        expected_status: Expected HTTP status code

    Raises:
        AssertionError: If response is invalid
    """
    assert response is not None, "Response should not be None"
    assert hasattr(response, 'status_code'), "Response should have status_code"
    assert response.status_code == expected_status, f"Expected status {expected_status}, got {response.status_code}"


def assert_valid_error_response(response, expected_status):
    """
    Assert that error response is properly formatted

    Args:
        response: Mock response object
        expected_status: Expected HTTP error status code

    Raises:
        AssertionError: If error response is invalid
    """
    assert_valid_response(response, expected_status)
    assert hasattr(response, 'json_data'), "Error response should have json_data"
    assert 'error' in response.json_data, "Error response should contain 'error' field"
    assert 'code' in response.json_data, "Error response should contain 'code' field"


# ============== Test Data Generators ==============

def generate_valid_user_data(index=0):
    """Generate valid user data for testing"""
    return {
        "username": f"testuser{index}",
        "password": "password123"
    }


def generate_valid_issue_data(index=0):
    """Generate valid issue data for testing"""
    return {
        "title": f"Test Issue {index}",
        "description": f"Test description {index}",
        "status": "Open",
        "priority": "Medium"
    }


def generate_valid_comment_data(index=0):
    """Generate valid comment data for testing"""
    return {
        "text": f"Test comment {index}"
    }


# ============== Test Assertions ==============

class TestAssertions:
    """Custom assertion helpers for testing"""

    @staticmethod
    def assert_user_valid(user, expected_username=None):
        """Assert user object is valid"""
        assert user is not None, "User should not be None"
        assert 'id' in user, "User should have ID"
        assert 'username' in user, "User should have username"
        assert 'password_hash' in user, "User should have password_hash"
        assert 'password' not in user, "User should not expose plain password"

        if expected_username:
            assert user['username'] == expected_username

    @staticmethod
    def assert_issue_valid(issue, expected_title=None):
        """Assert issue object is valid"""
        assert issue is not None, "Issue should not be None"
        assert 'id' in issue, "Issue should have ID"
        assert 'title' in issue, "Issue should have title"
        assert 'status' in issue, "Issue should have status"
        assert 'priority' in issue, "Issue should have priority"
        assert 'reporter_id' in issue, "Issue should have reporter_id"

        if expected_title:
            assert issue['title'] == expected_title

    @staticmethod
    def assert_comment_valid(comment, expected_text=None):
        """Assert comment object is valid"""
        assert comment is not None, "Comment should not be None"
        assert 'id' in comment, "Comment should have ID"
        assert 'issue_id' in comment, "Comment should have issue_id"
        assert 'user_id' in comment, "Comment should have user_id"
        assert 'text' in comment, "Comment should have text"

        if expected_text:
            assert comment['text'] == expected_text

    @staticmethod
    def assert_session_valid(session):
        """Assert session object is valid"""
        assert session is not None, "Session should not be None"
        assert 'id' in session, "Session should have ID"
        assert 'user_id' in session, "Session should have user_id"
        assert 'token' in session, "Session should have token"
        assert 'expires_at' in session, "Session should have expires_at"
        assert len(session['token']) >= 32, "Session token should be at least 32 characters"


# ============== Performance Utilities ==============

class Timer:
    """Simple timer for measuring test execution time"""

    def __init__(self):
        self.start_time = None
        self.end_time = None

    def start(self):
        """Start the timer"""
        import time
        self.start_time = time.time()

    def stop(self):
        """Stop the timer"""
        import time
        self.end_time = time.time()

    def elapsed_ms(self) -> float:
        """Get elapsed time in milliseconds"""
        if self.start_time and self.end_time:
            return (self.end_time - self.start_time) * 1000
        return 0.0


def assert_unit_test_speed(elapsed_ms: float, max_ms: float = 100):
    """
    Assert that unit test completes within expected time

    Args:
        elapsed_ms: Actual execution time in milliseconds
        max_ms: Maximum allowed time in milliseconds (default: 100ms for unit tests)
    """
    assert elapsed_ms < max_ms, f"Unit test too slow: {elapsed_ms}ms > {max_ms}ms"


def assert_integration_test_speed(elapsed_ms: float, max_ms: float = 5000):
    """
    Assert that integration test completes within expected time

    Args:
        elapsed_ms: Actual execution time in milliseconds
        max_ms: Maximum allowed time in milliseconds (default: 5000ms for integration tests)
    """
    assert elapsed_ms < max_ms, f"Integration test too slow: {elapsed_ms}ms > {max_ms}ms"


# ============== Mock Verification ==============

def verify_mock_completeness():
    """
    Verify that all required mock components are available

    Returns:
        dict: Verification results
    """
    results = {
        'database': False,
        'services': False,
        'middleware': False,
        'app': False,
        'all_available': False
    }

    try:
        from tests.mocks.database import MockDatabase
        results['database'] = True
    except ImportError:
        pass

    try:
        from tests.mocks.services import MockAuthService, MockIssueService, MockCommentService
        results['services'] = True
    except ImportError:
        pass

    try:
        from tests.mocks.middleware import MockRequest, MockResponse, MockAuthMiddleware
        results['middleware'] = True
    except ImportError:
        pass

    try:
        from tests.mocks.app import MockFastAPI
        results['app'] = True
    except ImportError:
        pass

    results['all_available'] = all([
        results['database'],
        results['services'],
        results['middleware'],
        results['app']
    ])

    return results


# ============== Configuration ==============

class TestConfig:
    """Test configuration constants"""

    # Test execution time limits
    UNIT_TEST_MAX_TIME_MS = 100
    INTEGRATION_TEST_MAX_TIME_MS = 5000
    E2E_TEST_MAX_TIME_MS = 30000

    # Test data limits
    MAX_ISSUES_PER_TEST = 100
    MAX_COMMENTS_PER_TEST = 50
    MAX_USERS_PER_TEST = 20

    # Pagination defaults
    DEFAULT_PAGE_SIZE = 20
    MAX_PAGE_SIZE = 100


# ============== Setup Validation ==============

def validate_test_environment():
    """
    Validate that the test environment is properly configured

    Returns:
        tuple: (is_valid, error_message)
    """
    try:
        # Check mock availability
        mock_results = verify_mock_completeness()
        if not mock_results['all_available']:
            missing = [k for k, v in mock_results.items() if not v and k != 'all_available']
            return False, f"Missing mock components: {', '.join(missing)}"

        # Check test framework
        import pytest
        if not hasattr(pytest, 'fixture'):
            return False, "Pytest fixtures not available"

        return True, None

    except Exception as e:
        return False, f"Test environment validation failed: {str(e)}"


# Auto-validate on import
_is_valid, _error = validate_test_environment()
if not _is_valid:
    import warnings
    warnings.warn(f"Test environment validation issue: {_error}")