"""
Session Management Utilities

Trace ID: CODE-BE-CORE-SESSION-001
SDS Trace: SDS-DES-BE-005
CAS Trace: CAS-DC-001
CIS Trace: DC-AUTH-001
"""

from datetime import datetime, timedelta
from typing import Optional
from sqlalchemy.orm import Session

from app.models.session import Session as SessionModel
from app.models.user import User
from app.core.security import generate_session_token


def create_session(db: Session, user_id: int, expires_hours: int = 24) -> SessionModel:
    """
    Create a new session for a user.

    Args:
        db: Database session
        user_id: User ID
        expires_hours: Hours until session expires (default: 24)

    Returns:
        Created session
    """
    token = generate_session_token()
    expires_at = datetime.utcnow() + timedelta(hours=expires_hours)

    session = SessionModel(
        token=token,
        user_id=user_id,
        expires_at=expires_at
    )

    db.add(session)
    db.commit()
    db.refresh(session)

    return session


def validate_session(db: Session, token: str) -> Optional[SessionModel]:
    """
    Validate a session token and return the session if valid.

    Args:
        db: Database session
        token: Session token

    Returns:
        Session if valid, None otherwise
    """
    session = db.query(SessionModel).filter(
        SessionModel.token == token,
        SessionModel.expires_at > datetime.utcnow()
    ).first()

    return session


def delete_session(db: Session, token: str) -> bool:
    """
    Delete a session by token.

    Args:
        db: Database session
        token: Session token

    Returns:
        True if session was deleted
    """
    session = db.query(SessionModel).filter(
        SessionModel.token == token
    ).first()

    if session:
        db.delete(session)
        db.commit()
        return True

    return False


def delete_user_sessions(db: Session, user_id: int) -> int:
    """
    Delete all sessions for a user.

    Args:
        db: Database session
        user_id: User ID

    Returns:
        Number of sessions deleted
    """
    count = db.query(SessionModel).filter(
        SessionModel.user_id == user_id
    ).delete()

    db.commit()
    return count
