"""
Comment API Routes
Trace IDs: CL-BE-COMMENT-003, CAS-INT-001, CAS-IC-001
"""

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from typing import List
from src.models.database import get_db
from src.services.comment_service import CommentService
from src.middleware.auth_middleware import get_current_user
from src.schemas.comment_schemas import (
    CommentCreateRequest,
    CommentResponse
)
from src.schemas.error_schemas import ErrorResponse


# CL-BE-COMMENT-003: Comment Endpoint Structure
router = APIRouter(
    prefix="/api/issues",
    tags=["comments"]
)


@router.post(
    "/{issue_id}/comments",
    response_model=CommentResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        400: {"model": ErrorResponse, "description": "Validation error"},
        401: {"model": ErrorResponse, "description": "Authentication required"},
        404: {"model": ErrorResponse, "description": "Issue not found"}
    }
)
def create_comment(
    issue_id: int,
    request: CommentCreateRequest,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Create new comment for issue

    Trace IDs: CL-BE-COMMENT-003, STS-TC-INT-007
    CIS: DC-DATA-003
    """
    try:
        comment_service = CommentService(db)

        # Create comment
        comment_data = comment_service.create_comment(
            issue_id=issue_id,
            user_id=current_user["user_id"],
            text=request.text
        )

        return CommentResponse(**comment_data)

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


@router.get(
    "/{issue_id}/comments",
    response_model=List[CommentResponse],
    status_code=status.HTTP_200_OK,
    responses={
        401: {"model": ErrorResponse, "description": "Authentication required"},
        404: {"model": ErrorResponse, "description": "Issue not found"}
    }
)
def get_comments(
    issue_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all comments for an issue (chronological order)

    Trace IDs: CL-BE-COMMENT-003
    CIS: DC-DATA-002
    """
    try:
        comment_service = CommentService(db)

        # Get comments
        comments = comment_service.get_comments_by_issue(issue_id)

        return [CommentResponse(**comment) for comment in comments]

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


__all__ = ["router"]
