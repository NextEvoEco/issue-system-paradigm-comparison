"""
API Dependencies

Trace ID: CODE-BE-API-DEPS-001
SDS Trace: SDS-DES-BE-002, SDS-DES-BE-004
CAS Trace: CAS-TC-005, CAS-INT-006
CIS Trace: DC-AUTH-001
"""

from typing import Optional
from fastapi import Depends, Cookie, Header, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.services.auth_service import AuthService
from app.services.issue_service import IssueService
from app.core.exceptions import UnauthorizedException


def get_current_user(
    db: Session = Depends(get_db),
    session_token: Optional[str] = Cookie(default=None),
    authorization: Optional[str] = Header(default=None)
) -> User:
    """
    Dependency to get current authenticated user from session cookie or Authorization header.

    Trace: FN-BE-API-001, CAS-TC-005, CAS-INT-006, DC-AUTH-001

    Args:
        db: Database session (injected)
        session_token: Session token from HttpOnly cookie
        authorization: Authorization header (Bearer token)
        auth_service: Auth service instance (injected)

    Returns:
        Authenticated user

    Raises:
        HTTPException: 401 if not authenticated
    """
    # Try to get token from Authorization header first, then from cookie
    token = None
    if authorization:
        # Extract Bearer token from Authorization header
        if authorization.startswith("Bearer "):
            token = authorization[7:]  # Remove "Bearer " prefix
    elif session_token:
        # Fall back to session cookie
        token = session_token

    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    from app.services.auth_service import AuthService
    auth_service = AuthService()
    user = auth_service.validate_session(db, token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired session"
        )

    return user


# Type alias for authenticated user
CurrentUser = User
