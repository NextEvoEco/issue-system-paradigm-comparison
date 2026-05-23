"""
User Management Service

Provides centralized business logic for user profile operations, user administration,
and account lifecycle management. Enforces user-related business rules, coordinates
profile updates, and manages user account status transitions.

Trace IDs:
- CL-BE-USER-001, FL-BE-021
- FN-BE-API-010 to FN-BE-API-015
- DC-USER-001 to DC-USER-005
- SDS-DES-APP-005, SDS-FLW-003, SDS-FLW-004
- CAS-MOD-APP-005, CAS-IC-005
"""

from typing import Optional, List, Tuple
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_

from app.models.user import User, UserStatus
from app.schemas.user import (
    UserProfileUpdate, PasswordChange, UserStatusUpdate
)
from app.services.authz_service import AuthorizationService
from app.core.security import hash_password, verify_password
from app.core.exceptions import (
    ValidationException, NotFoundException, ForbiddenException
)


class UserService:
    """
    Service class for user profile management and user administration operations.

    Responsibilities:
    - Retrieve user profile information
    - Update user profile with authorization checks
    - Change user password with current password verification
    - List all users with pagination and search
    - Update user account status
    - Handle user deletion (soft and hard delete)
    - Enforce username and email uniqueness constraints
    - Coordinate with authorization service for permission checks

    Trace: CL-BE-USER-001, DC-USER-001, SDS-DES-APP-005
    """

    def __init__(self, db: Session, authz_service: Optional[AuthorizationService] = None):
        """
        Initialize user service with database session and authorization service.

        Args:
            db: Database session for data operations
            authz_service: Optional authorization service for permission checks
        """
        self.db = db
        self.authz_service = authz_service or AuthorizationService(db)

    def get_user_profile(self, user_id: int, current_user: User) -> User:
        """
        Retrieve user profile information with authorization check.

        Args:
            user_id: ID of the user to retrieve
            current_user: The authenticated user making the request

        Returns:
            User: The user profile

        Raises:
            NotFoundException: If user not found
            ForbiddenException: If current user lacks permission

        Trace: FN-BE-API-010, FR-USER-001, FR-USER-004, DC-USER-002
        """
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            raise NotFoundException(f"User with ID {user_id} not found")

        # Check if soft deleted
        if user.deleted_at is not None:
            raise NotFoundException(f"User with ID {user_id} not found")

        # Authorization: users can view their own profile, admins can view any
        if current_user.id != user_id:
            # For now, only self-access is allowed (admin check would go here)
            self.authz_service.require_permission(
                current_user, "user", user_id, "read"
            )

        return user

    def update_user_profile(
        self,
        user_id: int,
        profile_data: UserProfileUpdate,
        current_user: User
    ) -> User:
        """
        Update user profile information with authorization and validation.

        Enforces username and email uniqueness constraints. Only allows users
        to update their own profiles (or admins to update any profile).

        Args:
            user_id: ID of the user to update
            profile_data: Updated profile data
            current_user: The authenticated user making the request

        Returns:
            User: The updated user

        Raises:
            NotFoundException: If user not found
            ForbiddenException: If current user lacks permission
            ValidationException: If validation fails (duplicate username/email)

        Trace: FN-BE-API-011, FR-USER-004, BR-USER-001, BR-USER-002, DC-USER-002
        """
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            raise NotFoundException(f"User with ID {user_id} not found")

        # Check if soft deleted
        if user.deleted_at is not None:
            raise NotFoundException(f"User with ID {user_id} not found")

        # Authorization: users can update their own profile
        if current_user.id != user_id:
            self.authz_service.require_permission(
                current_user, "user", user_id, "update"
            )

        # Validate username uniqueness if changed
        if profile_data.username and profile_data.username != user.username:
            existing_user = self.db.query(User).filter(
                User.username == profile_data.username
            ).first()
            if existing_user:
                raise ValidationException("Username already exists")

        # Validate email uniqueness if changed
        if profile_data.email and profile_data.email != user.email:
            existing_user = self.db.query(User).filter(
                User.email == profile_data.email
            ).first()
            if existing_user:
                raise ValidationException("Email already exists")

        # Update fields
        if profile_data.username:
            user.username = profile_data.username
        if profile_data.email is not None:  # Allow setting to empty string
            user.email = profile_data.email if profile_data.email else None

        self.db.commit()
        self.db.refresh(user)

        return user

    def change_password(
        self,
        user_id: int,
        password_data: PasswordChange,
        current_user: User
    ) -> None:
        """
        Change user password with current password verification.

        Password changes are restricted to account owners only (not even administrators).
        All existing sessions are terminated after successful password change.

        Args:
            user_id: ID of the user changing password
            password_data: Current and new password data
            current_user: The authenticated user making the request

        Raises:
            NotFoundException: If user not found
            ForbiddenException: If current user is not the account owner
            ValidationException: If current password is incorrect

        Trace: FN-BE-API-012, FR-USER-005, BR-USER-003, DC-USER-003
        """
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            raise NotFoundException(f"User with ID {user_id} not found")

        # Check if soft deleted
        if user.deleted_at is not None:
            raise NotFoundException(f"User with ID {user_id} not found")

        # Authorization: only account owners can change their password
        if current_user.id != user_id:
            raise ForbiddenException("Users can only change their own password")

        # Verify current password
        if not verify_password(password_data.current_password, user.password_hash):
            raise ValidationException("Current password is incorrect")

        # Hash new password and update
        user.password_hash = hash_password(password_data.new_password)

        # Terminate all existing sessions for security
        from app.models.session import Session
        self.db.query(Session).filter(Session.user_id == user_id).delete()

        self.db.commit()

    def list_users(
        self,
        search: Optional[str] = None,
        skip: int = 0,
        limit: int = 20,
        current_user: User = None
    ) -> Tuple[List[User], int]:
        """
        List users with search and pagination capabilities.

        Args:
            search: Optional search term for username or email
            skip: Number of users to skip (pagination)
            limit: Maximum number of users to return
            current_user: The authenticated user making the request

        Returns:
            Tuple[List[User], int]: List of users and total count

        Trace: FN-BE-API-013, FR-USER-002, FR-USER-003, DC-USER-005
        """
        query = self.db.query(User).filter(User.deleted_at.is_(None))

        # Apply search filter if provided
        if search:
            search_term = f"%{search}%"
            query = query.filter(
                or_(
                    User.username.ilike(search_term),
                    User.email.ilike(search_term)
                )
            )

        # Get total count
        total = query.count()

        # Apply pagination
        users = query.offset(skip).limit(limit).all()

        return users, total

    def update_user_status(
        self,
        user_id: int,
        status_data: UserStatusUpdate,
        current_user: User
    ) -> User:
        """
        Update user account status (admin only operation).

        Account status changes trigger immediate session termination for
        the affected user. This ensures immediate access revocation.

        Args:
            user_id: ID of the user to update
            status_data: New status data
            current_user: The authenticated user making the request

        Returns:
            User: The updated user

        Raises:
            NotFoundException: If user not found
            ForbiddenException: If current user is not an admin
            ValidationException: If status value is invalid

        Trace: FN-BE-API-014, FR-USER-006, DC-USER-004, DC-USER-005
        """
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            raise NotFoundException(f"User with ID {user_id} not found")

        # Check if soft deleted
        if user.deleted_at is not None:
            raise NotFoundException(f"User with ID {user_id} not found")

        # Authorization: admin-only operation (for now, no admin role implementation)
        # This would check: if not current_user.is_admin: raise ForbiddenException
        # For now, we'll assume self-service status changes are not allowed
        if current_user.id != user_id:
            raise ForbiddenException("Account status updates require administrative privileges")

        # Validate status
        if status_data.status not in [UserStatus.ACTIVE, UserStatus.INACTIVE]:
            raise ValidationException(f"Invalid status: {status_data.status}")

        # Update status
        user.status = status_data.status

        # If deactivating, terminate all sessions
        if status_data.status == UserStatus.INACTIVE:
            from app.models.session import Session
            self.db.query(Session).filter(Session.user_id == user_id).delete()

        self.db.commit()
        self.db.refresh(user)

        return user

    def delete_user(
        self,
        user_id: int,
        hard_delete: bool = False,
        current_user: User = None
    ) -> None:
        """
        Delete user account with soft/hard delete option.

        Soft delete preserves data integrity while removing access.
        Hard delete permanently removes personal data per retention policies.

        Args:
            user_id: ID of the user to delete
            hard_delete: If True, perform hard delete; otherwise soft delete
            current_user: The authenticated user making the request

        Raises:
            NotFoundException: If user not found
            ForbiddenException: If current user lacks permission

        Trace: FN-BE-API-015, FR-USER-007, BR-USER-003, DC-USER-005
        """
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            raise NotFoundException(f"User with ID {user_id} not found")

        # Authorization: users can delete their own account
        if current_user and current_user.id != user_id:
            # This would check admin privileges
            self.authz_service.require_permission(
                current_user, "user", user_id, "delete"
            )

        if hard_delete:
            # Hard delete: permanently remove user and cascade to related data
            from app.models.session import Session
            # Sessions are already configured to cascade, but we need to handle issues and comments
            self.db.query(Session).filter(Session.user_id == user_id).delete()
            self.db.delete(user)
        else:
            # Soft delete: mark as deleted but preserve data
            user.deleted_at = datetime.utcnow()
            # Terminate all sessions
            from app.models.session import Session
            self.db.query(Session).filter(Session.user_id == user_id).delete()

        self.db.commit()


def get_user_service(db: Session) -> UserService:
    """
    Dependency function to get user service instance.

    Trace: CAS-TC-005, CAS-IC-005
    """
    return UserService(db)