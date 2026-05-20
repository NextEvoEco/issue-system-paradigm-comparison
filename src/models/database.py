"""
Database Configuration and Session Management
Trace IDs: SDS-DES-DB-001, SDS-DES-DB-002, CAS-AC-005, CAS-DC-004
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.pool import StaticPool
import os
from datetime import datetime

# SQLALCHEMY_BASE = declarative_base()
BASE = declarative_base()

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./issues.db")

# Create engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {},
    poolclass=StaticPool if "sqlite" in DATABASE_URL else None,
    echo=os.getenv("DEBUG", "false").lower() == "true"
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# CL-DB-MODEL-004: Database Session Structure
def get_db():
    """
    Get database session with automatic cleanup
    Trace ID: CL-DB-MODEL-004
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """
    Initialize database tables
    Trace ID: CL-DB-MODEL-004
    """
    from src.models.user import User
    from src.models.issue import Issue
    from src.models.comment import Comment
    from src.models.session import Session as UserSession

    BASE.metadata.create_all(bind=engine)

# PK-DB-MODEL-001: Database Model Package Structure
__all__ = [
    "BASE",
    "engine",
    "SessionLocal",
    "get_db",
    "init_db"
]
