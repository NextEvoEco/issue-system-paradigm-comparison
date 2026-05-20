"""
Issues API Routes

Trace ID: CODE-BE-API-ISSUE-001
SDS Trace: SDS-INT-API-001, SDS-DES-BE-002
CAS Trace: CAS-IC-001, CAS-INT-001
CIS Trace: DC-ISSUE-001, DC-ISSUE-003, DC-ISSUE-004
"""

from typing import Optional
from fastapi import APIRouter, status, Query, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.issue import (
    IssueCreate,
    IssueUpdate,
    IssueResponse,
    IssueListResponse
)
from app.services.issue_service import IssueService
from app.db.session import get_db
from app.api.dependencies import get_current_user
from app.models.user import User


router = APIRouter(prefix="/api/issues", tags=["Issues"])


@router.get(
    "",
    response_model=IssueListResponse,
    summary="List all issues"
)
def list_issues(
    *,
    status: Optional[str] = Query(None, description="Filter by status"),
    search: Optional[str] = Query(None, description="Search in title"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> IssueListResponse:
    """
    List issues with optional filtering.

    Trace: EP-BE-ISSUE-001, FR-ISSUE-006, FR-ISSUE-007, DC-ISSUE-004

    Args:
        status: Optional status filter (Open, In Progress, Done)
        search: Optional search term for title
        db: Database session
        current_user: Authenticated user
        issue_service: Issue service

    Returns:
        List of issues matching filters
    """
    from app.services.issue_service import IssueService
    issue_service = IssueService()
    issues, total = issue_service.list_issues(db, status=status, search=search)

    return IssueListResponse(
        issues=[
            IssueResponse(
                id=issue.id,
                title=issue.title,
                description=issue.description,
                status=issue.status,
                priority=issue.priority,
                assignee_id=issue.assignee_id,
                reporter_id=issue.reporter_id,
                created_at=issue.created_at,
                updated_at=issue.updated_at
            )
            for issue in issues
        ],
        total=total
    )


@router.get(
    "/{issue_id}",
    response_model=IssueResponse,
    summary="Get issue by ID"
)
def get_issue(
    issue_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> IssueResponse:
    """
    Get a specific issue by ID.

    Trace: EP-BE-ISSUE-002, FR-ISSUE-005

    Args:
        issue_id: Issue ID
        db: Database session
        current_user: Authenticated user
        issue_service: Issue service

    Returns:
        Issue details

    Raises:
        404: If issue not found
    """
    from app.services.issue_service import IssueService
    issue_service = IssueService()
    issue = issue_service.get_issue(db, issue_id)

    return IssueResponse(
        id=issue.id,
        title=issue.title,
        description=issue.description,
        status=issue.status,
        priority=issue.priority,
        assignee_id=issue.assignee_id,
        reporter_id=issue.reporter_id,
        created_at=issue.created_at,
        updated_at=issue.updated_at
    )


@router.post(
    "",
    response_model=IssueResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new issue"
)
def create_issue(
    issue_data: IssueCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> IssueResponse:
    """
    Create a new issue.

    Trace: EP-BE-ISSUE-003, FR-ISSUE-001

    Args:
        issue_data: Issue creation data
        db: Database session
        current_user: Authenticated user (becomes reporter)
        issue_service: Issue service

    Returns:
        Created issue

    Raises:
        400: If validation fails
    """
    from app.services.issue_service import IssueService
    issue_service = IssueService()
    issue = issue_service.create_issue(db, issue_data, current_user.id)

    return IssueResponse(
        id=issue.id,
        title=issue.title,
        description=issue.description,
        status=issue.status,
        priority=issue.priority,
        assignee_id=issue.assignee_id,
        reporter_id=issue.reporter_id,
        created_at=issue.created_at,
        updated_at=issue.updated_at
    )


@router.put(
    "/{issue_id}",
    response_model=IssueResponse,
    summary="Update an issue"
)
def update_issue(
    issue_id: int,
    issue_data: IssueUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> IssueResponse:
    """
    Update an existing issue.

    Trace: EP-BE-ISSUE-004, FR-ISSUE-003, DC-ISSUE-003

    Args:
        issue_id: Issue ID
        issue_data: Issue update data
        db: Database session
        current_user: Authenticated user (must be reporter or assignee)
        issue_service: Issue service

    Returns:
        Updated issue

    Raises:
        403: If user lacks permission
        404: If issue not found
        400: If validation fails
    """
    from app.services.issue_service import IssueService
    issue_service = IssueService()
    issue = issue_service.update_issue(db, issue_id, issue_data, current_user.id)

    return IssueResponse(
        id=issue.id,
        title=issue.title,
        description=issue.description,
        status=issue.status,
        priority=issue.priority,
        assignee_id=issue.assignee_id,
        reporter_id=issue.reporter_id,
        created_at=issue.created_at,
        updated_at=issue.updated_at
    )


@router.delete(
    "/{issue_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete an issue"
)
def delete_issue(
    issue_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> None:
    """
    Delete an issue.

    Trace: EP-BE-ISSUE-005, FR-ISSUE-004, DC-ISSUE-003

    Args:
        issue_id: Issue ID
        db: Database session
        current_user: Authenticated user (must be reporter)
        issue_service: Issue service

    Raises:
        403: If user is not the reporter
        404: If issue not found
    """
    from app.services.issue_service import IssueService
    issue_service = IssueService()
    issue_service.delete_issue(db, issue_id, current_user.id)
