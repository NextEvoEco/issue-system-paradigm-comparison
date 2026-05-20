"""
Issue API Routes
Trace IDs: CL-BE-ISSUE-003, CAS-INT-001, CAS-IC-001
"""

from fastapi import APIRouter, HTTPException, Depends, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from src.models.database import get_db
from src.services.issue_service import IssueService
from src.middleware.auth_middleware import get_current_user
from src.schemas.issue_schemas import (
    IssueCreateRequest,
    IssueUpdateRequest,
    IssueResponse
)
from src.schemas.error_schemas import ErrorResponse


# CL-BE-ISSUE-003: Issue Endpoint Structure
router = APIRouter(
    prefix="/api/issues",
    tags=["issues"]
)


@router.post(
    "",
    response_model=IssueResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        400: {"model": ErrorResponse, "description": "Validation error"},
        401: {"model": ErrorResponse, "description": "Authentication required"}
    }
)
def create_issue(
    request: IssueCreateRequest,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Create new issue

    Trace IDs: CL-BE-ISSUE-003, STS-TC-INT-004
    CIS: DC-DATA-003
    """
    try:
        issue_service = IssueService(db)

        # Create issue with authenticated user as reporter
        issue_data = issue_service.create_issue(
            title=request.title,
            description=request.description or "",
            status=request.status or "Open",
            priority=request.priority or "Medium",
            reporter_id=current_user["user_id"],
            assignee_id=request.assignee_id
        )

        return IssueResponse(**issue_data)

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
    "",
    response_model=List[IssueResponse],
    status_code=status.HTTP_200_OK,
    responses={
        401: {"model": ErrorResponse, "description": "Authentication required"}
    }
)
def get_issues(
    status: Optional[str] = Query(None, description="Filter by status"),
    search: Optional[str] = Query(None, description="Search in title"),
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all issues with optional filtering

    Trace IDs: CL-BE-ISSUE-003
    CIS: DC-DATA-002
    """
    try:
        issue_service = IssueService(db)

        # Get filtered issues
        issues = issue_service.get_issues(status=status, search_term=search)

        return [IssueResponse(**issue) for issue in issues]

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
    "/{issue_id}",
    response_model=IssueResponse,
    status_code=status.HTTP_200_OK,
    responses={
        401: {"model": ErrorResponse, "description": "Authentication required"},
        404: {"model": ErrorResponse, "description": "Issue not found"}
    }
)
def get_issue(
    issue_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get issue by ID

    Trace IDs: CL-BE-ISSUE-003
    """
    try:
        issue_service = IssueService(db)
        issue_data = issue_service.get_issue(issue_id)

        if not issue_data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Issue not found"
            )

        return IssueResponse(**issue_data)

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


@router.put(
    "/{issue_id}",
    response_model=IssueResponse,
    status_code=status.HTTP_200_OK,
    responses={
        400: {"model": ErrorResponse, "description": "Validation error"},
        401: {"model": ErrorResponse, "description": "Authentication required"},
        404: {"model": ErrorResponse, "description": "Issue not found"}
    }
)
def update_issue(
    issue_id: int,
    request: IssueUpdateRequest,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update issue

    Trace IDs: CL-BE-ISSUE-003, STS-TC-INT-005
    CIS: DC-DATA-003
    """
    try:
        issue_service = IssueService(db)

        # Build update dict from non-None fields
        update_data = {}
        if request.title is not None:
            update_data["title"] = request.title
        if request.description is not None:
            update_data["description"] = request.description
        if request.status is not None:
            update_data["status"] = request.status
        if request.priority is not None:
            update_data["priority"] = request.priority
        if request.assignee_id is not None:
            update_data["assignee_id"] = request.assignee_id

        # Update issue
        issue_data = issue_service.update_issue(issue_id, **update_data)

        if not issue_data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Issue not found"
            )

        return IssueResponse(**issue_data)

    except HTTPException:
        raise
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


@router.delete(
    "/{issue_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={
        401: {"model": ErrorResponse, "description": "Authentication required"},
        404: {"model": ErrorResponse, "description": "Issue not found"}
    }
)
def delete_issue(
    issue_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Delete issue (cascade deletes comments)

    Trace IDs: CL-BE-ISSUE-003, STS-TC-INT-006
    CIS: DC-DATA-002
    """
    try:
        issue_service = IssueService(db)

        # Delete issue
        success = issue_service.delete_issue(issue_id)

        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Issue not found"
            )

        return None

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


__all__ = ["router"]
