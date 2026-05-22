"""
Authentication Middleware for Session Validation
Trace IDs: CAS-XCUT-001, CAS-SEC-002, CIS-DC-AUTH-003, DC-AUTH-004
"""

from fastapi import HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from typing import Optional
from src.models.database import get_db
from src.services.auth_service import AuthService


# HTTP Bearer token security scheme
security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> dict:
    """
    Validate session token and return current user info

    Trace IDs: CAS-XCUT-001, CAS-SEC-002
    CIS: DC-AUTH-003, DC-AUTH-004

    Raises:
        HTTPException: 401 if token is invalid or expired
    """
    token = credentials.credentials

    # Validate session
    auth_service = AuthService(db)
    user_info = auth_service.validate_session(token)

    if not user_info:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return user_info


async def optional_auth(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(HTTPBearer(auto_error=False)),
    db: Session = Depends(get_db)
) -> Optional[dict]:
    """
    Optional authentication - returns user info if token is valid, None otherwise

    Trace IDs: CAS-XCUT-001
    CIS: DC-AUTH-004
    """
    if not credentials:
        return None

    token = credentials.credentials
    auth_service = AuthService(db)
    user_info = auth_service.validate_session(token)

    return user_info


__all__ = ["get_current_user", "optional_auth"]
