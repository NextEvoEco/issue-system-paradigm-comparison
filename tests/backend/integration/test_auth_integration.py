"""
Integration Tests for Authentication API Endpoints
Trace IDs: TEST-BE-INT-001, TEST-BE-INT-002, TEST-BE-INT-003

Corresponds to STS-TC-INT-001, STS-TC-INT-002, STS-TC-INT-003
"""

import pytest
from tests.backend.mocks.middleware import MockRequest, MockResponse


# TEST-BE-INT-001: User Registration Integration Flow (STS-TC-INT-001)
@pytest.mark.integration
async def test_user_registration_success(mock_app):
    """Test successful user registration flow"""
    # Create registration request
    request = MockRequest()
    request.method = "POST"
    request.url = "/api/auth/register"
    request.body = {
        'username': 'newuser',
        'password': 'Pass1234',
        'email': 'newuser@example.com'
    }

    # Call the endpoint
    response = await mock_app.call_route("/api/auth/register", "POST", request)

    # Verify response
    assert response.status_code == 201
    assert 'id' in response.content
    assert response.content['username'] == 'newuser'
    assert response.content['email'] == 'newuser@example.com'
    assert 'created_at' in response.content


@pytest.mark.integration
async def test_user_registration_duplicate_username(mock_app, mock_db):
    """Test user registration with duplicate username"""
    # Add existing user
    mock_db.add('users', {
        'username': 'existinguser',
        'password': 'hashed',
        'email': 'existing@example.com'
    })

    # Try to register with same username
    request = MockRequest()
    request.method = "POST"
    request.url = "/api/auth/register"
    request.body = {
        'username': 'existinguser',
        'password': 'Pass1234',
        'email': 'another@example.com'
    }

    response = await mock_app.call_route("/api/auth/register", "POST", request)

    # Should fail with username exists error
    assert response.status_code == 400
    assert 'error' in response.content
    assert 'already exists' in response.content['error']


@pytest.mark.integration
async def test_user_registration_invalid_data(mock_app):
    """Test user registration with invalid data"""
    # Test with too short username
    request = MockRequest()
    request.method = "POST"
    request.url = "/api/auth/register"
    request.body = {
        'username': 'ab',  # Too short
        'password': 'Pass1234'
    }

    response = await mock_app.call_route("/api/auth/register", "POST", request)

    assert response.status_code == 400
    assert 'error' in response.content


# TEST-BE-INT-002: User Login Authentication Flow (STS-TC-INT-002)
@pytest.mark.integration
async def test_user_login_success(mock_app, mock_db):
    """Test successful user login flow"""
    # Create user
    user = mock_db.add('users', {
        'username': 'testuser',
        'password': 'hashed_pass123',  # Pre-hashed
        'email': 'test@example.com'
    })

    # Login with correct credentials
    request = MockRequest()
    request.method = "POST"
    request.url = "/api/auth/login"
    request.body = {
        'username': 'testuser',
        'password': 'pass123'  # Will be hashed and compared
    }

    # Mock password hashing to match our test
    from tests.backend.mocks.services import MockAuthService
    original_hash = MockAuthService.hash_password

    def mock_hash(self, password):
        return 'hashed_' + password

    MockAuthService.hash_password = mock_hash

    response = await mock_app.call_route("/api/auth/login", "POST", request)

    # Restore original method
    MockAuthService.hash_password = original_hash

    # Verify successful login
    assert response.status_code == 200
    assert 'token' in response.content
    assert 'user' in response.content
    assert response.content['user']['username'] == 'testuser'
    assert 'expires_at' in response.content


@pytest.mark.integration
async def test_user_login_invalid_credentials(mock_app, mock_db):
    """Test user login with invalid credentials"""
    # Create user
    mock_db.add('users', {
        'username': 'testuser',
        'password': 'correct_hash',
        'email': 'test@example.com'
    })

    # Try to login with wrong password
    request = MockRequest()
    request.method = "POST"
    request.url = "/api/auth/login"
    request.body = {
        'username': 'testuser',
        'password': 'wrongpassword'
    }

    response = await mock_app.call_route("/api/auth/login", "POST", request)

    # Should fail with invalid credentials
    assert response.status_code == 401
    assert 'error' in response.content
    assert 'Invalid credentials' in response.content['error']


@pytest.mark.integration
async def test_user_login_nonexistent_user(mock_app):
    """Test user login with non-existent user"""
    request = MockRequest()
    request.method = "POST"
    request.url = "/api/auth/login"
    request.body = {
        'username': 'nonexistent',
        'password': 'Pass1234'
    }

    response = await mock_app.call_route("/api/auth/login", "POST", request)

    # Should fail with invalid credentials
    assert response.status_code == 401
    assert 'error' in response.content


# TEST-BE-INT-003: Session Validation Middleware (STS-TC-INT-003)
@pytest.mark.integration
async def test_session_validation_valid_token(mock_app, mock_services):
    """Test session validation with valid token"""
    # Create user and session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Create authenticated request
    request = MockRequest()
    request.method = "GET"
    request.url = "/api/auth/validate"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }

    response = await mock_app.call_route("/api/auth/validate", "GET", request)

    # Should validate successfully
    assert response.status_code == 200
    assert response.content['valid'] == True
    assert 'user' in response.content
    assert response.content['user']['username'] == 'testuser'


@pytest.mark.integration
async def test_session_validation_no_token(mock_app):
    """Test session validation without token"""
    request = MockRequest()
    request.method = "GET"
    request.url = "/api/auth/validate"
    request.headers = {}  # No Authorization header

    response = await mock_app.call_route("/api/auth/validate", "GET", request)

    # Should fail without token
    assert response.status_code == 401
    assert response.content['valid'] == False


@pytest.mark.integration
async def test_session_validation_invalid_token(mock_app):
    """Test session validation with invalid token"""
    request = MockRequest()
    request.method = "GET"
    request.url = "/api/auth/validate"
    request.headers = {
        'Authorization': 'Bearer invalid_token_12345'
    }

    response = await mock_app.call_route("/api/auth/validate", "GET", request)

    # Should fail with invalid token
    assert response.status_code == 401
    assert response.content['valid'] == False


@pytest.mark.integration
async def test_session_validation_expired_token(mock_app, mock_services):
    """Test session validation with expired token"""
    # Create user and expired session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Manually expire the session
    from datetime import datetime, timedelta
    mock_services['auth'].current_sessions[session['token']]['expires_at'] = \
        datetime.utcnow() - timedelta(hours=1)

    # Try to validate expired token
    request = MockRequest()
    request.method = "GET"
    request.url = "/api/auth/validate"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }

    response = await mock_app.call_route("/api/auth/validate", "GET", request)

    # Should fail with expired token
    assert response.status_code == 401
    assert response.content['valid'] == False


@pytest.mark.integration
async def test_logout_destroys_session(mock_app, mock_services):
    """Test that logout destroys session"""
    # Create user and session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Logout
    request = MockRequest()
    request.method = "POST"
    request.url = "/api/auth/logout"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }

    response = await mock_app.call_route("/api/auth/logout", "POST", request)

    # Should logout successfully
    assert response.status_code == 200
    assert 'message' in response.content

    # Verify session is destroyed
    assert session['token'] not in mock_services['auth'].current_sessions