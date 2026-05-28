from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from schemas import CommentCreate, CommentResponse
from services.comment_service import CommentService
from routers.auth import get_current_user
from models import User

router = APIRouter()

@router.get("/{issue_id}/comments", response_model=list[CommentResponse])
async def get_comments(
    issue_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all comments for an issue"""
    comment_service = CommentService()
    try:
        return comment_service.get_issue_comments(db, issue_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

@router.post("/{issue_id}/comments", response_model=CommentResponse, status_code=status.HTTP_201_CREATED)
async def create_comment(
    issue_id: int,
    data: CommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create new comment on issue"""
    comment_service = CommentService()
    try:
        return comment_service.create_comment(db, issue_id, data.content, current_user.id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )