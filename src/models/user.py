"""
User Entity Model
Trace IDs: CL-DB-MODEL-001, SDS-DES-DB-001, DC-DATA-001
"""

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from src.models.database import BASE

# CL-DB-MODEL-001: User Entity Structure
class User(BASE):
    """
    User entity with ORM mapping
    Trace ID: CL-DB-MODEL-001
    SDS: SDS-DES-DB-001
    CIS: DC-DATA-001, DC-AUTH-002
    """
    __tablename__ = "users"

    # User identifier field structures
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    # Username field structures
    username = Column(String(50), unique=True, nullable=False, index=True)

    # Password hash field structures
    password_hash = Column(String(255), nullable=False)

    # Timestamp field structures
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # User relationship structures
    reported_issues = relationship("Issue", foreign_keys="Issue.reporter_id", back_populates="reporter")
    assigned_issues = relationship("Issue", foreign_keys="Issue.assignee_id", back_populates="assignee")
    comments = relationship("Comment", back_populates="author")
    sessions = relationship("Session", back_populates="user")

    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}')>"

    def to_dict(self):
        """Convert to dictionary (excluding password hash)"""
        return {
            "id": self.id,
            "username": self.username,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }

# PK-DB-MODEL-001: Database Model Package Structure
__all__ = ["User"]
