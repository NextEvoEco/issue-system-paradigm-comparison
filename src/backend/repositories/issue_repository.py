from typing import List
from sqlalchemy.orm import Session
from models import Issue
from repositories.base import BaseRepository

# CL-BE-010: Issue Repository Class
# Responsibility: Handle issue data access operations with filtering and search capabilities
class IssueRepository(BaseRepository[Issue]):
    def __init__(self):
        super().__init__(Issue)

    def get_by_status(self, db: Session, status: str) -> List[Issue]:
        """Get issues filtered by status"""
        return db.query(Issue).filter(Issue.status == status).all()

    def search_by_title(self, db: Session, keyword: str) -> List[Issue]:
        """Search issues by title keyword"""
        return db.query(Issue).filter(Issue.title.contains(keyword)).all()

    def get_user_reported(self, db: Session, user_id: int) -> List[Issue]:
        """Get issues reported by specific user"""
        return db.query(Issue).filter(Issue.reporter_id == user_id).all()

    def get_user_assigned(self, db: Session, user_id: int) -> List[Issue]:
        """Get issues assigned to specific user"""
        return db.query(Issue).filter(Issue.assignee_id == user_id).all()