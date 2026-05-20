"""
User Pydantic Schemas

Trace ID: CODE-BE-SCHEMA-USER-001
SDS Trace: SDS-DES-BE-003, SDS-XCUT-VAL-001
CAS Trace: CAS-DC-004, CAS-INT-002
CIS Trace: DC-AUTH-001, DC-AUTH-002
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator


class UserBase(BaseModel):
    """Base user schema with common fields.

    Trace: SC-BE-USER-001
    """
    username: str = Field(..., min_length=3, max_length=50)


class UserCreate(UserBase):
    """Schema for user registration.

    Trace: SC-BE-USER-002, BR-AUTH-001
    """
    password: str = Field(..., min_length=8, max_length=100)

    @field_validator('username')
    @classmethod
    def validate_username(cls, v: str) -> str:
        """Validate username format.

        Trace: FN-BE-VAL-001, BR-AUTH-001
        """
        if not v:
            raise ValueError('username cannot be empty')
        if len(v) < 3:
            raise ValueError('username must be at least 3 characters')
        if len(v) > 50:
            raise ValueError('username must not exceed 50 characters')
        return v

    @field_validator('password')
    @classmethod
    def validate_password(cls, v: str) -> str:
        """Validate password strength.

        Trace: FN-BE-VAL-002, BR-AUTH-002
        """
        if not v:
            raise ValueError('password cannot be empty')
        if len(v) < 8:
            raise ValueError('password must be at least 8 characters')
        return v


class LoginRequest(BaseModel):
    """Schema for login request.

    Trace: SC-BE-USER-003, FR-AUTH-002
    """
    username: str = Field(..., min_length=1)
    password: str = Field(..., min_length=1)


class UserResponse(UserBase):
    """Schema for user response.

    Trace: SC-BE-USER-004, FR-AUTH-004
    """
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class AuthResponse(BaseModel):
    """Schema for authentication response.

    Trace: SC-BE-USER-005, FR-AUTH-003
    """
    user: UserResponse
    token: str
    message: str = "Authentication successful"
