from sqlalchemy.orm import Session
from models import User
from repositories.base import BaseRepository

# CL-BE-009: User Repository Class
# Responsibility: Handle user data access operations with authentication-specific queries
class UserRepository(BaseRepository[User]):
    def __init__(self):
        super().__init__(User)

    def get_by_username(self, db: Session, username: str) -> User | None:
        """Find user by username"""
        return db.query(User).filter(User.username == username).first()

    def create_with_hash(self, db: Session, username: str, password_hash: str) -> User:
        """Create new user with password hash"""
        user = User(username=username, password_hash=password_hash)
        return self.create(db, user)