"""
User Repository
Trace IDs: CL-BE-AUTH-002, CAS-AC-001, CAS-DC-004, SDS-DES-DB-002
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from src.models.user import User

# CL-BE-AUTH-002: User Repository Structure
class UserRepository:
    """
    Repository class that abstracts database operations for user entities
    Trace ID: CL-BE-AUTH-002
    CAS: CAS-AC-001, CAS-DC-004
    SDS: SDS-DES-DB-002
    CIS: DC-DATA-001, DC-DATA-002
    """

    def __init__(self, db: Session):
        """
        Initialize repository with database session
        Trace ID: CL-BE-AUTH-002
        """
        self.db = db

    # User creation method structures
    def create(self, username: str, password_hash: str) -> User:
        """
        Create new user
        Trace ID: CL-BE-AUTH-002
        CIS: DC-DATA-003
        """
        user = User(username=username, password_hash=password_hash)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    # User retrieval method structures
    def get_by_id(self, user_id: int) -> Optional[User]:
        """
        Get user by ID
        Trace ID: CL-BE-AUTH-002
        """
        return self.db.query(User).filter(User.id == user_id).first()

    def get_by_username(self, username: str) -> Optional[User]:
        """
        Get user by username
        Trace ID: CL-BE-AUTH-002
        """
        return self.db.query(User).filter(User.username == username).first()

    def get_all(self) -> List[User]:
        """
        Get all users
        Trace ID: CL-BE-AUTH-002
        """
        return self.db.query(User).all()

    # User update method structures
    def update(self, user_id: int, **kwargs) -> Optional[User]:
        """
        Update user fields
        Trace ID: CL-BE-AUTH-002
        CIS: DC-DATA-003
        """
        user = self.get_by_id(user_id)
        if user:
            for key, value in kwargs.items():
                if hasattr(user, key):
                    setattr(user, key, value)
            self.db.commit()
            self.db.refresh(user)
        return user

    # User query method structures
    def exists_by_username(self, username: str) -> bool:
        """
        Check if username exists
        Trace ID: CL-BE-AUTH-002
        """
        return self.db.query(User).filter(User.username == username).first() is not None

# PK-BE-AUTH-001: Authentication Service Package Structure
__all__ = ["UserRepository"]
