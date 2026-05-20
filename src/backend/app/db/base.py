"""
Database Base Configuration

Trace ID: CODE-BE-DB-BASE-001
SDS Trace: SDS-DES-BE-004, SDS-INT-DB-001
CAS Trace: CAS-AC-007, CAS-INT-005
CIS Trace: DC-DATA-001
"""

import os
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 取得專案根目錄 (base.py 在 src/backend/app/db/ 下，需要上 4 層到 src，再上 1 層到專案根)
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent.parent

# 確保 data 目錄存在 (在專案根目錄下)
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# SQLite database URL (使用絕對路徑)
DATABASE_URL = f"sqlite:///{DATA_DIR / 'issue_system.db'}"

# Create database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Needed for SQLite
)

# Create SessionLocal class
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Create declarative base
Base = declarative_base()


def init_db():
    """
    Initialize database tables.

    Trace: SDS-DES-DB-001
    """
    import app.models.user  # noqa: F401
    import app.models.issue  # noqa: F401
    import app.models.comment  # noqa: F401
    import app.models.session  # noqa: F401

    Base.metadata.create_all(bind=engine)


def drop_db():
    """
    Drop all database tables.
    """
    Base.metadata.drop_all(bind=engine)
