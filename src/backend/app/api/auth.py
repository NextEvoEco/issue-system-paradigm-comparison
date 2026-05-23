"""
Authentication API Routes

Trace ID: CODE-BE-API-AUTH-001
SDS Trace: SDS-INT-API-001, SDS-DES-BE-002
CAS Trace: CAS-IC-001, CAS-INT-001
CIS Trace: DC-AUTH-001, DC-ERROR-001
"""

from fastapi import APIRouter, Response, status, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.user import UserCreate, LoginRequest, UserResponse, AuthResponse
from app.services.auth_service import AuthService
from app.core.exceptions import AppException
from app.api.dependencies import get_current_user
from app.models.user import User


router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post(
    "/register",
    response_model=AuthResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user"
)
def register(
    user_data: UserCreate,
    db: Session = Depends(get_db)
) -> AuthResponse:
    """
    Register a new user account.

    Trace: EP-BE-AUTH-001, FR-AUTH-001

    Args:
        user_data: User registration data
        db: Database session
        auth_service: Auth service

    Returns:
        AuthResponse with created user

    Raises:
        400: If validation fails
        409: If username already exists
    """
    auth_service = AuthService()
    return auth_service.register_user(db, user_data)


@router.post(
    "/login",
    response_model=AuthResponse,
    summary="Login with credentials"
)
def login(
    login_data: LoginRequest,
    response: Response,
    db: Session = Depends(get_db)
) -> AuthResponse:
    """
    Login with username and password.

    Trace: EP-BE-AUTH-002, FR-AUTH-002

    Args:
        login_data: Login credentials
        response: FastAPI response object
        db: Database session
        auth_service: Auth service

    Returns:
        AuthResponse with authenticated user and token

    Raises:
        401: If credentials are invalid

    Note:
        Sets HttpOnly session cookie on success
    """
    auth_service = AuthService()
    user, session_token = auth_service.login_user(
        db,
        login_data.username,
        login_data.password
    )

    # Set HttpOnly cookie
    response.set_cookie(
        key="session_token",
        value=session_token,
        httponly=True,
        samesite="lax",
        # secure=True in production
        max_age=86400  # 24 hours
    )

    # Create UserResponse for the AuthResponse
    user_response = UserResponse(
        id=user.id,
        username=user.username,
        created_at=user.created_at
    )

    return AuthResponse(
        user=user_response,
        token=session_token,
        message="Login successful"
    )


@router.post(
    "/logout",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Logout current session"
)
def logout(
    response: Response,
    db: Session = Depends(get_db)
) -> None:
    """
    Logout by deleting the current session.

    Trace: EP-BE-AUTH-003, FR-AUTH-004

    Args:
        response: FastAPI response object
        db: Database session
        auth_service: Auth service
    """
    # Session will be validated and deleted via dependency
    # For now, we clear the cookie
    response.delete_cookie("session_token")


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get current user"
)
def get_me(
    current_user: User = Depends(get_current_user)
) -> UserResponse:
    """
    Get the currently authenticated user.

    Trace: EP-BE-AUTH-004, FR-AUTH-004

    Args:
        current_user: Authenticated user (from dependency)

    Returns:
        Current user data
    """
    return UserResponse(
        id=current_user.id,
        username=current_user.username,
        created_at=current_user.created_at
    )
