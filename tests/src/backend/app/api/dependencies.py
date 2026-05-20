"""
API Dependencies

Trace ID: CODE-BE-API-DEPS-001
SDS Trace: SDS-DES-BE-002, SDS-DES-BE-004
CAS Trace: CAS-TC-005, CAS-INT-006
CIS Trace: DC-AUTH-001
"""

from typing import Optional
from fastapi import Depends, Cookie, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.services.auth_service import AuthService
from app.services.issue_service import IssueService
from app.core.exceptions import UnauthorizedException


def get_current_user(
    db: Session = Depends(get_db),
    session_token: Optional[str] = Cookie(default=None)
) -> User:
    """
    Dependency to get current authenticated user from session cookie.

    Trace: FN-BE-API-001, CAS-TC-005, CAS-INT-006, DC-AUTH-001

    Args:
        db: Database session (injected)
        session_token: Session token from HttpOnly cookie
        auth_service: Auth service instance (injected)

    Returns:
        Authenticated user

    Raises:
        HTTPException: 401 if not authenticated
    """
    if not session_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    from app.services.auth_service import AuthService
    auth_service = AuthService()
    user = auth_service.validate_session(db, session_token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired session"
        )

    return user


# Type alias for authenticated user
CurrentUser = User
