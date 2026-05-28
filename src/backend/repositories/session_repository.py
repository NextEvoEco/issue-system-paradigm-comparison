from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from models import Session as SessionModel
from repositories.base import BaseRepository

# CL-BE-012: Session Repository Class
# Responsibility: Handle session data access operations for authentication management
class SessionRepository(BaseRepository[SessionModel]):
    def __init__(self):
        super().__init__(SessionModel)

    def create_session(self, db: Session, user_id: int, token: str) -> SessionModel:
        """Create new session token for user"""
        expires_at = datetime.utcnow() + timedelta(days=7)
        session = SessionModel(user_id=user_id, session_token=token, expires_at=expires_at)
        return self.create(db, session)

    def get_valid_session(self, db: Session, token: str) -> SessionModel | None:
        """Get valid non-expired session by token"""
        return db.query(SessionModel).filter(
            SessionModel.session_token == token,
            SessionModel.expires_at > datetime.utcnow()
        ).first()

    def delete_user_sessions(self, db: Session, user_id: int) -> bool:
        """Delete all sessions for a user"""
        db.query(SessionModel).filter(SessionModel.user_id == user_id).delete()
        db.commit()
        return True

    def delete_session(self, db: Session, token: str) -> bool:
        """Delete specific session by token"""
        session = self.get_valid_session(db, token)
        if session:
            db.delete(session)
            db.commit()
            return True
        return False