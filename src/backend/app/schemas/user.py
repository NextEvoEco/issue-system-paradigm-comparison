"""
User Pydantic Schemas with User Management Support

Trace ID: CODE-BE-SCHEMA-USER-001
SDS Trace: SDS-DES-BE-003, SDS-XCUT-VAL-001, SDS-DES-APP-005
CAS Trace: CAS-DC-004, CAS-INT-002, CAS-INT-API-003
CIS Trace: DC-AUTH-001, DC-AUTH-002, DC-USER-002, DC-USER-003, DC-ERROR-002
CSS Trace: FL-BE-011, FL-BE-024
"""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, EmailStr, field_validator
import re


class UserStatus(str):
    """User account status enumeration."""
    ACTIVE = "active"
    INACTIVE = "inactive"


class UserBase(BaseModel):
    """Base user schema with common fields.

    Enhanced for user management with email support.

    Trace: SC-BE-USER-001, FL-BE-011
    """
    username: str = Field(..., min_length=3, max_length=50, description="Unique username")
    email: Optional[EmailStr] = Field(None, description="User email address (optional)")


class UserCreate(UserBase):
    """Schema for user registration.

    Enhanced with email validation and account status defaults.

    Trace: SC-BE-USER-002, BR-AUTH-001, BR-USER-001
    """
    password: str = Field(..., min_length=8, max_length=100, description="User password")
    email: Optional[str] = Field(None, max_length=255, description="User email address (optional)")

    @field_validator('username')
    @classmethod
    def validate_username(cls, v: str) -> str:
        """Validate username format (alphanumeric, hyphens, underscores only).

        Trace: FN-BE-VAL-001, BR-AUTH-001, BR-USER-001
        """
        if not v:
            raise ValueError('username cannot be empty')
        if len(v) < 3:
            raise ValueError('username must be at least 3 characters')
        if len(v) > 50:
            raise ValueError('username must not exceed 50 characters')
        if not re.match(r'^[a-zA-Z0-9_-]+$', v):
            raise ValueError('username can only contain letters, numbers, hyphens, and underscores')
        return v

    @field_validator('email')
    @classmethod
    def validate_email(cls, v: Optional[str]) -> Optional[str]:
        """Validate email format if provided.

        Trace: BR-USER-001
        """
        if v and v.strip():
            if '@' not in v or '.' not in v.split('@')[1]:
                raise ValueError('email must be a valid email address')
            return v.strip()
        return None

    @field_validator('password')
    @classmethod
    def validate_password(cls, v: str) -> str:
        """Validate password strength.

        Trace: FN-BE-VAL-002, BR-AUTH-002, BR-USER-003
        """
        if not v:
            raise ValueError('password cannot be empty')
        if len(v) < 8:
            raise ValueError('password must be at least 8 characters')
        if len(v) > 128:
            raise ValueError('password must not exceed 128 characters')
        return v


class LoginRequest(BaseModel):
    """Schema for login request.

    Trace: SC-BE-USER-003, FR-AUTH-002
    """
    username: str = Field(..., min_length=1)
    password: str = Field(..., min_length=1)


class UserProfileUpdate(BaseModel):
    """Schema for user profile update.

    Trace: FR-USER-004, BR-USER-001, BR-USER-002, DC-USER-002
    """
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    email: Optional[str] = Field(None, max_length=255)

    @field_validator('username')
    @classmethod
    def validate_username(cls, v: Optional[str]) -> Optional[str]:
        """Validate username format if provided."""
        if v:
            if len(v) < 3:
                raise ValueError('username must be at least 3 characters')
            if len(v) > 50:
                raise ValueError('username must not exceed 50 characters')
            if not re.match(r'^[a-zA-Z0-9_-]+$', v):
                raise ValueError('username can only contain letters, numbers, hyphens, and underscores')
            return v.strip()
        return None

    @field_validator('email')
    @classmethod
    def validate_email(cls, v: Optional[str]) -> Optional[str]:
        """Validate email format if provided."""
        if v and v.strip():
            if '@' not in v or '.' not in v.split('@')[1]:
                raise ValueError('email must be a valid email address')
            return v.strip()
        return None


class PasswordChange(BaseModel):
    """Schema for password change.

    Trace: FR-USER-005, BR-USER-003, DC-USER-003
    """
    current_password: str = Field(..., min_length=1, description="Current password for verification")
    new_password: str = Field(..., min_length=8, max_length=100, description="New password")
    confirm_password: str = Field(..., min_length=8, max_length=100, description="Confirm new password")

    @field_validator('new_password')
    @classmethod
    def validate_new_password(cls, v: str) -> str:
        """Validate new password strength."""
        if len(v) < 8:
            raise ValueError('new password must be at least 8 characters')
        if len(v) > 128:
            raise ValueError('new password must not exceed 128 characters')
        return v

    @field_validator('confirm_password')
    @classmethod
    def passwords_match(cls, v: str, info) -> str:
        """Ensure new password and confirmation match."""
        if 'new_password' in info.data and v != info.data['new_password']:
            raise ValueError('passwords do not match')
        return v


class UserStatusUpdate(BaseModel):
    """Schema for user account status update (admin only).

    Trace: FR-USER-006, DC-USER-004, DC-USER-005
    """
    status: str = Field(..., description="Account status: 'active' or 'inactive'")

    @field_validator('status')
    @classmethod
    def validate_status(cls, v: str) -> str:
        """Validate status value."""
        if v not in [UserStatus.ACTIVE, UserStatus.INACTIVE]:
            raise ValueError("status must be either 'active' or 'inactive'")
        return v


class UserResponse(UserBase):
    """Schema for user response.

    Enhanced with user management fields.

    Trace: SC-BE-USER-004, FR-AUTH-004, FR-USER-001
    """
    id: int
    status: str = Field(default="active", description="Account status")
    created_at: datetime
    updated_at: Optional[datetime] = None
    email: Optional[str] = None

    class Config:
        from_attributes = True


class UserProfileResponse(UserResponse):
    """Schema for user profile response with additional details.

    Trace: FR-USER-001, DC-USER-002
    """
    is_active: bool = Field(default=True, description="Whether account is active")
    is_deleted: bool = Field(default=False, description="Whether account is soft deleted")


class UserListResponse(BaseModel):
    """Schema for user list response with pagination.

    Trace: FR-USER-002, FR-USER-003, DC-USER-005
    """
    users: List[UserProfileResponse]
    total: int = Field(..., description="Total number of users")
    page: int = Field(default=1, description="Current page number")
    page_size: int = Field(default=20, description="Number of users per page")


class AuthResponse(BaseModel):
    """Schema for authentication response.

    Trace: SC-BE-USER-005, FR-AUTH-003
    """
    user: UserResponse
    token: str
    message: str = "Authentication successful"
