"""
Comment ORM Model

Trace ID: CODE-BE-MODEL-COMMENT-001
SDS Trace: SDS-DES-DB-001
CAS Trace: CAS-AC-007, CAS-INT-005
CIS Trace: DATA-COMMENT-001, DC-COMMENT-001, DC-DATA-002
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.base import Base


class Comment(Base):
    """
    Comment model representing comments table.

    Trace: CL-BE-MODEL-003, DATA-COMMENT-001
    """

    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    issue_id = Column(Integer, ForeignKey("issues.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    issue = relationship("Issue", back_populates="comments")
    author = relationship("User", back_populates="comments")

    def __repr__(self) -> str:
        return f"<Comment(id={self.id}, issue_id={self.issue_id}, user_id={self.user_id})>"
