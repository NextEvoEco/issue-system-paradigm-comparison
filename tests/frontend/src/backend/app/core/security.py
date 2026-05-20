"""
Security Functions

Trace ID: CODE-BE-CORE-SECURITY-001
SDS Trace: SDS-XCUT-SEC-001
CAS Trace: CAS-DC-001, CAS-DC-002
CIS Trace: DC-AUTH-001, DC-AUTH-002
"""

import bcrypt
import secrets
import passlib.context
from passlib.hash import bcrypt

# Configure passlib to use bcrypt
pwd_context = passlib.context.CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt.

    Trace: FN-BE-CORE-001, DC-AUTH-002

    Args:
        password: Plain text password

    Returns:
        Hashed password
    """
    return pwd_context.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    """
    Verify a password against a stored hash.

    Trace: FN-BE-CORE-002, DC-AUTH-002

    Args:
        password: Plain text password
        hashed: Hashed password

    Returns:
        True if password matches hash
    """
    return pwd_context.verify(password, hashed)


def generate_session_token() -> str:
    """
    Generate a cryptographically secure session token.

    Trace: FN-BE-CORE-003, DC-AUTH-001

    Returns:
        URL-safe session token
    """
    return secrets.token_urlsafe(32)
