"""
Issue Pydantic Schemas

Trace ID: CODE-BE-SCHEMA-ISSUE-001
SDS Trace: SDS-DES-BE-003, SDS-XCUT-VAL-001
CAS Trace: CAS-DC-004, CAS-INT-002
CIS Trace: DC-ISSUE-001, DC-ISSUE-002, DC-ISSUE-003
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator


class IssueStatus:
    """Issue status enum values.

    Trace: DC-ISSUE-001, BR-ISSUE-001
    """
    OPEN = "Open"
    IN_PROGRESS = "In Progress"
    DONE = "Done"

    @classmethod
    def values(cls) -> list[str]:
        return [cls.OPEN, cls.IN_PROGRESS, cls.DONE]


class IssuePriority:
    """Issue priority enum values.

    Trace: DC-ISSUE-002, BR-ISSUE-003
    """
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    @classmethod
    def values(cls) -> list[str]:
        return [cls.LOW, cls.MEDIUM, cls.HIGH]


class IssueBase(BaseModel):
    """Base issue schema with common fields.

    Trace: SC-BE-ISSUE-001
    """
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=5000)


class IssueCreate(IssueBase):
    """Schema for issue creation.

    Trace: SC-BE-ISSUE-002, FR-ISSUE-001
    """
    priority: str = Field(default=IssuePriority.MEDIUM)
    assignee_id: Optional[int] = None

    @field_validator('title')
    @classmethod
    def validate_title(cls, v: str) -> str:
        """Validate issue title.

        Trace: FN-BE-VAL-003, BR-ISSUE-001
        """
        if not v or not v.strip():
            raise ValueError('title cannot be empty')
        if len(v) > 200:
            raise ValueError('title must not exceed 200 characters')
        return v.strip()

    @field_validator('priority')
    @classmethod
    def validate_priority(cls, v: str) -> str:
        """Validate issue priority.

        Trace: FN-BE-VAL-004, BR-ISSUE-003
        """
        valid_priorities = IssuePriority.values()
        if v not in valid_priorities:
            raise ValueError(f'priority must be one of: {", ".join(valid_priorities)}')
        return v


class IssueUpdate(BaseModel):
    """Schema for issue update.

    Trace: SC-BE-ISSUE-003, FR-ISSUE-003
    """
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=5000)
    status: Optional[str] = None
    priority: Optional[str] = None
    assignee_id: Optional[int] = None

    @field_validator('title')
    @classmethod
    def validate_title(cls, v: Optional[str]) -> Optional[str]:
        """Validate issue title on update.

        Trace: FN-BE-VAL-005
        """
        if v is not None:
            if not v.strip():
                raise ValueError('title cannot be empty')
            if len(v) > 200:
                raise ValueError('title must not exceed 200 characters')
            return v.strip()
        return v

    @field_validator('status')
    @classmethod
    def validate_status(cls, v: Optional[str]) -> Optional[str]:
        """Validate issue status.

        Trace: FN-BE-VAL-006, BR-ISSUE-001
        """
        if v is not None:
            valid_statuses = IssueStatus.values()
            if v not in valid_statuses:
                raise ValueError(f'status must be one of: {", ".join(valid_statuses)}')
        return v

    @field_validator('priority')
    @classmethod
    def validate_priority(cls, v: Optional[str]) -> Optional[str]:
        """Validate issue priority on update.

        Trace: FN-BE-VAL-007
        """
        if v is not None:
            valid_priorities = IssuePriority.values()
            if v not in valid_priorities:
                raise ValueError(f'priority must be one of: {", ".join(valid_priorities)}')
        return v


class IssueResponse(IssueBase):
    """Schema for issue response.

    Trace: SC-BE-ISSUE-004, FR-ISSUE-005
    """
    id: int
    status: str
    priority: str
    assignee_id: Optional[int] = None
    reporter_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class IssueListResponse(BaseModel):
    """Schema for issue list response.

    Trace: SC-BE-ISSUE-005, FR-ISSUE-006
    """
    issues: list[IssueResponse]
    total: int
