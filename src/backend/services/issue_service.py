from typing import List, Optional
from sqlalchemy.orm import Session
from models import Issue, User
from repositories.issue_repository import IssueRepository
from repositories.user_repository import UserRepository
from schemas import IssueCreate, IssueUpdate

# CL-BE-006: Issue Service Class
# Responsibility: Handle issue business logic including CRUD operations and filtering
class IssueService:
    def __init__(self):
        self.issue_repo = IssueRepository()
        self.user_repo = UserRepository()

    def create_issue(self, db: Session, data: IssueCreate, reporter_id: int) -> Issue:
        """Create new issue with default values"""
        issue = Issue(
            title=data.title,
            description=data.description,
            priority=data.priority,
            status="Open",
            reporter_id=reporter_id
        )
        return self.issue_repo.create(db, issue)

    def get_issue(self, db: Session, issue_id: int) -> Optional[Issue]:
        """Get issue by ID"""
        return self.issue_repo.get(db, issue_id)

    def list_issues(self, db: Session, status_filter: Optional[str] = None, search: Optional[str] = None) -> List[Issue]:
        """List issues with optional filtering"""
        if status_filter:
            return self.issue_repo.get_by_status(db, status_filter)
        elif search:
            return self.issue_repo.search_by_title(db, search)
        else:
            return self.issue_repo.get_all(db)

    def update_issue(self, db: Session, issue_id: int, data: IssueUpdate, user_id: int) -> Optional[Issue]:
        """Update issue with permission validation"""
        issue = self.issue_repo.get(db, issue_id)
        if not issue:
            return None

        # Only allow updates by reporter or assignee
        if issue.reporter_id != user_id and issue.assignee_id != user_id:
            raise PermissionError("Not authorized to update this issue")

        # Update fields
        if data.title is not None:
            issue.title = data.title
        if data.description is not None:
            issue.description = data.description
        if data.status is not None:
            issue.status = data.status
        if data.priority is not None:
            issue.priority = data.priority
        if data.assignee_id is not None:
            # Verify assignee exists
            assignee = self.user_repo.get(db, data.assignee_id)
            if not assignee:
                raise ValueError("Assignee not found")
            issue.assignee_id = data.assignee_id

        return self.issue_repo.update(db, issue)

    def delete_issue(self, db: Session, issue_id: int, user_id: int) -> bool:
        """Delete issue with permission validation"""
        issue = self.issue_repo.get(db, issue_id)
        if not issue:
            return False

        # Only allow deletion by reporter
        if issue.reporter_id != user_id:
            raise PermissionError("Not authorized to delete this issue")

        return self.issue_repo.delete(db, issue_id)

    def assign_issue(self, db: Session, issue_id: int, assignee_id: int, user_id: int) -> Optional[Issue]:
        """Assign issue to user"""
        return self.update_issue(db, issue_id, IssueUpdate(assignee_id=assignee_id), user_id)