from fastapi import APIRouter, Depends, HTTPException, Cookie, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from database import get_db
from schemas import LoginRequest, RegisterRequest, UserResponse
from services.auth_service import AuthService
from models import User

router = APIRouter()

# FN-BE-002: Session Validation Middleware Function
# Responsibility: Validate session tokens and inject current user into request context
async def get_current_user(
    db: Session = Depends(get_db),
    session_token: str = Cookie(None)
) -> User:
    """Dependency to get current authenticated user"""
    if not session_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    auth_service = AuthService()
    user = auth_service.validate_session(db, session_token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired session"
        )

    return user

@router.post("/login")
async def login(
    credentials: LoginRequest,
    db: Session = Depends(get_db)
):
    """Authenticate user and create session"""
    try:
        auth_service = AuthService()
        user, token = auth_service.login(db, credentials.username, credentials.password)

        response_data = {
            "id": user.id,
            "username": user.username,
            "created_at": user.created_at.isoformat() if user.created_at else None
        }

        response = JSONResponse(content=response_data)
        response.set_cookie(
            key="session_token",
            value=token,
            httponly=True,
            secure=False,  # Set to True in production with HTTPS
            samesite="lax",
            max_age=7 * 24 * 60 * 60  # 7 days
        )
        return response
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e)
        )

@router.post("/register", response_model=UserResponse)
async def register(
    user_data: RegisterRequest,
    db: Session = Depends(get_db)
):
    """Register new user"""
    try:
        auth_service = AuthService()
        user = auth_service.register(db, user_data.username, user_data.password)
        return user
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.post("/logout")
async def logout(
    db: Session = Depends(get_db),
    session_token: str = Cookie(None)
):
    """Logout user and delete session"""
    if session_token:
        auth_service = AuthService()
        auth_service.logout(db, session_token)

    response = JSONResponse(content={"message": "Logged out successfully"})
    response.delete_cookie("session_token")
    return response

@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    """Get current authenticated user"""
    return current_user