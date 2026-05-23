"""
Authorization Service

Separates authorization (access control) from authentication (identity verification).
Implements centralized permission checks, resource ownership validation, and account status enforcement.

Trace IDs:
- CL-BE-AUTHZ-001, FL-BE-022
- FN-BE-AUTHZ-001, FN-BE-AUTHZ-002
- DC-AUTH-003, DC-USER-004
- SDS-DES-APP-006, SDS-ERR-AUTH-001
- CAS-MOD-APP-006, CAS-DC-006, CAS-TC-007
"""

from typing import Optional, Tuple
from sqlalchemy.orm import Session

from app.models.user import User, UserStatus
from app.core.exceptions import ForbiddenException, UnauthorizedException


class AuthorizationService:
    """
    Service for authorization checks and permission validation.

    Responsibilities:
    - Validate user permissions for protected operations
    - Check resource ownership (users can only edit their own profiles)
    - Verify administrative privileges for admin-only operations
    - Validate account status independently of session validity
    - Coordinate with authentication service for session validation
    - Return authorization decisions with specific denial reasons

    Trace: CL-BE-AUTHZ-001, DC-AUTH-003, SDS-DES-APP-006
    """

    def __init__(self, db: Session):
        """Initialize authorization service with database session."""
        self.db = db

    def check_user_permission(
        self,
        user: User,
        resource: str,
        resource_id: Optional[int],
        action: str
    ) -> bool:
        """
        Check if user can perform operation on resource.

        This is the main authorization entry point that evaluates:
        - Account status (active/inactive)
        - Resource ownership (creator/assignee/admin)
        - Operation type (read/write/delete)

        Args:
            user: The user requesting permission
            resource: Resource type (e.g., 'user', 'issue', 'comment')
            resource_id: ID of the resource (if applicable)
            action: Action to perform (e.g., 'read', 'update', 'delete')

        Returns:
            bool: True if user has permission, False otherwise

        Trace: FN-BE-AUTHZ-001, FR-AUTH-003, FR-USER-004, FR-USER-005, FR-USER-006, FR-USER-007
        """
        # First verify account status independently of session validity
        if not self.verify_account_status(user):
            return False

        # Check resource-specific permissions
        if resource == "user":
            return self._check_user_permission(user, resource_id, action)
        elif resource == "issue":
            return self._check_issue_permission(user, resource_id, action)
        elif resource == "comment":
            return self._check_comment_permission(user, resource_id, action)

        return False

    def verify_account_status(self, user: User) -> bool:
        """
        Verify account status independently of session validity.

        This is critical for authorization independence - an inactive account
        cannot access resources regardless of session validity.

        Args:
            user: The user to verify

        Returns:
            bool: True if account is active and not deleted, False otherwise

        Trace: FN-BE-AUTHZ-002, FR-AUTH-003, FR-USER-006, BR-AUTH-003, DC-USER-004
        """
        # Check if user is soft deleted
        if user.deleted_at is not None:
            return False

        # Check if user account is inactive
        if user.status != UserStatus.ACTIVE:
            return False

        return True

    def require_permission(
        self,
        user: User,
        resource: str,
        resource_id: Optional[int],
        action: str
    ) -> None:
        """
        Require permission or raise ForbiddenException.

        This is a convenience method for endpoints that need to enforce
        authorization with automatic exception raising.

        Args:
            user: The user requesting permission
            resource: Resource type
            resource_id: ID of the resource
            action: Action to perform

        Raises:
            ForbiddenException: If user lacks permission

        Trace: FN-BE-AUTHZ-001, SDS-ERR-AUTH-001
        """
        if not self.check_user_permission(user, resource, resource_id, action):
            # Determine specific denial reason
            if not self.verify_account_status(user):
                if user.deleted_at is not None:
                    raise ForbiddenException("User account has been deleted")
                else:
                    raise ForbiddenException("User account is inactive")

            # Resource ownership or action-specific denial
            raise ForbiddenException(
                f"User {user.username} does not have permission to {action} {resource} {resource_id}"
            )

    def require_active_account(self, user: User) -> None:
        """
        Require active account status or raise ForbiddenException.

        This enforces account status validation independent of session validity.
        Inactive accounts cannot access protected resources.

        Args:
            user: The user to verify

        Raises:
            ForbiddenException: If account is inactive or deleted

        Trace: FN-BE-AUTHZ-002, FR-AUTH-003, FR-USER-006, BR-AUTH-003, DC-USER-004
        """
        if user.deleted_at is not None:
            raise ForbiddenException("User account has been deleted")

        if user.status != UserStatus.ACTIVE:
            raise ForbiddenException("User account is inactive")

    def _check_user_permission(self, user: User, resource_id: Optional[int], action: str) -> bool:
        """Check user-specific permissions."""
        # Users can view their own profile
        if action == "read" and resource_id == user.id:
            return True

        # Users can update their own profile
        if action == "update" and resource_id == user.id:
            return True

        # Users can change their own password
        if action == "change_password" and resource_id == user.id:
            return True

        # Users can delete their own account
        if action == "delete" and resource_id == user.id:
            return True

        # Admin permissions would be checked here
        # (For now, we'll assume no admin role implementation)

        return False

    def _check_issue_permission(self, user: User, resource_id: Optional[int], action: str) -> bool:
        """Check issue-specific permissions."""
        # This would be implemented when we have issue models
        # For now, return False to indicate no permission
        return False

    def _check_comment_permission(self, user: User, resource_id: Optional[int], action: str) -> bool:
        """Check comment-specific permissions."""
        # This would be implemented when we have comment models
        # For now, return False to indicate no permission
        return False


def get_authz_service(db: Session) -> AuthorizationService:
    """
    Dependency function to get authorization service instance.

    Trace: FN-BE-AUTHZ-001, CAS-TC-005
    """
    return AuthorizationService(db)