"""
Issue Schemas for Request/Response Validation
Trace IDs: CAS-IC-001, CAS-DC-005
"""

from pydantic import BaseModel, Field
from typing import Optional


# Request Schemas
class IssueCreateRequest(BaseModel):
    """Schema for issue creation request"""
    title: str = Field(..., min_length=1, max_length=200, description="Issue title")
    description: Optional[str] = Field(None, max_length=5000, description="Issue description")
    status: Optional[str] = Field("Open", description="Issue status")
    priority: Optional[str] = Field("Medium", description="Issue priority")
    assignee_id: Optional[int] = Field(None, description="Assignee user ID")


class IssueUpdateRequest(BaseModel):
    """Schema for issue update request"""
    title: Optional[str] = Field(None, min_length=1, max_length=200, description="Issue title")
    description: Optional[str] = Field(None, max_length=5000, description="Issue description")
    status: Optional[str] = Field(None, description="Issue status")
    priority: Optional[str] = Field(None, description="Issue priority")
    assignee_id: Optional[int] = Field(None, description="Assignee user ID")


# Response Schemas
class IssueResponse(BaseModel):
    """Schema for issue response"""
    id: int
    title: str
    description: Optional[str]
    status: str
    priority: str
    reporter_id: int
    assignee_id: Optional[int]
    created_at: Optional[str]
    updated_at: Optional[str]


__all__ = [
    "IssueCreateRequest",
    "IssueUpdateRequest",
    "IssueResponse"
]
