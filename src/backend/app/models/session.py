"""
Session ORM Model

Trace ID: CODE-BE-MODEL-SESSION-001
SDS Trace: SDS-DES-BE-005, SDS-DES-DB-001
CAS Trace: CAS-DC-001, CAS-AC-003, CAS-INT-005
CIS Trace: DC-AUTH-001
"""

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.base import Base


class Session(Base):
    """
    Session model representing sessions table.

    Trace: CL-BE-MODEL-004, DC-AUTH-001
    """

    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True, index=True)
    token = Column(String(255), unique=True, nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    expires_at = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    user = relationship("User", back_populates="sessions")

    def __repr__(self) -> str:
        return f"<Session(id={self.id}, user_id={self.user_id}, expires_at='{self.expires_at}')>"
