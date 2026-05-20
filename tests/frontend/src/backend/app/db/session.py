"""
Database Session Management

Trace ID: CODE-BE-DB-SESSION-001
SDS Trace: SDS-DES-BE-004, SDS-INT-DB-001
CAS Trace: CAS-INT-006
CIS Trace: DC-DATA-001
"""

from typing import Generator
from sqlalchemy.orm import Session

from app.db.base import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    Dependency function that provides a database session.

    Trace: FN-BE-DB-001, CAS-TC-005, CAS-INT-006

    Yields:
        Database session
    """
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
