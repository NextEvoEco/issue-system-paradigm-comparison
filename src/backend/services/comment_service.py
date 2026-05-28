from typing import List, Optional
from sqlalchemy.orm import Session
from models import Comment, Issue
from repositories.comment_repository import CommentRepository
from repositories.issue_repository import IssueRepository
from schemas import CommentCreate

# CL-BE-007: Comment Service Class
# Responsibility: Handle comment business logic for issue discussions
class CommentService:
    def __init__(self):
        self.comment_repo = CommentRepository()
        self.issue_repo = IssueRepository()

    def create_comment(self, db: Session, issue_id: int, content: str, author_id: int) -> Comment:
        """Create new comment on issue"""
        # Verify issue exists
        issue = self.issue_repo.get(db, issue_id)
        if not issue:
            raise ValueError("Issue not found")

        return self.comment_repo.create_for_issue(db, issue_id, author_id, content)

    def get_issue_comments(self, db: Session, issue_id: int) -> List[Comment]:
        """Get all comments for an issue"""
        # Verify issue exists
        issue = self.issue_repo.get(db, issue_id)
        if not issue:
            raise ValueError("Issue not found")

        return self.comment_repo.get_by_issue(db, issue_id)

    def delete_comment(self, db: Session, comment_id: int, user_id: int) -> bool:
        """Delete comment with authorization check"""
        comment = self.comment_repo.get(db, comment_id)
        if not comment:
            return False

        # Only allow deletion by author
        if comment.author_id != user_id:
            raise PermissionError("Not authorized to delete this comment")

        return self.comment_repo.delete(db, comment_id)