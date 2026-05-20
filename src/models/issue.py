"""
Issue Entity Model
Trace IDs: CL-DB-MODEL-002, SDS-DES-DB-001, DC-DATA-001
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from src.models.database import BASE

# CL-DB-MODEL-002: Issue Entity Structure
class Issue(BASE):
    """
    Issue entity with ORM mapping
    Trace ID: CL-DB-MODEL-002
    SDS: SDS-DES-DB-001
    CIS: DC-DATA-001
    """
    __tablename__ = "issues"

    # Issue identifier field structures
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    # Issue title field structures
    title = Column(String(200), nullable=False)

    # Issue description field structures
    description = Column(Text, nullable=True)

    # Issue status field structures
    status = Column(String(20), nullable=False, default="Open")

    # Issue priority field structures
    priority = Column(String(20), nullable=False, default="Medium")

    # Issue relationship structures
    reporter_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    assignee_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    # Timestamp field structures
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Issue relationship structures
    reporter = relationship("User", foreign_keys=[reporter_id], back_populates="reported_issues")
    assignee = relationship("User", foreign_keys=[assignee_id], back_populates="assigned_issues")
    comments = relationship("Comment", back_populates="issue", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Issue(id={self.id}, title='{self.title}', status='{self.status}')>"

    def to_dict(self):
        """Convert to dictionary"""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "priority": self.priority,
            "reporter_id": self.reporter_id,
            "assignee_id": self.assignee_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }

# PK-DB-MODEL-001: Database Model Package Structure
__all__ = ["Issue"]
