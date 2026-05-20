"""
Session Entity Model
Trace IDs: SDS-DES-DB-001, DC-AUTH-001, DC-AUTH-003
"""

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from src.models.database import BASE

# Session entity structure
class Session(BASE):
    """
    Session entity with ORM mapping
    Trace ID: SDS-DES-DB-001, DC-AUTH-003
    SDS: SDS-DES-DB-001
    CIS: DC-AUTH-001, DC-AUTH-003
    """
    __tablename__ = "sessions"

    # Session identifier field structures
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    # Session token field structures
    token = Column(String(255), unique=True, nullable=False, index=True)

    # Session relationship structures
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Session expiration field structures
    expires_at = Column(DateTime, nullable=False)

    # Session timestamp field structures
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Session relationship structures
    user = relationship("User", back_populates="sessions")

    def __repr__(self):
        return f"<Session(id={self.id}, user_id={self.user_id}, expires_at={self.expires_at})>"

    def is_expired(self):
        """Check if session is expired"""
        return datetime.utcnow() > self.expires_at

    def to_dict(self):
        """Convert to dictionary (excluding token for security)"""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "expires_at": self.expires_at.isoformat() if self.expires_at else None,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }

# PK-DB-MODEL-001: Database Model Package Structure
__all__ = ["Session"]
