"""
Issue Repository
Trace IDs: CL-BE-ISSUE-002, CAS-AC-005, CAS-DC-004, SDS-DES-DB-002
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import or_
from src.models.issue import Issue

# CL-BE-ISSUE-002: Issue Repository Structure
class IssueRepository:
    """
    Repository class that abstracts database operations for issue entities
    Trace ID: CL-BE-ISSUE-002
    CAS: CAS-AC-005, CAS-DC-004
    SDS: SDS-DES-DB-002
    CIS: DC-DATA-001, DC-DATA-002
    """

    def __init__(self, db: Session):
        """
        Initialize repository with database session
        Trace ID: CL-BE-ISSUE-002
        """
        self.db = db

    # Issue creation method structures
    def create(self, title: str, description: str, status: str,
               priority: str, reporter_id: int,
               assignee_id: Optional[int] = None) -> Issue:
        """
        Create new issue
        Trace ID: CL-BE-ISSUE-002
        CIS: DC-DATA-003
        """
        issue = Issue(
            title=title,
            description=description,
            status=status,
            priority=priority,
            reporter_id=reporter_id,
            assignee_id=assignee_id
        )
        self.db.add(issue)
        self.db.commit()
        self.db.refresh(issue)
        return issue

    # Issue retrieval method structures
    def get_by_id(self, issue_id: int) -> Optional[Issue]:
        """
        Get issue by ID
        Trace ID: CL-BE-ISSUE-002
        """
        return self.db.query(Issue).filter(Issue.id == issue_id).first()

    def get_all(self) -> List[Issue]:
        """
        Get all issues
        Trace ID: CL-BE-ISSUE-002
        """
        return self.db.query(Issue).all()

    # Issue query method structures
    def filter_issues(self, status: Optional[str] = None,
                      search_term: Optional[str] = None) -> List[Issue]:
        """
        Filter issues by status and/or search term
        Trace ID: CL-BE-ISSUE-002
        CIS: DC-DATA-002
        """
        query = self.db.query(Issue)

        # Apply status filter
        if status:
            query = query.filter(Issue.status == status)

        # Apply search filter
        if search_term:
            search_lower = f"%{search_term.lower()}%"
            query = query.filter(Issue.title.ilike(search_lower))

        return query.all()

    # Issue update method structures
    def update(self, issue_id: int, **kwargs) -> Optional[Issue]:
        """
        Update issue fields
        Trace ID: CL-BE-ISSUE-002
        CIS: DC-DATA-003
        """
        issue = self.get_by_id(issue_id)
        if issue:
            for key, value in kwargs.items():
                if hasattr(issue, key) and key != "reporter_id":  # Reporter cannot be modified
                    setattr(issue, key, value)
            self.db.commit()
            self.db.refresh(issue)
        return issue

    # Issue deletion with cascade
    def delete(self, issue_id: int) -> bool:
        """
        Delete issue by ID (cascade deletes comments handled by ORM)
        Trace ID: CL-BE-ISSUE-002
        CIS: DC-DATA-002
        """
        issue = self.get_by_id(issue_id)
        if issue:
            self.db.delete(issue)
            self.db.commit()
            return True
        return False

# PK-BE-ISSUE-001: Issue Service Package Structure
__all__ = ["IssueRepository"]
