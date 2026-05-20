"""
Integration Tests for Authentication Flow
Trace IDs: STS-TC-INT-001, STS-TC-INT-002, STS-TC-INT-003
"""

import pytest
from tests.mocks.app import get_mock_app, reset_mock_app


@pytest.mark.integration
@pytest.mark.auth
class TestUserRegistrationFlow:
    """STS-TC-INT-001: User Registration Flow Integration"""

    @pytest.mark.asyncio
    async def test_complete_registration_flow(self, mock_app):
        """Verify complete user registration flow from API request to database persistence"""
        reset_mock_app()
        app = get_mock_app()

        # Send registration request
        response = await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        # Verify API accepts valid registration data
        assert response.status_code == 201
        assert "id" in response.json_data
        assert "username" in response.json_data

        # Verify user record exists in database
        user = app.db.get_user_by_username("testuser")
        assert user is not None
        assert user["username"] == "testuser"

        # Verify password is hashed (not stored as plain text)
        assert user["password_hash"] != "TestPassword123!"
        assert len(user["password_hash"]) > 20

        # Verify response does not include password
        assert "password_hash" not in response.json_data
        assert "password" not in response.json_data

    @pytest.mark.asyncio
    async def test_duplicate_registration_fails(self, mock_app):
        """Verify duplicate username registration fails with 400 status"""
        reset_mock_app()
        app = get_mock_app()

        # Register first user
        response1 = await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )
        assert response1.status_code == 201

        # Attempt to register same username again
        response2 = await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "DifferentPassword123!"}
        )

        # Verify duplicate registration is rejected
        assert response2.status_code == 400
        assert "error" in response2.json_data


@pytest.mark.integration
@pytest.mark.auth
class TestUserLoginFlow:
    """STS-TC-INT-002: User Login Flow Integration"""

    @pytest.mark.asyncio
    async def test_complete_login_flow(self, mock_app):
        """Verify complete user login flow from API request to session creation"""
        reset_mock_app()
        app = get_mock_app()

        # First, register a user
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        # Send login request with correct credentials
        response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        # Verify API validates credentials
        assert response.status_code == 200
        assert "token" in response.json_data

        # Verify session is created in database
        token = response.json_data["token"]
        session = app.db.get_session_by_token(token)
        assert session is not None
        assert session["token"] == token

        # Verify session token is cryptographically secure
        assert len(token) > 30

    @pytest.mark.asyncio
    async def test_login_with_incorrect_password(self, mock_app):
        """Verify login fails with 401 for incorrect password"""
        reset_mock_app()
        app = get_mock_app()

        # Register a user
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        # Attempt login with incorrect password
        response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "WrongPassword123!"}
        )

        # Verify login fails
        assert response.status_code == 401
        assert "error" in response.json_data

        # Verify error message does not reveal sensitive information
        assert "password" not in response.json_data["error"].lower()

    @pytest.mark.asyncio
    async def test_login_with_nonexistent_user(self, mock_app):
        """Verify login fails with 401 for non-existent username"""
        reset_mock_app()
        app = get_mock_app()

        # Attempt login with non-existent user
        response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "nonexistent", "password": "TestPassword123!"}
        )

        # Verify login fails
        assert response.status_code == 401
        assert "error" in response.json_data


@pytest.mark.integration
@pytest.mark.auth
class TestSessionValidation:
    """STS-TC-INT-003: Session Validation Integration"""

    @pytest.mark.asyncio
    async def test_valid_session_allows_access(self, mock_app):
        """Verify valid session token allows access to protected endpoint"""
        reset_mock_app()
        app = get_mock_app()

        # Register and login to get session token
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        token = login_response.json_data["token"]

        # Access protected endpoint with valid token
        response = await app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"}
        )

        # Verify request proceeds to controller
        assert response.status_code == 200

    @pytest.mark.asyncio
    async def test_missing_token_rejected(self, mock_app):
        """Verify request without session token is rejected with 401"""
        reset_mock_app()
        app = get_mock_app()

        # Attempt to access protected endpoint without token
        response = await app.handle_request(
            method="GET",
            path="/api/issues"
        )

        # Verify request is rejected
        assert response.status_code == 401
        assert "error" in response.json_data

    @pytest.mark.asyncio
    async def test_expired_token_rejected(self, mock_app):
        """Verify expired session token is rejected with 401"""
        reset_mock_app()
        app = get_mock_app()

        # Register user
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        # Create session with past expiration
        from datetime import datetime, timedelta
        user = app.db.get_user_by_username("testuser")
        expired_session = app.db.create_session(
            user_id=user["id"],
            token="expired_token",
            expires_at=datetime.utcnow() - timedelta(hours=1)
        )

        # Attempt to access protected endpoint with expired token
        response = await app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": f"Bearer expired_token"}
        )

        # Verify request is rejected
        assert response.status_code == 401

    @pytest.mark.asyncio
    async def test_invalid_token_rejected(self, mock_app):
        """Verify invalid session token is rejected with 401"""
        reset_mock_app()
        app = get_mock_app()

        # Attempt to access protected endpoint with invalid token
        response = await app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": "Bearer invalid_token_12345"}
        )

        # Verify request is rejected
        assert response.status_code == 401
        assert "error" in response.json_data


@pytest.fixture
def mock_app():
    reset_mock_app()
    app = get_mock_app()
    yield app
    reset_mock_app()
