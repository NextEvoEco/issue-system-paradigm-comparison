"""
Comment Service
Trace IDs: CL-BE-COMMENT-001, CAS-AC-004, CAS-DC-003
"""

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session
from src.repositories.comment_repository import CommentRepository
from src.repositories.issue_repository import IssueRepository
from src.repositories.user_repository import UserRepository
from src.models.comment import Comment


# CL-BE-COMMENT-001: Comment Service Structure
class CommentService:
    """
    Service class that contains comment business logic and coordinates comment operations
    Trace ID: CL-BE-COMMENT-001
    CAS: CAS-AC-004, CAS-DC-003
    SDS: SDS-DES-BE-003
    CIS: DC-DATA-001, DC-DATA-003
    """

    # Maximum comment text length
    MAX_COMMENT_LENGTH = 5000

    def __init__(self, db: Session):
        """
        Initialize comment service with database session
        Trace ID: CL-BE-COMMENT-001
        """
        self.db = db
        self.comment_repo = CommentRepository(db)
        self.issue_repo = IssueRepository(db)
        self.user_repo = UserRepository(db)

    # FN-BE-COMMENT-001: Comment Validation Function Structure
    def _validate_comment_data(self, text: str, issue_id: int, user_id: int) -> None:
        """
        Validate comment data before creation
        Trace ID: FN-BE-COMMENT-001
        CIS: DC-DATA-003
        """
        # Validate text
        if not text or not text.strip():
            raise ValueError("Comment text is required")

        if len(text) > self.MAX_COMMENT_LENGTH:
            raise ValueError(f"Comment text cannot exceed {self.MAX_COMMENT_LENGTH} characters")

        # Validate issue exists
        issue = self.issue_repo.get_by_id(issue_id)
        if not issue:
            raise ValueError(f"Issue with ID {issue_id} does not exist")

        # Validate user exists
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise ValueError(f"User with ID {user_id} does not exist")

    # Comment creation method structures
    def create_comment(self, issue_id: int, user_id: int, text: str) -> Dict[str, Any]:
        """
        Create new comment with validation
        Trace ID: CL-BE-COMMENT-001
        CIS: DC-DATA-003
        """
        # Validate comment data
        self._validate_comment_data(text, issue_id, user_id)

        # Create comment
        comment = self.comment_repo.create(
            issue_id=issue_id,
            user_id=user_id,
            text=text.strip()
        )

        # Return comment info
        return self._comment_to_dict(comment)

    # Comment retrieval method structures
    def get_comment(self, comment_id: int) -> Optional[Dict[str, Any]]:
        """
        Get comment by ID
        Trace ID: CL-BE-COMMENT-001
        """
        comment = self.comment_repo.get_by_id(comment_id)
        if not comment:
            return None

        return self._comment_to_dict(comment)

    def get_comments_by_issue(self, issue_id: int) -> List[Dict[str, Any]]:
        """
        Get all comments for an issue (chronological order)
        Trace ID: CL-BE-COMMENT-001
        CIS: DC-DATA-002
        """
        # Validate issue exists
        issue = self.issue_repo.get_by_id(issue_id)
        if not issue:
            raise ValueError(f"Issue with ID {issue_id} does not exist")

        # Get comments (automatically ordered by created_at)
        comments = self.comment_repo.get_by_issue_id(issue_id)

        # Convert to dict list
        return [self._comment_to_dict(comment) for comment in comments]

    # Comment deletion method structures
    def delete_comment(self, comment_id: int) -> bool:
        """
        Delete comment by ID
        Trace ID: CL-BE-COMMENT-001
        """
        return self.comment_repo.delete(comment_id)

    def count_comments_by_issue(self, issue_id: int) -> int:
        """
        Count comments for an issue
        Trace ID: CL-BE-COMMENT-001
        """
        return self.comment_repo.count_by_issue_id(issue_id)

    # Comment association method structures
    def delete_comments_by_issue(self, issue_id: int) -> int:
        """
        Delete all comments for an issue (cascade delete)
        Trace ID: CL-BE-COMMENT-001
        CIS: DC-DATA-002
        """
        return self.comment_repo.delete_by_issue_id(issue_id)

    # Helper method to convert comment to dict
    def _comment_to_dict(self, comment: Comment) -> Dict[str, Any]:
        """
        Convert comment model to dictionary
        Trace ID: CL-BE-COMMENT-001
        """
        return {
            "id": comment.id,
            "text": comment.text,
            "issue_id": comment.issue_id,
            "user_id": comment.user_id,
            "created_at": comment.created_at.isoformat() if comment.created_at else None
        }


# PK-BE-COMMENT-001: Comment Service Package Structure
__all__ = ["CommentService"]
