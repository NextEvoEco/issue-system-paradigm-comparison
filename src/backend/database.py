from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import os

# FL-BE-002: Database Configuration File
# Responsibility: Configure database connection, session management, and engine initialization

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./issues.db")

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    """Dependency to get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()