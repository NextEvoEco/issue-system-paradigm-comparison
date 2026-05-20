"""
Comment Repository
Trace IDs: CL-BE-COMMENT-002, CAS-AC-005, CAS-DC-004, SDS-DES-DB-002
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from src.models.comment import Comment

# CL-BE-COMMENT-002: Comment Repository Structure
class CommentRepository:
    """
    Repository class that abstracts database operations for comment entities
    Trace ID: CL-BE-COMMENT-002
    CAS: CAS-AC-005, CAS-DC-004
    SDS: SDS-DES-DB-002
    CIS: DC-DATA-001, DC-DATA-002
    """

    def __init__(self, db: Session):
        """
        Initialize repository with database session
        Trace ID: CL-BE-COMMENT-002
        """
        self.db = db

    # Comment creation method structures
    def create(self, issue_id: int, user_id: int, text: str) -> Comment:
        """
        Create new comment
        Trace ID: CL-BE-COMMENT-002
        CIS: DC-DATA-003
        """
        comment = Comment(issue_id=issue_id, user_id=user_id, text=text)
        self.db.add(comment)
        self.db.commit()
        self.db.refresh(comment)
        return comment

    # Comment retrieval method structures
    def get_by_id(self, comment_id: int) -> Optional[Comment]:
        """
        Get comment by ID
        Trace ID: CL-BE-COMMENT-002
        """
        return self.db.query(Comment).filter(Comment.id == comment_id).first()

    def get_by_issue_id(self, issue_id: int) -> List[Comment]:
        """
        Get all comments for an issue
        Trace ID: CL-BE-COMMENT-002
        """
        return self.db.query(Comment).filter(
            Comment.issue_id == issue_id
        ).order_by(Comment.created_at.asc()).all()

    # Comment query method structures
    def count_by_issue_id(self, issue_id: int) -> int:
        """
        Count comments for an issue
        Trace ID: CL-BE-COMMENT-002
        """
        return self.db.query(Comment).filter(
            Comment.issue_id == issue_id
        ).count()

    # Comment deletion method structures
    def delete(self, comment_id: int) -> bool:
        """
        Delete comment by ID
        Trace ID: CL-BE-COMMENT-002
        """
        comment = self.get_by_id(comment_id)
        if comment:
            self.db.delete(comment)
            self.db.commit()
            return True
        return False

    # Comment association method structures
    def delete_by_issue_id(self, issue_id: int) -> int:
        """
        Delete all comments for an issue (cascade)
        Trace ID: CL-BE-COMMENT-002
        CIS: DC-DATA-002
        """
        count = self.count_by_issue_id(issue_id)
        self.db.query(Comment).filter(Comment.issue_id == issue_id).delete()
        self.db.commit()
        return count

# PK-BE-COMMENT-001: Comment Service Package Structure
__all__ = ["CommentRepository"]
