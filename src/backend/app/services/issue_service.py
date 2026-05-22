"""
Issue Service

Trace ID: CODE-BE-SERVICE-ISSUE-001
SDS Trace: SDS-DES-BE-003
CAS Trace: CAS-AC-002, CAS-DC-004
CIS Trace: DC-ISSUE-001, DC-ISSUE-003, DC-ISSUE-004, DC-DATA-001
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.issue import Issue
from app.models.user import User
from app.schemas.issue import IssueCreate, IssueUpdate, IssueStatus
from app.core.exceptions import (
    NotFoundException,
    ForbiddenException,
    ValidationException
)


class IssueService:
    """
    Issue service handling issue CRUD operations.

    Trace: SV-BE-ISSUE-001
    """

    def list_issues(
        self,
        db: Session,
        status: Optional[str] = None,
        search: Optional[str] = None
    ) -> tuple[List[Issue], int]:
        """
        List issues with optional filtering.

        Trace: FN-BE-ISSUE-001, FR-ISSUE-006, FR-ISSUE-007, DC-ISSUE-004

        Args:
            db: Database session
            status: Optional status filter
            search: Optional search term for title

        Returns:
            Tuple of (issues list, total count)
        """
        query = db.query(Issue)

        # Apply filters using OR logic (disjunctive)
        if status or search:
            filters = []
            if status:
                filters.append(Issue.status == status)
            if search:
                filters.append(Issue.title.ilike(f"%{search}%"))
            if filters:
                query = query.filter(or_(*filters))

        issues = query.order_by(Issue.created_at.desc()).all()
        total = len(issues)

        return issues, total

    def get_issue(
        self,
        db: Session,
        issue_id: int
    ) -> Issue:
        """
        Get issue by ID.

        Trace: FN-BE-ISSUE-002, FR-ISSUE-005

        Args:
            db: Database session
            issue_id: Issue ID

        Returns:
            Issue object

        Raises:
            NotFoundException: If issue not found
        """
        issue = db.query(Issue).filter(Issue.id == issue_id).first()
        if not issue:
            raise NotFoundException(
                "Issue not found",
                details={"issue_id": issue_id}
            )
        return issue

    def create_issue(
        self,
        db: Session,
        issue_data: IssueCreate,
        reporter_id: int
    ) -> Issue:
        """
        Create a new issue.

        Trace: FN-BE-ISSUE-003, FR-ISSUE-001

        Args:
            db: Database session
            issue_data: Issue creation data
            reporter_id: ID of user creating the issue

        Returns:
            Created issue

        Raises:
            ValidationException: If assignee doesn't exist
        """
        # Validate assignee if provided
        if issue_data.assignee_id:
            assignee = db.query(User).filter(
                User.id == issue_data.assignee_id
            ).first()
            if not assignee:
                raise ValidationException(
                    "Assignee not found",
                    details={"field": "assignee_id"}
                )

        # Create issue
        db_issue = Issue(
            title=issue_data.title,
            description=issue_data.description,
            status=IssueStatus.OPEN,
            priority=issue_data.priority,
            assignee_id=issue_data.assignee_id,
            reporter_id=reporter_id
        )
        db.add(db_issue)
        db.commit()
        db.refresh(db_issue)

        return db_issue

    def update_issue(
        self,
        db: Session,
        issue_id: int,
        issue_data: IssueUpdate,
        user_id: int
    ) -> Issue:
        """
        Update an existing issue.

        Trace: FN-BE-ISSUE-004, FR-ISSUE-003, DC-ISSUE-003

        Args:
            db: Database session
            issue_id: Issue ID
            issue_data: Issue update data
            user_id: ID of user making the update

        Returns:
            Updated issue

        Raises:
            NotFoundException: If issue not found
            ForbiddenException: If user lacks permission
            ValidationException: If assignee doesn't exist
        """
        issue = self.get_issue(db, issue_id)

        # Check permission: reporter or assignee can edit
        if issue.reporter_id != user_id and issue.assignee_id != user_id:
            raise ForbiddenException(
                "You don't have permission to edit this issue",
                details={"issue_id": issue_id}
            )

        # Validate assignee if provided
        if issue_data.assignee_id is not None:
            assignee = db.query(User).filter(
                User.id == issue_data.assignee_id
            ).first()
            if not assignee:
                raise ValidationException(
                    "Assignee not found",
                    details={"field": "assignee_id"}
                )

        # Update fields
        update_data = issue_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(issue, field, value)

        db.commit()
        db.refresh(issue)

        return issue

    def delete_issue(
        self,
        db: Session,
        issue_id: int,
        user_id: int
    ) -> None:
        """
        Delete an issue.

        Trace: FN-BE-ISSUE-005, FR-ISSUE-004, DC-ISSUE-003

        Args:
            db: Database session
            issue_id: Issue ID
            user_id: ID of user attempting deletion

        Raises:
            NotFoundException: If issue not found
            ForbiddenException: If user is not the reporter
        """
        issue = self.get_issue(db, issue_id)

        # Only reporter can delete
        if issue.reporter_id != user_id:
            raise ForbiddenException(
                "Only the reporter can delete this issue",
                details={"issue_id": issue_id}
            )

        db.delete(issue)
        db.commit()
