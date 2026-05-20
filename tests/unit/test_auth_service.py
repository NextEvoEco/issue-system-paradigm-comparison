"""
Unit Tests for Authentication Service
Trace IDs: STS-TC-UNIT-001, STS-TC-UNIT-002, STS-TC-UNIT-010, STS-TC-UNIT-013
"""

import pytest
from datetime import datetime, timedelta
from tests.mocks.services import MockAuthService
from tests.mocks.database import MockDatabase


@pytest.mark.unit
@pytest.mark.auth
class TestPasswordHashing:
    """STS-TC-UNIT-001: Password Hashing Function"""

    def test_password_hashing_returns_different_hash(self, mock_auth_service):
        """Verify hashed password is different from original"""
        password = "TestPassword123!"
        hash_result = mock_auth_service.hash_password(password)

        assert hash_result != password
        assert len(hash_result) > 0

    def test_password_hashing_unique_salt(self, mock_auth_service):
        """Verify two hashes of same password are different (unique salt)"""
        password = "TestPassword123!"
        hash1 = mock_auth_service.hash_password(password)
        hash2 = mock_auth_service.hash_password(password)

        assert hash1 != hash2
        assert len(hash1) == len(hash2)

    def test_password_verify_correct_password(self, mock_auth_service):
        """Verify password verify returns true for correct password"""
        password = "TestPassword123!"
        hash_result = mock_auth_service.hash_password(password)

        result = mock_auth_service.verify_password(password, hash_result)
        assert result is True

    def test_password_verify_incorrect_password(self, mock_auth_service):
        """Verify password verify returns false for incorrect password"""
        password = "TestPassword123!"
        wrong_password = "WrongPassword123!"
        hash_result = mock_auth_service.hash_password(password)

        result = mock_auth_service.verify_password(wrong_password, hash_result)
        assert result is False


@pytest.mark.unit
@pytest.mark.auth
class TestSessionTokenGeneration:
    """STS-TC-UNIT-002: Session Token Generation Function"""

    def test_token_generation_unique(self, mock_auth_service):
        """Verify all generated tokens are unique"""
        tokens = set()
        for _ in range(100):
            token = mock_auth_service.generate_token()
            tokens.add(token)

        assert len(tokens) == 100

    def test_token_generation_length(self, mock_auth_service):
        """Verify token length matches expected format"""
        token = mock_auth_service.generate_token()
        assert len(token) > 30  # URL-safe tokens should be substantial length

    def test_token_generation_valid_chars(self, mock_auth_service):
        """Verify token contains only URL-safe characters"""
        import string
        valid_chars = set(string.ascii_letters + string.digits + '-_')
        token = mock_auth_service.generate_token()

        assert all(c in valid_chars for c in token)


@pytest.mark.unit
@pytest.mark.auth
class TestSessionExpirationCheck:
    """STS-TC-UNIT-010: Session Expiration Check Function"""

    def test_session_expiration_check_expired(self, mock_db, mock_auth_service):
        """Verify expired session is identified"""
        # Create expired session
        user = mock_db.create_user("testuser", "hashed_password")
        expires_at = datetime.utcnow() - timedelta(hours=1)
        session = mock_db.create_session(user['id'], "token123", expires_at)

        result = mock_auth_service.validate_session("token123")
        assert result is None  # Expired session should be rejected

    def test_session_expiration_check_valid(self, mock_db, mock_auth_service):
        """Verify valid session is accepted"""
        # Create valid session
        user = mock_db.create_user("testuser", "hashed_password")
        expires_at = datetime.utcnow() + timedelta(hours=1)
        session = mock_db.create_session(user['id'], "token123", expires_at)

        result = mock_auth_service.validate_session("token123")
        assert result is not None
        assert result['user_id'] == user['id']

    def test_session_expiration_check_null(self, mock_auth_service):
        """Verify null session is treated as expired"""
        result = mock_auth_service.validate_session(None)
        assert result is None


@pytest.fixture
def mock_auth_service(mock_db):
    return MockAuthService(mock_db)


@pytest.fixture
def mock_db():
    from tests.mocks.database import MockDatabase
    db = MockDatabase()
    yield db
    db.clear_all()
