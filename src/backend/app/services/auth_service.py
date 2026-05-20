"""
Authentication Service

Trace ID: CODE-BE-SERVICE-AUTH-001
SDS Trace: SDS-DES-BE-003, SDS-XCUT-SEC-001
CAS Trace: CAS-AC-006, CAS-DC-001, CAS-DC-002
CIS Trace: DC-AUTH-001, DC-AUTH-002, DC-DATA-001
"""

from typing import Optional
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.models.user import User
from app.models.session import Session as SessionModel
from app.schemas.user import UserCreate, UserResponse, AuthResponse
from app.core.security import hash_password, verify_password
from app.core.session import generate_session_token
from app.core.exceptions import (
    UnauthorizedException,
    ConflictException,
    ValidationException
)


# Session expiry duration (24 hours)
SESSION_EXPIRY_HOURS = 24


class AuthService:
    """
    Authentication service handling user registration, login, and session management.

    Trace: SV-BE-AUTH-001
    """

    def register_user(
        self,
        db: Session,
        user_data: UserCreate
    ) -> AuthResponse:
        """
        Register a new user.

        Trace: FN-BE-AUTH-001, FR-AUTH-001

        Args:
            db: Database session
            user_data: User registration data

        Returns:
            AuthResponse with created user

        Raises:
            ConflictException: If username already exists
            ValidationException: If validation fails
        """
        # Check if user already exists
        existing_user = db.query(User).filter(
            User.username == user_data.username
        ).first()
        if existing_user:
            raise ConflictException(
                "Username already exists",
                details={"field": "username"}
            )

        # Hash password
        password_hash = hash_password(user_data.password)

        # Create user
        db_user = User(
            username=user_data.username,
            password_hash=password_hash
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)

        # Create session for auto-login after registration
        session_token = generate_session_token()
        expires_at = datetime.utcnow() + timedelta(hours=SESSION_EXPIRY_HOURS)

        db_session = SessionModel(
            token=session_token,
            user_id=db_user.id,
            expires_at=expires_at
        )
        db.add(db_session)
        db.commit()

        return AuthResponse(
            user=_user_to_response(db_user),
            token=session_token,
            message="Registration successful"
        )

    def login_user(
        self,
        db: Session,
        username: str,
        password: str
    ) -> tuple[User, str]:
        """
        Authenticate user and create session.

        Trace: FN-BE-AUTH-002, FR-AUTH-002

        Args:
            db: Database session
            username: User's username
            password: User's plain text password

        Returns:
            Tuple of (User, session_token)

        Raises:
            UnauthorizedException: If credentials are invalid
        """
        # Find user by username
        user = db.query(User).filter(User.username == username).first()
        if not user:
            raise UnauthorizedException(
                "Invalid username or password",
                details={"field": "credentials"}
            )

        # Verify password
        if not verify_password(password, user.password_hash):
            raise UnauthorizedException(
                "Invalid username or password",
                details={"field": "credentials"}
            )

        # Create session
        session_token = generate_session_token()
        expires_at = datetime.utcnow() + timedelta(hours=SESSION_EXPIRY_HOURS)

        db_session = SessionModel(
            token=session_token,
            user_id=user.id,
            expires_at=expires_at
        )
        db.add(db_session)
        db.commit()

        return user, session_token

    def logout_user(
        self,
        db: Session,
        session_token: str
    ) -> None:
        """
        Delete user session.

        Trace: FN-BE-AUTH-003, FR-AUTH-004

        Args:
            db: Database session
            session_token: Session token to delete
        """
        db.query(SessionModel).filter(
            SessionModel.token == session_token
        ).delete()
        db.commit()

    def validate_session(
        self,
        db: Session,
        session_token: str
    ) -> Optional[User]:
        """
        Validate session and return associated user.

        Trace: FN-BE-AUTH-004, DC-AUTH-001

        Args:
            db: Database session
            session_token: Session token to validate

        Returns:
            User if session is valid, None otherwise
        """
        session = db.query(SessionModel).filter(
            SessionModel.token == session_token
        ).first()

        if not session:
            return None

        # Check if session is expired
        if session.expires_at < datetime.utcnow():
            db.delete(session)
            db.commit()
            return None

        # Return associated user
        return db.query(User).filter(User.id == session.user_id).first()

    def get_user_by_id(
        self,
        db: Session,
        user_id: int
    ) -> Optional[User]:
        """
        Get user by ID.

        Trace: FN-BE-AUTH-005

        Args:
            db: Database session
            user_id: User's ID

        Returns:
            User if found, None otherwise
        """
        return db.query(User).filter(User.id == user_id).first()


def _user_to_response(user: User) -> UserResponse:
    """Convert User model to UserResponse.

    Trace: FN-BE-AUTH-006
    """
    return UserResponse(
        id=user.id,
        username=user.username,
        created_at=user.created_at
    )
