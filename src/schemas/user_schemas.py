"""
User Schemas for Request/Response Validation
Trace IDs: CAS-IC-001, CAS-DC-005
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# Request Schemas
class UserRegisterRequest(BaseModel):
    """Schema for user registration request"""
    username: str = Field(..., min_length=3, max_length=50, description="Username")
    password: str = Field(..., min_length=8, max_length=100, description="Password")


class UserLoginRequest(BaseModel):
    """Schema for user login request"""
    username: str = Field(..., description="Username")
    password: str = Field(..., description="Password")


# Response Schemas
class UserResponse(BaseModel):
    """Schema for user response"""
    id: int
    username: str
    created_at: str
    updated_at: Optional[str] = None


class UserLoginResponse(BaseModel):
    """Schema for login response"""
    token: str
    user: UserResponse
    expires_at: str


class UserRegisterResponse(BaseModel):
    """Schema for registration response"""
    id: int
    username: str
    created_at: str


__all__ = [
    "UserRegisterRequest",
    "UserLoginRequest",
    "UserResponse",
    "UserLoginResponse",
    "UserRegisterResponse"
]
