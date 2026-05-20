"""
Authentication API Routes
Trace IDs: CL-BE-AUTH-003, CAS-INT-001, CAS-IC-001
"""

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from src.models.database import get_db
from src.services.auth_service import AuthService
from src.schemas.user_schemas import (
    UserRegisterRequest,
    UserLoginRequest,
    UserRegisterResponse,
    UserLoginResponse
)
from src.schemas.error_schemas import ErrorResponse


# CL-BE-AUTH-003: Authentication Endpoint Structure
router = APIRouter(
    prefix="/api/auth",
    tags=["authentication"]
)


@router.post(
    "/register",
    response_model=UserRegisterResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        400: {"model": ErrorResponse, "description": "Validation error or duplicate username"}
    }
)
def register(
    request: UserRegisterRequest,
    db: Session = Depends(get_db)
):
    """
    Register new user

    Trace IDs: CL-BE-AUTH-003, STS-TC-INT-001
    CIS: DC-AUTH-001, DC-AUTH-002
    """
    try:
        auth_service = AuthService(db)

        # Create user
        user_data = auth_service.register(
            username=request.username,
            password=request.password
        )

        return UserRegisterResponse(**user_data)

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


@router.post(
    "/login",
    response_model=UserLoginResponse,
    status_code=status.HTTP_200_OK,
    responses={
        401: {"model": ErrorResponse, "description": "Invalid credentials"}
    }
)
def login(
    request: UserLoginRequest,
    db: Session = Depends(get_db)
):
    """
    Login user and create session

    Trace IDs: CL-BE-AUTH-003, STS-TC-INT-002
    CIS: DC-AUTH-001, DC-AUTH-003
    """
    try:
        auth_service = AuthService(db)

        # Authenticate user
        login_data = auth_service.login(
            username=request.username,
            password=request.password
        )

        return UserLoginResponse(**login_data)

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


__all__ = ["router"]
