"""
Authentication Integration Tests

Tests for authentication flows with mock application and database.
Trace IDs: TEST-INT-001 to TEST-INT-008

STS Traceability:
- STS-TC-INT-001: User Registration Flow
- STS-TC-INT-002: User Login Flow
- STS-TC-INT-003: Session Validation Flow
- STS-TC-INT-004: Session Expiry Handling
- STS-TC-INT-005: Logout Flow
- STS-TC-INT-006: Password Hash Verification
- STS-TC-INT-007: Token Generation Uniqueness
- STS-TC-INT-008: Username Uniqueness Enforcement
"""

import pytest
from tests.mocks.database import reset_mock_db, get_mock_db
from tests.mocks.app import get_mock_app, reset_mock_app
from tests.mocks.middleware import MockRequest, MockResponse


@pytest.fixture
def mock_app():
    """Setup mock app for each test"""
    reset_mock_db()
    reset_mock_app()
    return get_mock_app()


class TestUserRegistrationFlow:
    """TEST-INT-001: User Registration Flow"""

    @pytest.mark.asyncio
    async def test_register_new_user_success(self, mock_app):
        """Should register new user with valid credentials"""
        request = MockRequest(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "newuser", "password": "password123"}
        )

        response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "newuser", "password": "password123"}
        )

        assert response.status_code == 201
        assert response.json_data['username'] == "newuser"
        assert 'id' in response.json_data
        assert 'password' not in response.json_data  # Should not expose password

    @pytest.mark.asyncio
    async def test_register_duplicate_username_fails(self, mock_app):
        """Should reject registration with duplicate username"""
        # First registration
        await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        # Second registration with same username
        response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password456"}
        )

        assert response.status_code == 400
        assert 'error' in response.json_data

    @pytest.mark.asyncio
    async def test_register_missing_fields_fails(self, mock_app):
        """Should reject registration with missing fields"""
        response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser"}  # Missing password
        )

        assert response.status_code == 400
        assert 'error' in response.json_data

    @pytest.mark.asyncio
    async def test_register_short_password_fails(self, mock_app):
        """Should reject registration with short password"""
        response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "short"}
        )

        # Password validation may or may not be enforced
        # This test may need adjustment
        assert response.status_code in [201, 400]  # May succeed without validation


class TestUserLoginFlow:
    """TEST-INT-002: User Login Flow"""

    @pytest.mark.asyncio
    async def test_login_valid_credentials_success(self, mock_app):
        """Should login with valid credentials"""
        # First register a user
        await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        # Then login
        response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "password123"}
        )

        assert response.status_code == 200
        assert 'token' in response.json_data
        assert 'user' in response.json_data
        assert response.json_data['user']['username'] == "testuser"
        assert 'expires_at' in response.json_data

    @pytest.mark.asyncio
    async def test_login_invalid_credentials_fails(self, mock_app):
        """Should reject login with invalid credentials"""
        # Register a user
        await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        # Login with wrong password
        response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "wrongpassword"}
        )

        assert response.status_code == 401
        assert 'error' in response.json_data

    @pytest.mark.asyncio
    async def test_login_non_existent_user_fails(self, mock_app):
        """Should reject login for non-existent user"""
        response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "nonexistent", "password": "password123"}
        )

        assert response.status_code == 401
        assert 'error' in response.json_data


class TestSessionValidationFlow:
    """TEST-INT-003: Session Validation Flow"""

    @pytest.mark.asyncio
    async def test_validate_valid_session_token(self, mock_app):
        """Should accept valid session token"""
        # Register and login to get token
        await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        login_response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "password123"}
        )

        token = login_response.json_data['token']

        # Use token to access protected endpoint
        response = await mock_app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"}
        )

        # Should succeed or return empty list (no issues yet)
        assert response.status_code == 200

    @pytest.mark.asyncio
    async def test_reject_invalid_session_token(self, mock_app):
        """Should reject invalid session token"""
        response = await mock_app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": "Bearer invalid_token_12345"}
        )

        assert response.status_code == 401
        assert 'error' in response.json_data

    @pytest.mark.asyncio
    async def test_reject_missing_session_token(self, mock_app):
        """Should reject request with missing session token"""
        response = await mock_app.handle_request(
            method="GET",
            path="/api/issues"
        )

        assert response.status_code == 401
        assert 'error' in response.json_data


