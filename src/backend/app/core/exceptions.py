"""
Custom Exception Classes

Trace ID: CODE-BE-CORE-EXCEPTIONS-001
SDS Trace: SDS-ERR-BE-001
CAS Trace: CAS-DC-003
CIS Trace: DC-ERROR-001
"""

from typing import Any, Optional


class AppException(Exception):
    """
    Base application exception.

    Trace: CL-BE-CORE-001, DC-ERROR-001
    """

    def __init__(
        self,
        message: str,
        status_code: int = 400,
        details: Optional[Any] = None
    ):
        self.message = message
        self.status_code = status_code
        self.details = details
        super().__init__(self.message)


class UnauthorizedException(AppException):
    """
    Exception for authentication failures.

    Trace: CL-BE-CORE-002, DC-ERROR-003
    """

    def __init__(
        self,
        message: str = "Unauthorized",
        details: Optional[Any] = None
    ):
        super().__init__(message, 401, details)


class ForbiddenException(AppException):
    """
    Exception for authorization failures.

    Trace: CL-BE-CORE-003, DC-ISSUE-003
    """

    def __init__(self, message: str = "Forbidden"):
        super().__init__(message, 403)


class NotFoundException(AppException):
    """
    Exception when a resource is not found.

    Trace: CL-BE-CORE-004
    """

    def __init__(self, resource: str = "Resource"):
        super().__init__(f"{resource} not found", 404)


class ValidationException(AppException):
    """
    Exception for input validation failures.

    Trace: CL-BE-CORE-005, DC-ERROR-002
    """

    def __init__(
        self,
        message: str = "Validation error",
        details: Optional[Any] = None
    ):
        super().__init__(message, 400, details)


class ConflictException(AppException):
    """
    Exception for resource conflicts (e.g., duplicate username).

    Trace: API-AUTH-001
    """

    def __init__(self, message: str = "Conflict"):
        super().__init__(message, 409)
