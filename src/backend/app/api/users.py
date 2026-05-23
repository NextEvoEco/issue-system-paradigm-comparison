"""
User Management API Routes

Provides endpoints for user profile operations and user administration.
Enforces authorization checks and business rule validation.

Trace ID: CODE-BE-API-USERS-001
SDS Trace: SDS-DES-APP-005, SDS-INT-API-001
CAS Trace: CAS-IC-001, CAS-IC-005, CAS-INT-API-003
CIS Trace: DC-USER-001 to DC-USER-005, DC-AUTH-003
CSS Trace: FL-BE-023
"""

from typing import Optional
from fastapi import APIRouter, status, Depends, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.user import (
    UserProfileResponse, UserProfileUpdate, PasswordChange,
    UserStatusUpdate, UserListResponse
)
from app.services.user_service import UserService
from app.services.authz_service import AuthorizationService
from app.api.dependencies import get_current_user
from app.models.user import User
from app.core.exceptions import AppException


router = APIRouter(prefix="/api/users", tags=["User Management"])


@router.get(
    "/",
    response_model=UserListResponse,
    summary="List all users"
)
def list_users(
    search: Optional[str] = Query(None, description="Search by username or email"),
    skip: int = Query(0, ge=0, description="Number of users to skip"),
    limit: int = Query(20, ge=1, le=100, description="Maximum number of users to return"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> UserListResponse:
    """
    List all registered users with optional search and pagination.

    Trace: FN-BE-API-013, FR-USER-002, FR-USER-003, DC-USER-005

    Args:
        search: Optional search term for username or email filtering
        skip: Pagination offset
        limit: Maximum number of results
        current_user: Authenticated user
        db: Database session

    Returns:
        UserListResponse with user list and pagination info

    Raises:
        401: If not authenticated
        403: If account is inactive
    """
    # Check account status
    authz_service = AuthorizationService(db)
    authz_service.require_active_account(current_user)

    user_service = UserService(db, authz_service)
    users, total = user_service.list_users(search, skip, limit, current_user)

    # Convert to response format
    user_responses = [
        UserProfileResponse(
            id=user.id,
            username=user.username,
            email=user.email,
            status=user.status.value,
            created_at=user.created_at,
            updated_at=user.updated_at,
            is_active=user.is_active,
            is_deleted=user.is_deleted
        )
        for user in users
    ]

    return UserListResponse(
        users=user_responses,
        total=total,
        page=skip // limit + 1,
        page_size=limit
    )


@router.get(
    "/{user_id}",
    response_model=UserProfileResponse,
    summary="Get user profile"
)
def get_user_profile(
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> UserProfileResponse:
    """
    Get user profile information.

    Users can view their own profile. Additional authorization logic
    can be added for administrative access.

    Trace: FN-BE-API-010, FR-USER-001, FR-USER-004, DC-USER-002

    Args:
        user_id: ID of the user to retrieve
        current_user: Authenticated user
        db: Database session

    Returns:
        UserProfileResponse with user details

    Raises:
        401: If not authenticated
        403: If lacking permission
        404: If user not found
    """
    authz_service = AuthorizationService(db)
    user_service = UserService(db, authz_service)

    user = user_service.get_user_profile(user_id, current_user)

    return UserProfileResponse(
        id=user.id,
        username=user.username,
        email=user.email,
        status=user.status.value,
        created_at=user.created_at,
        updated_at=user.updated_at,
        is_active=user.is_active,
        is_deleted=user.is_deleted
    )


@router.put(
    "/{user_id}",
    response_model=UserProfileResponse,
    summary="Update user profile"
)
def update_user_profile(
    user_id: int,
    profile_data: UserProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> UserProfileResponse:
    """
    Update user profile information.

    Users can update their own profile (username and email).
    Enforces uniqueness constraints for username and email.

    Trace: FN-BE-API-011, FR-USER-004, BR-USER-001, BR-USER-002, DC-USER-002

    Args:
        user_id: ID of the user to update
        profile_data: Updated profile data
        current_user: Authenticated user
        db: Database session

    Returns:
        Updated UserProfileResponse

    Raises:
        400: If validation fails (duplicate username/email)
        401: If not authenticated
        403: If lacking permission
        404: If user not found
    """
    authz_service = AuthorizationService(db)
    user_service = UserService(db, authz_service)

    user = user_service.update_user_profile(user_id, profile_data, current_user)

    return UserProfileResponse(
        id=user.id,
        username=user.username,
        email=user.email,
        status=user.status.value,
        created_at=user.created_at,
        updated_at=user.updated_at,
        is_active=user.is_active,
        is_deleted=user.is_deleted
    )


@router.post(
    "/{user_id}/change-password",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Change user password"
)
def change_password(
    user_id: int,
    password_data: PasswordChange,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> None:
    """
    Change user password with current password verification.

    Password changes are restricted to account owners only. All existing
    sessions are terminated after successful password change for security.

    Trace: FN-BE-API-012, FR-USER-005, BR-USER-003, DC-USER-003

    Args:
        user_id: ID of the user changing password
        password_data: Current and new password data
        current_user: Authenticated user
        db: Database session

    Raises:
        400: If validation fails (incorrect current password)
        401: If not authenticated
        403: If not the account owner
        404: If user not found
    """
    authz_service = AuthorizationService(db)
    user_service = UserService(db, authz_service)

    user_service.change_password(user_id, password_data, current_user)


@router.put(
    "/{user_id}/status",
    response_model=UserProfileResponse,
    summary="Update user account status"
)
def update_user_status(
    user_id: int,
    status_data: UserStatusUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> UserProfileResponse:
    """
    Update user account status (admin only operation).

    Account status changes trigger immediate session termination for
    the affected user. This ensures immediate access revocation.

    Trace: FN-BE-API-014, FR-USER-006, DC-USER-004, DC-USER-005

    Args:
        user_id: ID of the user to update
        status_data: New status data
        current_user: Authenticated user
        db: Database session

    Returns:
        Updated UserProfileResponse

    Raises:
        400: If validation fails (invalid status)
        401: If not authenticated
        403: If not an admin
        404: If user not found
    """
    authz_service = AuthorizationService(db)
    user_service = UserService(db, authz_service)

    user = user_service.update_user_status(user_id, status_data, current_user)

    return UserProfileResponse(
        id=user.id,
        username=user.username,
        email=user.email,
        status=user.status.value,
        created_at=user.created_at,
        updated_at=user.updated_at,
        is_active=user.is_active,
        is_deleted=user.is_deleted
    )


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete user account"
)
def delete_user(
    user_id: int,
    hard_delete: bool = Query(False, description="Perform hard delete instead of soft delete"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> None:
    """
    Delete user account with soft/hard delete option.

    Soft delete (default) preserves data integrity while removing access.
    Hard delete permanently removes personal data per retention policies.

    Trace: FN-BE-API-015, FR-USER-007, BR-USER-003, DC-USER-005

    Args:
        user_id: ID of the user to delete
        hard_delete: If True, perform hard delete; otherwise soft delete
        current_user: Authenticated user
        db: Database session

    Raises:
        401: If not authenticated
        403: If lacking permission
        404: If user not found
    """
    authz_service = AuthorizationService(db)
    user_service = UserService(db, authz_service)

    user_service.delete_user(user_id, hard_delete, current_user)