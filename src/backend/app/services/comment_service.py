"""
Comment Service

Trace ID: CODE-BE-SERVICE-COMMENT-001
SDS Trace: SDS-DES-BE-003
CAS Trace: CAS-AC-002, CAS-DC-004
CIS Trace: DC-COMMENT-001, DC-DATA-001
"""

from typing import List
from sqlalchemy.orm import Session

from app.models.comment import Comment
from app.models.issue import Issue
from app.schemas.comment import CommentCreate
from app.core.exceptions import (
    NotFoundException,
    ValidationException
)


class CommentService:
    """
    Comment service handling comment operations.

    Trace: SV-BE-COMMENT-001
    """

    def list_comments(
        self,
        db: Session,
        issue_id: int
    ) -> List[Comment]:
        """
        List comments for an issue.

        Trace: FN-BE-COMMENT-001, FR-COMMENT-002

        Args:
            db: Database session
            issue_id: Issue ID

        Returns:
            List of comments ordered by creation time

        Raises:
            NotFoundException: If issue not found
        """
        # Verify issue exists
        issue = db.query(Issue).filter(Issue.id == issue_id).first()
        if not issue:
            raise NotFoundException(
                "Issue not found",
                details={"issue_id": issue_id}
            )

        # Get comments
        comments = db.query(Comment).filter(
            Comment.issue_id == issue_id
        ).order_by(Comment.created_at.asc()).all()

        return comments

    def create_comment(
        self,
        db: Session,
        comment_data: CommentCreate,
        user_id: int
    ) -> Comment:
        """
        Create a new comment.

        Trace: FN-BE-COMMENT-002, FR-COMMENT-001

        Args:
            db: Database session
            comment_data: Comment creation data
            user_id: ID of user creating the comment

        Returns:
            Created comment

        Raises:
            NotFoundException: If issue not found
        """
        # Verify issue exists
        issue = db.query(Issue).filter(Issue.id == comment_data.issue_id).first()
        if not issue:
            raise NotFoundException(
                "Issue not found",
                details={"issue_id": comment_data.issue_id}
            )

        # Create comment
        db_comment = Comment(
            issue_id=comment_data.issue_id,
            user_id=user_id,
            content=comment_data.content
        )
        db.add(db_comment)
        db.commit()
        db.refresh(db_comment)

        return db_comment
