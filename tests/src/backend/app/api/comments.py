"""
Comments API Routes

Trace ID: CODE-BE-API-COMMENT-001
SDS Trace: SDS-INT-API-001, SDS-DES-BE-002
CAS Trace: CAS-IC-001, CAS-INT-001
CIS Trace: DC-COMMENT-001, DC-COMMENT-002
"""

from fastapi import APIRouter, status, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.comment import (
    CommentCreate,
    CommentResponse,
    CommentWithAuthorResponse
)
from app.services.comment_service import CommentService
from app.db.session import get_db
from app.api.dependencies import get_current_user
from app.models.user import User


router = APIRouter(prefix="/api/issues/{issue_id}/comments", tags=["Comments"])


@router.get(
    "",
    response_model=list[CommentWithAuthorResponse],
    summary="List comments for an issue"
)
def list_comments(
    issue_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> list[CommentWithAuthorResponse]:
    """
    List all comments for an issue.

    Trace: EP-BE-COMMENT-001, FR-COMMENT-002, DC-COMMENT-002

    Args:
        issue_id: Issue ID
        db: Database session
        current_user: Authenticated user
        comment_service: Comment service

    Returns:
        List of comments with author info

    Raises:
        404: If issue not found
    """
    comment_service = CommentService()
    comments = comment_service.list_comments(db, issue_id)

    return [
        CommentWithAuthorResponse(
            id=comment.id,
            issue_id=comment.issue_id,
            user_id=comment.user_id,
            content=comment.content,
            created_at=comment.created_at,
            author_username=comment.author.username
        )
        for comment in comments
    ]


@router.post(
    "",
    response_model=CommentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new comment"
)
def create_comment(
    issue_id: int,
    comment_data: CommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> CommentResponse:
    """
    Create a new comment on an issue.

    Trace: EP-BE-COMMENT-002, FR-COMMENT-001, DC-COMMENT-001

    Args:
        issue_id: Issue ID
        comment_data: Comment creation data
        db: Database session
        current_user: Authenticated user (becomes author)
        comment_service: Comment service

    Returns:
        Created comment

    Raises:
        404: If issue not found
        400: If validation fails
    """
    # Override issue_id from URL
    comment_data.issue_id = issue_id

    comment_service = CommentService()
    comment = comment_service.create_comment(db, comment_data, current_user.id)

    return CommentResponse(
        id=comment.id,
        issue_id=comment.issue_id,
        user_id=comment.user_id,
        content=comment.content,
        created_at=comment.created_at
    )
