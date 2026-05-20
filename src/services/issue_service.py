"""
Issue Service
Trace IDs: CL-BE-ISSUE-001, CAS-AC-004, CAS-DC-003
"""

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session
from src.repositories.issue_repository import IssueRepository
from src.repositories.user_repository import UserRepository
from src.models.issue import Issue


# CL-BE-ISSUE-001: Issue Service Structure
class IssueService:
    """
    Service class that contains issue business logic and coordinates issue operations
    Trace ID: CL-BE-ISSUE-001
    CAS: CAS-AC-004, CAS-DC-003
    SDS: SDS-DES-BE-002
    CIS: DC-DATA-001, DC-DATA-003
    """

    # Valid issue statuses
    VALID_STATUSES = ["Open", "In Progress", "Resolved", "Closed"]

    # Valid issue priorities
    VALID_PRIORITIES = ["Low", "Medium", "High", "Critical"]

    def __init__(self, db: Session):
        """
        Initialize issue service with database session
        Trace ID: CL-BE-ISSUE-001
        """
        self.db = db
        self.issue_repo = IssueRepository(db)
        self.user_repo = UserRepository(db)

    # FN-BE-ISSUE-001: Issue Validation Function Structure
    def _validate_issue_data(self, title: str, status: str, priority: str,
                            reporter_id: int, assignee_id: Optional[int] = None) -> None:
        """
        Validate issue data before creation or update
        Trace ID: FN-BE-ISSUE-001
        CIS: DC-DATA-003
        """
        # Validate title
        if not title or not title.strip():
            raise ValueError("Issue title is required")

        if len(title) > 200:
            raise ValueError("Issue title cannot exceed 200 characters")

        # Validate status
        if status not in self.VALID_STATUSES:
            raise ValueError(f"Invalid status. Must be one of: {', '.join(self.VALID_STATUSES)}")

        # Validate priority
        if priority not in self.VALID_PRIORITIES:
            raise ValueError(f"Invalid priority. Must be one of: {', '.join(self.VALID_PRIORITIES)}")

        # Validate reporter exists
        reporter = self.user_repo.get_by_id(reporter_id)
        if not reporter:
            raise ValueError(f"Reporter with ID {reporter_id} does not exist")

        # Validate assignee if provided
        if assignee_id is not None:
            assignee = self.user_repo.get_by_id(assignee_id)
            if not assignee:
                raise ValueError(f"Assignee with ID {assignee_id} does not exist")

    # Issue creation method structures
    def create_issue(self, title: str, description: str, status: str,
                    priority: str, reporter_id: int,
                    assignee_id: Optional[int] = None) -> Dict[str, Any]:
        """
        Create new issue with validation
        Trace ID: CL-BE-ISSUE-001
        CIS: DC-DATA-003
        """
        # Validate issue data
        self._validate_issue_data(title, status, priority, reporter_id, assignee_id)

        # Set default status if not provided
        if not status:
            status = "Open"

        # Set default priority if not provided
        if not priority:
            priority = "Medium"

        # Create issue
        issue = self.issue_repo.create(
            title=title.strip(),
            description=description.strip() if description else None,
            status=status,
            priority=priority,
            reporter_id=reporter_id,
            assignee_id=assignee_id
        )

        # Return issue info
        return self._issue_to_dict(issue)

    # Issue retrieval method structures
    def get_issue(self, issue_id: int) -> Optional[Dict[str, Any]]:
        """
        Get issue by ID
        Trace ID: CL-BE-ISSUE-001
        """
        issue = self.issue_repo.get_by_id(issue_id)
        if not issue:
            return None

        return self._issue_to_dict(issue)

    def get_issues(self, status: Optional[str] = None,
                   search_term: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Get all issues with optional filtering
        Trace ID: CL-BE-ISSUE-001
        CIS: DC-DATA-002
        """
        # Validate status filter
        if status and status not in self.VALID_STATUSES:
            raise ValueError(f"Invalid status. Must be one of: {', '.join(self.VALID_STATUSES)}")

        # Get filtered issues
        issues = self.issue_repo.filter_issues(status=status, search_term=search_term)

        # Convert to dict list
        return [self._issue_to_dict(issue) for issue in issues]

    # Issue update method structures
    def update_issue(self, issue_id: int, **kwargs) -> Optional[Dict[str, Any]]:
        """
        Update issue fields with validation
        Trace ID: CL-BE-ISSUE-001
        CIS: DC-DATA-003
        """
        # Get existing issue
        issue = self.issue_repo.get_by_id(issue_id)
        if not issue:
            return None

        # Validate status if provided
        if "status" in kwargs and kwargs["status"]:
            if kwargs["status"] not in self.VALID_STATUSES:
                raise ValueError(f"Invalid status. Must be one of: {', '.join(self.VALID_STATUSES)}")

        # Validate priority if provided
        if "priority" in kwargs and kwargs["priority"]:
            if kwargs["priority"] not in self.VALID_PRIORITIES:
                raise ValueError(f"Invalid priority. Must be one of: {', '.join(self.VALID_PRIORITIES)}")

        # Validate title if provided
        if "title" in kwargs and kwargs["title"]:
            if not kwargs["title"].strip():
                raise ValueError("Issue title cannot be empty")
            if len(kwargs["title"]) > 200:
                raise ValueError("Issue title cannot exceed 200 characters")
            kwargs["title"] = kwargs["title"].strip()

        # Validate description if provided
        if "description" in kwargs and kwargs["description"]:
            kwargs["description"] = kwargs["description"].strip()

        # Validate assignee if provided
        if "assignee_id" in kwargs and kwargs["assignee_id"] is not None:
            assignee = self.user_repo.get_by_id(kwargs["assignee_id"])
            if not assignee:
                raise ValueError(f"Assignee with ID {kwargs['assignee_id']} does not exist")

        # Update issue
        updated_issue = self.issue_repo.update(issue_id, **kwargs)

        return self._issue_to_dict(updated_issue) if updated_issue else None

    # Issue deletion method structures
    def delete_issue(self, issue_id: int) -> bool:
        """
        Delete issue by ID (cascade deletes comments)
        Trace ID: CL-BE-ISSUE-001
        CIS: DC-DATA-002
        """
        return self.issue_repo.delete(issue_id)

    # Helper method to convert issue to dict
    def _issue_to_dict(self, issue: Issue) -> Dict[str, Any]:
        """
        Convert issue model to dictionary
        Trace ID: CL-BE-ISSUE-001
        """
        return {
            "id": issue.id,
            "title": issue.title,
            "description": issue.description,
            "status": issue.status,
            "priority": issue.priority,
            "reporter_id": issue.reporter_id,
            "assignee_id": issue.assignee_id,
            "created_at": issue.created_at.isoformat() if issue.created_at else None,
            "updated_at": issue.updated_at.isoformat() if issue.updated_at else None
        }


# PK-BE-ISSUE-001: Issue Service Package Structure
__all__ = ["IssueService"]
