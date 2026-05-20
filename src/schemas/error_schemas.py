"""
Error Schemas for API Error Responses
Trace IDs: CAS-IC-001, CAS-XCUT-001
"""

from pydantic import BaseModel


class ErrorResponse(BaseModel):
    """Schema for error response"""
    error: str


class ValidationErrorResponse(BaseModel):
    """Schema for validation error response"""
    error: str
    details: Optional[dict] = None


__all__ = [
    "ErrorResponse",
    "ValidationErrorResponse"
]
