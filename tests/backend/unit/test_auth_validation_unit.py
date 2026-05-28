"""
Unit Tests for Authentication Validation Functions
Trace IDs: TEST-BE-UNIT-001, TEST-BE-UNIT-002, TEST-BE-UNIT-003

Corresponds to STS-TC-UNIT-001, STS-TC-UNIT-002, STS-TC-UNIT-003
"""

import pytest
from tests.backend.mocks.services import MockAuthService


# TEST-BE-UNIT-001: Username Validation (STS-TC-UNIT-001)
@pytest.mark.unit
def test_validate_username_valid(mock_services):
    """Test username validation with valid inputs"""
    auth_service = mock_services['auth']

    # Valid usernames
    valid_usernames = [
        "user123",      # Alphanumeric
        "User_Name",    # With underscore
        "test-user",    # With hyphen
        "abc123",       # Minimum length
        "a" * 30        # Maximum length
    ]

    for username in valid_usernames:
        is_valid, error = auth_service.validate_username(username)
        assert is_valid, f"Username '{username}' should be valid, but got error: {error}"
        assert error is None


@pytest.mark.unit
def test_validate_username_invalid_length(mock_services):
    """Test username validation with invalid length"""
    auth_service = mock_services['auth']

    # Too short
    is_valid, error = auth_service.validate_username("ab")
    assert not is_valid
    assert "at least 3 characters" in error

    # Too long
    is_valid, error = auth_service.validate_username("a" * 31)
    assert not is_valid
    assert "not exceed 30 characters" in error


@pytest.mark.unit
def test_validate_username_invalid_characters(mock_services):
    """Test username validation with invalid characters"""
    auth_service = mock_services['auth']

    # Invalid characters
    invalid_usernames = [
        "user@name",     # @ symbol
        "user.name",     # Dot
        "user name",     # Space
        "user#name",     # Hash
        "user$name",     # Dollar sign
    ]

    for username in invalid_usernames:
        is_valid, error = auth_service.validate_username(username)
        assert not is_valid, f"Username '{username}' should be invalid"
        assert "only contain" in error


@pytest.mark.unit
def test_validate_username_empty_null(mock_services):
    """Test username validation with empty and null values"""
    auth_service = mock_services['auth']

    # Empty string
    is_valid, error = auth_service.validate_username("")
    assert not is_valid
    assert "required" in error

    # None value
    is_valid, error = auth_service.validate_username(None)
    assert not is_valid
    assert "required" in error


@pytest.mark.unit
def test_validate_username_uniqueness(mock_db, mock_services):
    """Test username validation checks uniqueness"""
    auth_service = mock_services['auth']

    # Add existing user
    mock_db.add('users', {
        'username': 'existinguser',
        'password': 'hashed123',
        'email': 'existing@example.com'
    })

    # Try to validate with existing username
    is_valid, error = auth_service.validate_username("existinguser")
    assert not is_valid
    assert "already exists" in error


# TEST-BE-UNIT-002: Password Validation (STS-TC-UNIT-002)
@pytest.mark.unit
def test_validate_password_valid(mock_services):
    """Test password validation with valid passwords"""
    auth_service = mock_services['auth']

    # Valid passwords
    valid_passwords = [
        "Password123",      # Letters and numbers
        "Test1234",         # Minimum length
        "MySecurePass456",  # Longer password
        "abc123xyz",        # Simple mix
    ]

    for password in valid_passwords:
        is_valid, error = auth_service.validate_password(password)
        assert is_valid, f"Password should be valid, but got error: {error}"
        assert error is None


@pytest.mark.unit
def test_validate_password_too_short(mock_services):
    """Test password validation with too short password"""
    auth_service = mock_services['auth']

    is_valid, error = auth_service.validate_password("Pass1")
    assert not is_valid
    assert "at least 8 characters" in error


@pytest.mark.unit
def test_validate_password_no_letters(mock_services):
    """Test password validation without letters"""
    auth_service = mock_services['auth']

    is_valid, error = auth_service.validate_password("12345678")
    assert not is_valid
    assert "at least one letter" in error


@pytest.mark.unit
def test_validate_password_no_numbers(mock_services):
    """Test password validation without numbers"""
    auth_service = mock_services['auth']

    is_valid, error = auth_service.validate_password("Password")
    assert not is_valid
    assert "at least one number" in error


@pytest.mark.unit
def test_validate_password_empty_null(mock_services):
    """Test password validation with empty and null values"""
    auth_service = mock_services['auth']

    # Empty string
    is_valid, error = auth_service.validate_password("")
    assert not is_valid
    assert "required" in error

    # None value
    is_valid, error = auth_service.validate_password(None)
    assert not is_valid
    assert "required" in error


# TEST-BE-UNIT-003: Password Hashing (STS-TC-UNIT-003)
@pytest.mark.unit
def test_hash_password(mock_services):
    """Test password hashing function"""
    auth_service = mock_services['auth']

    password = "TestPassword123"
    hashed = auth_service.hash_password(password)

    # Hash should be different from original
    assert hashed != password

    # Hash should be consistent
    hashed_again = auth_service.hash_password(password)
    assert hashed == hashed_again

    # Hash should be a string
    assert isinstance(hashed, str)


@pytest.mark.unit
def test_verify_password_correct(mock_services):
    """Test password verification with correct password"""
    auth_service = mock_services['auth']

    password = "TestPassword123"
    hashed = auth_service.hash_password(password)

    is_valid = auth_service.verify_password(password, hashed)
    assert is_valid


@pytest.mark.unit
def test_verify_password_incorrect(mock_services):
    """Test password verification with incorrect password"""
    auth_service = mock_services['auth']

    password = "TestPassword123"
    hashed = auth_service.hash_password(password)

    is_valid = auth_service.verify_password("WrongPassword123", hashed)
    assert not is_valid


@pytest.mark.unit
def test_generate_token(mock_services):
    """Test token generation"""
    auth_service = mock_services['auth']

    token1 = auth_service.generate_token()
    token2 = auth_service.generate_token()

    # Tokens should be strings
    assert isinstance(token1, str)
    assert isinstance(token2, str)

    # Tokens should be unique
    assert token1 != token2

    # Tokens should have reasonable length
    assert len(token1) > 20