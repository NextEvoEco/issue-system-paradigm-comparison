"""
User ORM Model with User Management Support

Trace ID: CODE-BE-MODEL-USER-001
SDS Trace: SDS-DES-DB-001, SDS-DES-APP-005
CAS Trace: CAS-AC-003, CAS-INT-005, CAS-INT-DATA-001
CIS Trace: DATA-USER-001, DC-DATA-001, DC-DATA-002
CSS Trace: CL-BE-MODEL-001, FL-BE-025
"""

from sqlalchemy import Column, Integer, String, DateTime, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum

from app.db.base import Base


class UserStatus(str, enum.Enum):
    """User account status enumeration."""
    ACTIVE = "active"
    INACTIVE = "inactive"


class User(Base):
    """
    User model representing users table with soft delete support.

    Enhanced for user management functionality:
    - Email field with uniqueness constraint
    - Account status (active/inactive)
    - Soft delete support via deleted_at timestamp
    - Updated timestamp for modification tracking

    Trace: CL-BE-MODEL-001, FL-BE-025, DATA-USER-001
    """

    __tablename__ = "users"

    # Primary fields
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)

    # User management fields
    email = Column(String(255), unique=True, nullable=True, index=True)
    status = Column(
        SQLEnum(UserStatus),
        default=UserStatus.ACTIVE,
        nullable=False,
        index=True
    )

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    deleted_at = Column(DateTime(timezone=True), nullable=True, index=True)  # Soft delete support

    # Relationships
    reported_issues = relationship("Issue", foreign_keys="Issue.reporter_id", back_populates="reporter")
    assigned_issues = relationship("Issue", foreign_keys="Issue.assignee_id", back_populates="assignee")
    comments = relationship("Comment", back_populates="author")
    sessions = relationship("Session", back_populates="user", cascade="all, delete-orphan")

    @property
    def is_active(self) -> bool:
        """Check if user account is active (not deleted and not inactive)."""
        return self.status == UserStatus.ACTIVE and self.deleted_at is None

    @property
    def is_deleted(self) -> bool:
        """Check if user account is soft deleted."""
        return self.deleted_at is not None

    def __repr__(self) -> str:
        return f"<User(id={self.id}, username='{self.username}', status='{self.status.value}')>"
