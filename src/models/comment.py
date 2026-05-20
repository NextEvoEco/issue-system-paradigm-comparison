"""
Comment Entity Model
Trace IDs: CL-DB-MODEL-003, SDS-DES-DB-001, DC-DATA-001
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from src.models.database import BASE

# CL-DB-MODEL-003: Comment Entity Structure
class Comment(BASE):
    """
    Comment entity with ORM mapping
    Trace ID: CL-DB-MODEL-003
    SDS: SDS-DES-DB-001
    CIS: DC-DATA-001
    """
    __tablename__ = "comments"

    # Comment identifier field structures
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    # Comment content field structures
    text = Column(Text, nullable=False)

    # Comment relationship structures
    issue_id = Column(Integer, ForeignKey("issues.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Comment timestamp field structures
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Comment relationship structures
    issue = relationship("Issue", back_populates="comments")
    author = relationship("User", back_populates="comments")

    def __repr__(self):
        return f"<Comment(id={self.id}, issue_id={self.issue_id}, user_id={self.user_id})>"

    def to_dict(self):
        """Convert to dictionary"""
        return {
            "id": self.id,
            "text": self.text,
            "issue_id": self.issue_id,
            "user_id": self.user_id,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }

# PK-DB-MODEL-001: Database Model Package Structure
__all__ = ["Comment"]
