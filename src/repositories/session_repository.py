"""
Session Repository
Trace IDs: CAS-AC-001, CAS-DC-004, SDS-DES-DB-002, DC-AUTH-003
"""

from typing import Optional, List
from datetime import datetime
from sqlalchemy.orm import Session
from src.models.session import Session as UserSession

# Session repository structure
class SessionRepository:
    """
    Repository class that abstracts database operations for session entities
    Trace ID: SDS-DES-DB-002, DC-AUTH-003
    CAS: CAS-AC-001, CAS-DC-004
    CIS: DC-AUTH-001, DC-AUTH-003
    """

    def __init__(self, db: Session):
        """
        Initialize repository with database session
        Trace ID: SDS-DES-DB-002
        """
        self.db = db

    # Session creation method structures
    def create(self, user_id: int, token: str, expires_at: datetime) -> UserSession:
        """
        Create new session
        Trace ID: DC-AUTH-003
        CIS: DC-DATA-003
        """
        session = UserSession(user_id=user_id, token=token, expires_at=expires_at)
        self.db.add(session)
        self.db.commit()
        self.db.refresh(session)
        return session

    # Session retrieval method structures
    def get_by_id(self, session_id: int) -> Optional[UserSession]:
        """
        Get session by ID
        Trace ID: DC-AUTH-003
        """
        return self.db.query(UserSession).filter(UserSession.id == session_id).first()

    def get_by_token(self, token: str) -> Optional[UserSession]:
        """
        Get session by token
        Trace ID: DC-AUTH-003
        """
        return self.db.query(UserSession).filter(UserSession.token == token).first()

    def get_active_by_token(self, token: str) -> Optional[UserSession]:
        """
        Get active (non-expired) session by token
        Trace ID: DC-AUTH-003
        CIS: DC-SEC-001
        """
        session = self.get_by_token(token)
        if session and not session.is_expired():
            return session
        return None

    # Session deletion method structures
    def delete(self, session_id: int) -> bool:
        """
        Delete session by ID
        Trace ID: DC-AUTH-003
        """
        session = self.get_by_id(session_id)
        if session:
            self.db.delete(session)
            self.db.commit()
            return True
        return False

    def delete_by_token(self, token: str) -> bool:
        """
        Delete session by token
        Trace ID: DC-AUTH-003
        """
        session = self.get_by_token(token)
        if session:
            self.db.delete(session)
            self.db.commit()
            return True
        return False

    def delete_by_user_id(self, user_id: int) -> int:
        """
        Delete all sessions for a user
        Trace ID: DC-AUTH-003
        """
        count = self.db.query(UserSession).filter(UserSession.user_id == user_id).count()
        self.db.query(UserSession).filter(UserSession.user_id == user_id).delete()
        self.db.commit()
        return count

    # Session cleanup method structures
    def cleanup_expired_sessions(self) -> int:
        """
        Remove expired sessions
        Trace ID: DC-AUTH-001, DC-SEC-001
        """
        now = datetime.utcnow()
        count = self.db.query(UserSession).filter(UserSession.expires_at < now).count()
        self.db.query(UserSession).filter(UserSession.expires_at < now).delete()
        self.db.commit()
        return count

# PK-BE-AUTH-001: Authentication Service Package Structure
__all__ = ["SessionRepository"]
