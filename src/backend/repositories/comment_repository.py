from typing import List
from sqlalchemy.orm import Session
from models import Comment
from repositories.base import BaseRepository

# CL-BE-011: Comment Repository Class
# Responsibility: Handle comment data access operations for issue discussions
class CommentRepository(BaseRepository[Comment]):
    def __init__(self):
        super().__init__(Comment)

    def get_by_issue(self, db: Session, issue_id: int) -> List[Comment]:
        """Get all comments for a specific issue"""
        return db.query(Comment).filter(Comment.issue_id == issue_id).order_by(Comment.created_at.desc()).all()

    def create_for_issue(self, db: Session, issue_id: int, author_id: int, content: str) -> Comment:
        """Create new comment for an issue"""
        comment = Comment(issue_id=issue_id, author_id=author_id, content=content)
        return self.create(db, comment)