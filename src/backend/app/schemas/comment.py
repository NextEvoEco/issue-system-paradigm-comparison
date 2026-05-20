"""
Comment Pydantic Schemas

Trace ID: CODE-BE-SCHEMA-COMMENT-001
SDS Trace: SDS-DES-BE-003, SDS-XCUT-VAL-001
CAS Trace: CAS-DC-004, CAS-INT-002
CIS Trace: DC-COMMENT-001
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator


class CommentBase(BaseModel):
    """Base comment schema with common fields.

    Trace: SC-BE-COMMENT-001
    """
    content: str = Field(..., min_length=1, max_length=5000)


class CommentCreate(CommentBase):
    """Schema for comment creation.

    Trace: SC-BE-COMMENT-002, FR-COMMENT-001

    Note: issue_id is optional in schema because it's extracted from URL path.
    The API endpoint will override it with the value from the URL.
    """
    issue_id: Optional[int] = None

    @field_validator('content')
    @classmethod
    def validate_content(cls, v: str) -> str:
        """Validate comment content.

        Trace: FN-BE-VAL-008
        """
        if not v or not v.strip():
            raise ValueError('content cannot be empty')
        if len(v) > 5000:
            raise ValueError('content must not exceed 5000 characters')
        return v.strip()


class CommentResponse(CommentBase):
    """Schema for comment response.

    Trace: SC-BE-COMMENT-003, FR-COMMENT-002
    """
    id: int
    issue_id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class CommentWithAuthorResponse(CommentResponse):
    """Schema for comment response with author info.

    Trace: SC-BE-COMMENT-004, FR-COMMENT-002
    """
    author_username: str
