"""
Authentication Service
Trace IDs: CL-BE-AUTH-001, CAS-AC-004, CAS-DC-003
"""

import secrets
import hashlib
from typing import Optional, Dict, Any
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from src.repositories.user_repository import UserRepository
from src.repositories.session_repository import SessionRepository
from src.models.user import User
from src.models.session import Session as UserSession


# CL-BE-AUTH-001: Authentication Service Structure
class AuthService:
    """
    Service class that contains authentication business logic and coordinates authentication operations
    Trace ID: CL-BE-AUTH-001
    CAS: CAS-AC-004, CAS-DC-003
    SDS: SDS-DES-BE-001
    CIS: DC-AUTH-001, DC-AUTH-002
    """

    # Default session expiration: 24 hours
    DEFAULT_SESSION_EXPIRATION_HOURS = 24

    def __init__(self, db: Session):
        """
        Initialize authentication service with database session
        Trace ID: CL-BE-AUTH-001
        """
        self.db = db
        self.user_repo = UserRepository(db)
        self.session_repo = SessionRepository(db)

    # FN-BE-AUTH-001: Password Hashing Function Structure
    @staticmethod
    def hash_password(password: str) -> str:
        """
        Hash password with unique salt using SHA-256
        Trace ID: FN-BE-AUTH-001
        CIS: DC-AUTH-002
        """
        # Generate unique salt for this password
        salt = secrets.token_hex(16)

        # Combine password and salt, then hash
        salted_password = f"{password}{salt}".encode('utf-8')
        password_hash = hashlib.sha256(salted_password).hexdigest()

        # Return salt and hash combined for later verification
        return f"{salt}:{password_hash}"

    # FN-BE-AUTH-001: Password Verification Function Structure
    @staticmethod
    def verify_password(password: str, password_hash: str) -> bool:
        """
        Verify password against stored hash
        Trace ID: FN-BE-AUTH-001
        CIS: DC-AUTH-002
        """
        try:
            # Split salt and hash
            salt, stored_hash = password_hash.split(':')

            # Hash the provided password with the same salt
            salted_password = f"{password}{salt}".encode('utf-8')
            computed_hash = hashlib.sha256(salted_password).hexdigest()

            # Compare hashes
            return computed_hash == stored_hash
        except (ValueError, AttributeError):
            # Invalid hash format
            return False

    # FN-BE-AUTH-002: Token Generation Function Structure
    @staticmethod
    def generate_token() -> str:
        """
        Generate cryptographically secure URL-safe session token
        Trace ID: FN-BE-AUTH-002
        CIS: DC-AUTH-003
        """
        # Generate 32-byte (256-bit) URL-safe token
        return secrets.token_urlsafe(32)

    # Session token validation method structures
    def validate_session(self, token: str) -> Optional[Dict[str, Any]]:
        """
        Validate session token and return user info
        Trace ID: CL-BE-AUTH-001
        CIS: DC-AUTH-003, DC-AUTH-004
        """
        if not token:
            return None

        # Get active session by token
        session = self.session_repo.get_active_by_token(token)
        if not session:
            return None

        # Return user info
        return {
            "user_id": session.user_id,
            "session_id": session.id,
            "expires_at": session.expires_at.isoformat()
        }

    # User registration method structures
    def register(self, username: str, password: str) -> Dict[str, Any]:
        """
        Register new user with username and password
        Trace ID: CL-BE-AUTH-001
        CIS: DC-AUTH-001, DC-AUTH-002
        """
        # Check if username already exists
        if self.user_repo.exists_by_username(username):
            raise ValueError(f"Username '{username}' already exists")

        # Hash password
        password_hash = self.hash_password(password)

        # Create user
        user = self.user_repo.create(username=username, password_hash=password_hash)

        # Return user info (excluding password hash)
        return {
            "id": user.id,
            "username": user.username,
            "created_at": user.created_at.isoformat()
        }

    # User login method structures
    def login(self, username: str, password: str) -> Dict[str, Any]:
        """
        Authenticate user and create session
        Trace ID: CL-BE-AUTH-001
        CIS: DC-AUTH-001, DC-AUTH-003
        """
        # Get user by username
        user = self.user_repo.get_by_username(username)
        if not user:
            raise ValueError("Invalid username or password")

        # Verify password
        if not self.verify_password(password, user.password_hash):
            raise ValueError("Invalid username or password")

        # Generate session token
        token = self.generate_token()

        # Calculate session expiration
        expires_at = datetime.utcnow() + timedelta(hours=self.DEFAULT_SESSION_EXPIRATION_HOURS)

        # Create session
        session = self.session_repo.create(
            user_id=user.id,
            token=token,
            expires_at=expires_at
        )

        # Return token and user info
        return {
            "token": token,
            "user": {
                "id": user.id,
                "username": user.username
            },
            "expires_at": session.expires_at.isoformat()
        }

    # User logout method structures
    def logout(self, token: str) -> bool:
        """
        Logout user by deleting session
        Trace ID: CL-BE-AUTH-001
        CIS: DC-AUTH-003
        """
        # Delete session by token
        return self.session_repo.delete_by_token(token)

    def get_user_by_id(self, user_id: int) -> Optional[Dict[str, Any]]:
        """
        Get user by ID (excluding password hash)
        Trace ID: CL-BE-AUTH-001
        """
        user = self.user_repo.get_by_id(user_id)
        if not user:
            return None

        return {
            "id": user.id,
            "username": user.username,
            "created_at": user.created_at.isoformat(),
            "updated_at": user.updated_at.isoformat()
        }

    def cleanup_expired_sessions(self) -> int:
        """
        Remove expired sessions from database
        Trace ID: CL-BE-AUTH-001
        CIS: DC-AUTH-001, DC-SEC-001
        """
        return self.session_repo.cleanup_expired_sessions()


# PK-BE-AUTH-001: Authentication Service Package Structure
__all__ = ["AuthService"]