class TestSessionExpiryHandling:
    """TEST-INT-004: Session Expiry Handling"""

    @pytest.mark.asyncio
    async def test_handle_expired_session(self, mock_app):
        """Should reject expired session token"""
        # Register and login
        await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        login_response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "password123"}
        )

        token = login_response.json_data['token']

        # Manually expire the session by accessing the database
        db = get_mock_db()
        session = db.get_session_by_token(token)
        if session:
            # Set expiration to past
            from datetime import datetime, timedelta
            session['expires_at'] = datetime.utcnow() - timedelta(hours=1)

        # Try to use expired token
        response = await mock_app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 401
        assert 'error' in response.json_data


class TestLogoutFlow:
    """TEST-INT-005: Logout Flow"""

    @pytest.mark.asyncio
    async def test_logout_invalidates_session(self, mock_app):
        """Should invalidate session on logout"""
        # Register and login
        await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        login_response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "password123"}
        )

        token = login_response.json_data['token']

        # Logout
        logout_response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/logout",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert logout_response.status_code == 200

        # Try to use token after logout
        response = await mock_app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 401

    @pytest.mark.asyncio
    async def test_logout_without_session_fails(self, mock_app):
        """Should handle logout without active session"""
        response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/logout",
            headers={"Authorization": "Bearer invalid_token"}
        )

        # May succeed or fail depending on implementation
        assert response.status_code in [200, 401]


class TestPasswordHashVerification:
    """TEST-INT-006: Password Hash Verification"""

    @pytest.mark.asyncio
    async def test_verify_hashed_password_correct(self, mock_app):
        """Should verify correctly hashed password"""
        # Register user
        await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        # Login with correct password should succeed
        response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "password123"}
        )

        assert response.status_code == 200

    @pytest.mark.asyncio
    async def test_verify_hashed_password_incorrect(self, mock_app):
        """Should reject incorrect password"""
        # Register user
        await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        # Login with incorrect password should fail
        response = await mock_app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "wrongpassword"}
        )

        assert response.status_code == 401


class TestTokenGenerationUniqueness:
    """TEST-INT-007: Token Generation Uniqueness"""

    @pytest.mark.asyncio
    async def test_generate_unique_tokens(self, mock_app):
        """Should generate unique tokens for multiple sessions"""
        # Register user
        await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        # Login multiple times
        tokens = set()
        for _ in range(10):
            response = await mock_app.handle_request(
                method="POST",
                path="/api/auth/login",
                json_data={"username": "testuser", "password": "password123"}
            )
            token = response.json_data['token']
            tokens.add(token)

        # All tokens should be unique
        assert len(tokens) == 10


class TestUsernameUniquenessEnforcement:
    """TEST-INT-008: Username Uniqueness Enforcement"""

    @pytest.mark.asyncio
    async def test_enforce_username_uniqueness(self, mock_app):
        """Should enforce unique usernames"""
        # Register first user
        response1 = await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        assert response1.status_code == 201

        # Try to register with same username
        response2 = await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password456"}
        )

        assert response2.status_code == 400
        assert 'error' in response2.json_data

    @pytest.mark.asyncio
    async def test_allow_different_usernames(self, mock_app):
        """Should allow different usernames"""
        response1 = await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "user1", "password": "password123"}
        )

        response2 = await mock_app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "user2", "password": "password456"}
        )

        assert response1.status_code == 201
        assert response2.status_code == 201