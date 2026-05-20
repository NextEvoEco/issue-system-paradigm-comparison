"""
Comment Schemas for Request/Response Validation
Trace IDs: CAS-IC-001, CAS-DC-005
"""

from pydantic import BaseModel, Field


# Request Schemas
class CommentCreateRequest(BaseModel):
    """Schema for comment creation request"""
    text: str = Field(..., min_length=1, max_length=5000, description="Comment text")


# Response Schemas
class CommentResponse(BaseModel):
    """Schema for comment response"""
    id: int
    text: str
    issue_id: int
    user_id: int
    created_at: Optional[str]


__all__ = [
    "CommentCreateRequest",
    "CommentResponse"
]
