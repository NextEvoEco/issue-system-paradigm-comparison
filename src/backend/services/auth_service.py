from typing import Optional
from sqlalchemy.orm import Session
from models import User, Session as SessionModel
from repositories.user_repository import UserRepository
from repositories.session_repository import SessionRepository
from utils.auth import hash_password, verify_password, generate_session_token

# CL-BE-005: Authentication Service Class
# Responsibility: Handle authentication business logic including login, registration, and session management
class AuthService:
    def __init__(self):
        self.user_repo = UserRepository()
        self.session_repo = SessionRepository()

    def register(self, db: Session, username: str, password: str) -> User:
        """Register new user with password hashing"""
        if self.user_repo.get_by_username(db, username):
            raise ValueError("Username already exists")

        password_hash = hash_password(password)
        return self.user_repo.create_with_hash(db, username, password_hash)

    def login(self, db: Session, username: str, password: str) -> tuple[User, str]:
        """Authenticate user and create session"""
        user = self.user_repo.get_by_username(db, username)
        if not user or not verify_password(password, user.password_hash):
            raise ValueError("Invalid credentials")

        # Create session token
        token = generate_session_token()
        self.session_repo.create_session(db, user.id, token)

        return user, token

    def validate_session(self, db: Session, token: str) -> Optional[User]:
        """Validate session token and return user"""
        session = self.session_repo.get_valid_session(db, token)
        if not session:
            return None

        return self.user_repo.get(db, session.user_id)

    def logout(self, db: Session, token: str) -> bool:
        """Logout user by deleting session"""
        return self.session_repo.delete_session(db, token)

    def get_current_user(self, db: Session, user_id: int) -> Optional[User]:
        """Get current user by ID"""
        return self.user_repo.get(db, user_id)