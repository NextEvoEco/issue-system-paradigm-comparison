import sys
import os

# Add parent directory to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import engine, Base, SessionLocal
from models import User
from utils.auth import hash_password

# FN-BE-001: Database Initialization Function
# Responsibility: Initialize database schema and create default administrator account
def init_database():
    """Initialize database tables and create default admin user"""
    # Create all tables
    Base.metadata.create_all(bind=engine)

    # Create default admin user if not exists
    db = SessionLocal()
    try:
        existing_admin = db.query(User).filter(User.username == "admin").first()
        if not existing_admin:
            admin = User(
                username="admin",
                password_hash=hash_password("passwd")
            )
            db.add(admin)
            db.commit()
            print("[OK] Default admin user created (username: admin, password: passwd)")
        else:
            print("[OK] Admin user already exists")
    finally:
        db.close()

    print("[OK] Database initialized successfully")

if __name__ == "__main__":
    init_database()