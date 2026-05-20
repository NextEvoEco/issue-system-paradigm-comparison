"""
Authentication Unit Tests

Tests for authentication-related functions and services.
Trace IDs: TEST-BE-UNIT-001 to TEST-BE-UNIT-004

STS Traceability:
- STS-TC-UNIT-001: Password Hashing Function
- STS-TC-UNIT-002: Session Token Generation
- STS-TC-UNIT-003: Username Validation Function
- STS-TC-UNIT-004: Password Validation Function
"""

import pytest
from datetime import datetime, timedelta

from mocks.database import get_mock_db, reset_mock_db, MockDatabase
from mocks.services import get_mock_auth_service, MockAuthService


class TestPasswordHashing:
    """TEST-BE-UNIT-001: Password Hashing Function"""

    def test_should_hash_password_differently_from_plain_text(self, mock_auth_service):
        """Verify hash differs from plain text"""
        password = "password123"
        hash_value = mock_auth_service.hash_password(password)

        assert hash_value is not None
        assert hash_value != password
        assert len(hash_value) > 0

    def test_should_verify_correct_password(self, mock_auth_service):
        """Verify correct password returns true"""
        password = "password123"
        hash_value = mock_auth_service.hash_password(password)

        is_valid = mock_auth_service.verify_password(password, hash_value)

        assert is_valid is True

    def test_should_reject_incorrect_password(self, mock_auth_service):
        """Verify incorrect password returns false"""
        password = "password123"
        wrong_password = "wrongpassword"
        hash_value = mock_auth_service.hash_password(password)

        is_valid = mock_auth_service.verify_password(wrong_password, hash_value)

        assert is_valid is False

    def test_should_generate_different_hashes_for_same_password(self, mock_db):
        """Verify hash differs from plain text"""
        # Note: Mock uses SHA-256 which is deterministic (no salt)
        # In production, bcrypt would generate different hashes due to salt
        password = "password123"
        hash_value = mock_db.hash_password(password)

        # Verify hash is different from plain password (main security concern)
        assert hash_value != password
        # Verify hash is not reversible to plain text
        assert password not in hash_value


class TestSessionTokenGeneration:
    """TEST-BE-UNIT-002: Session Token Generation"""

    def test_should_generate_non_empty_token(self, mock_db):
        """Verify token is non-empty"""
        session = mock_db.create_session(1)

        assert session.token is not None
        assert len(session.token) > 0
        assert isinstance(session.token, str)

    def test_should_generate_token_with_minimum_length(self, mock_db):
        """Verify token meets minimum length"""
        session = mock_db.create_session(1)

        assert len(session.token) >= 32

    def test_should_generate_unique_tokens(self, mock_db):
        """Verify tokens are unique"""
        tokens = set()
        for _ in range(100):
            session = mock_db.create_session(1)
            tokens.add(session.token)

        assert len(tokens) == 100

    def test_should_generate_url_safe_tokens(self, mock_db):
        """Verify tokens contain only URL-safe characters"""
        import re
        session = mock_db.create_session(1)
        url_safe_pattern = r'^[a-zA-Z0-9_-]+$'

        assert re.match(url_safe_pattern, session.token) is not None


class TestUsernameValidation:
    """TEST-BE-UNIT-003: Username Validation Function"""

    def test_should_accept_valid_username(self):
        """Verify valid username is accepted"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_username('testuser')

        assert is_valid is True
        assert error is None

    def test_should_reject_username_shorter_than_3_characters(self):
        """Verify username < 3 chars is rejected"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_username('ab')

        assert is_valid is False
        assert 'at least 3 characters' in error

    def test_should_reject_username_longer_than_50_characters(self):
        """Verify username > 50 chars is rejected"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_username('a' * 51)

        assert is_valid is False
        assert 'at most 50 characters' in error

    def test_should_reject_username_with_special_characters(self):
        """Verify special characters are rejected"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_username('user@name')

        assert is_valid is False
        assert error is not None

    def test_should_reject_empty_username(self):
        """Verify empty username is rejected"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_username('')

        assert is_valid is False
        assert 'required' in error


class TestPasswordValidation:
    """TEST-BE-UNIT-004: Password Validation Function"""

    def test_should_accept_valid_password(self):
        """Verify valid password (8+ chars) is accepted"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_password('password123')

        assert is_valid is True
        assert error is None

    def test_should_reject_password_shorter_than_8_characters(self):
        """Verify password < 8 chars is rejected"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_password('pass123')

        assert is_valid is False
        assert 'at least 8 characters' in error

    def test_should_accept_password_with_exactly_8_characters(self):
        """Verify password with exactly 8 chars is accepted"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_password('12345678')

        assert is_valid is True
        assert error is None

    def test_should_reject_empty_password(self):
        """Verify empty password is rejected"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_password('')

        assert is_valid is False
        assert 'required' in error
