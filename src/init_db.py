"""
Database Initialization Script

Trace ID: CODE-INIT-DB-001
SDS Trace: SDS-INT-DB-001
"""

import sys
import os
from pathlib import Path

# Add backend path to Python path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path))

from app.db.base import init_db, drop_db, engine, Base, SessionLocal
from app.models.user import User
from app.models.issue import Issue
from app.core.security import hash_password
from sqlalchemy import inspect


def check_table_exists(table_name: str) -> bool:
    """Check if a table exists in the database"""
    inspector = inspect(engine)
    return table_name in inspector.get_table_names()


def get_database_info() -> dict:
    """Get database information"""
    inspector = inspect(engine)
    tables = inspector.get_table_names()

    return {
        "database": str(engine.url),
        "tables": tables,
        "table_count": len(tables)
    }


def show_database_info():
    """Display database information"""
    info = get_database_info()

    print("\n" + "="*50)
    print("Database Information")
    print("="*50)
    print(f"Database: {info['database']}")
    print(f"Table Count: {info['table_count']}")

    if info['tables']:
        print("\nExisting Tables:")
        for table in sorted(info['tables']):
            print(f"  - {table}")
    else:
        print("\nNo tables exist")
    print("="*50 + "\n")


def create_admin_user():
    """Create default admin user"""
    db = SessionLocal()

    try:
        # Check if admin user already exists
        existing_admin = db.query(User).filter(User.username == "admin").first()

        if existing_admin:
            print("[INFO] Admin user already exists")
            return False

        # Create admin user
        admin_user = User(
            username="admin",
            password_hash=hash_password("password")
        )

        db.add(admin_user)
        db.commit()

        print("[OK] Admin user created successfully")
        print("      Username: admin")
        print("      Password: password")
        return True

    except Exception as e:
        db.rollback()
        print(f"[ERROR] Failed to create admin user: {e}")
        raise
    finally:
        db.close()


def create_test_user():
    """Create test user for E2E testing"""
    db = SessionLocal()

    try:
        # Check if test user already exists
        existing_test_user = db.query(User).filter(User.username == "testuser").first()

        if existing_test_user:
            print("[INFO] Test user already exists")
            return False

        # Create test user
        test_user = User(
            username="testuser",
            password_hash=hash_password("password123")
        )

        db.add(test_user)
        db.commit()

        print("[OK] Test user created successfully")
        print("      Username: testuser")
        print("      Password: password123")
        return True

    except Exception as e:
        db.rollback()
        print(f"[ERROR] Failed to create test user: {e}")
        raise
    finally:
        db.close()


def create_test_issues():
    """Create sample issues for E2E testing"""
    db = SessionLocal()

    try:
        # Get test user
        test_user = db.query(User).filter(User.username == "testuser").first()

        if not test_user:
            print("[WARNING] Test user not found, skipping test issues creation")
            return False

        # Check if test issues already exist
        existing_issues = db.query(Issue).filter(Issue.title.like("Test Issue%")).count()
        if existing_issues > 0:
            print(f"[INFO] Test issues already exist ({existing_issues} issues)")
            return False

        # Create test issues
        test_issues = [
            Issue(
                title="Test Issue 1",
                description="This is the first test issue for E2E testing",
                status="open",
                priority="medium",
                reporter_id=test_user.id,
                assignee_id=test_user.id
            ),
            Issue(
                title="Test Issue 2",
                description="This is the second test issue for E2E testing",
                status="in_progress",
                priority="high",
                reporter_id=test_user.id,
                assignee_id=test_user.id
            ),
            Issue(
                title="Test Issue 3",
                description="This is the third test issue for E2E testing",
                status="done",
                priority="low",
                reporter_id=test_user.id,
                assignee_id=test_user.id
            )
        ]

        for issue in test_issues:
            db.add(issue)

        db.commit()

        print(f"[OK] {len(test_issues)} test issues created successfully")
        for issue in test_issues:
            print(f"  - {issue.title} (ID: {issue.id})")
        return True

    except Exception as e:
        db.rollback()
        print(f"[ERROR] Failed to create test issues: {e}")
        raise
    finally:
        db.close()


def init_database():
    """Initialize database with default admin user"""
    print("\nInitializing database...")

    info = get_database_info()
    if info['tables']:
        print(f"\n[WARNING] Database already has {info['table_count']} tables")
        response = input("Continue? (y/N): ").strip().lower()
        if response != 'y':
            print("Initialization cancelled")
            return

    try:
        # Create database tables
        init_db()
        print("[OK] Database initialized successfully")

        new_info = get_database_info()
        print(f"[OK] Created {new_info['table_count']} tables")

        for table in sorted(new_info['tables']):
            print(f"  - {table}")

        # Create admin user
        print("\nCreating default admin user...")
        create_admin_user()

        # Create test user for E2E tests
        print("\nCreating test user for E2E testing...")
        create_test_user()

        # Create test issues for E2E tests
        print("\nCreating test issues for E2E testing...")
        create_test_issues()

    except Exception as e:
        print(f"[ERROR] Initialization failed: {e}")
        raise


def drop_database():
    """Drop all database tables"""
    info = get_database_info()

    if not info['tables']:
        print("\n[WARNING] No tables to drop")
        return

    print(f"\n[WARNING] This will delete all {info['table_count']} tables")
    print("[WARNING] Warning: This action cannot be undone")

    for table in sorted(info['tables']):
        print(f"  - {table}")

    response = input("\nConfirm deletion? (yes/NO): ").strip().lower()

    if response != 'yes':
        print("Deletion cancelled")
        return

    try:
        drop_db()
        print("[OK] All tables dropped successfully")

    except Exception as e:
        print(f"[ERROR] Deletion failed: {e}")
        raise


def reset_database():
    """Reset database (drop and recreate)"""
    print("\nResetting database...")

    info = get_database_info()

    if info['tables']:
        print(f"\n[WARNING] Will delete existing {info['table_count']} tables and recreate")
        print("[WARNING] Warning: This will delete all data")

        for table in sorted(info['tables']):
            print(f"  - {table}")

        response = input("\nConfirm reset? (yes/NO): ").strip().lower()

        if response != 'yes':
            print("Reset cancelled")
            return

    try:
        # Drop existing tables
        if info['tables']:
            drop_db()
            print("[OK] Old tables dropped")

        # Create new tables
        init_db()
        print("[OK] Database reset successfully")

        new_info = get_database_info()
        print(f"[OK] Created {new_info['table_count']} tables")

        # Create admin user
        print("\nCreating default admin user...")
        create_admin_user()

        # Create test user for E2E tests
        print("\nCreating test user for E2E testing...")
        create_test_user()

    except Exception as e:
        print(f"[ERROR] Reset failed: {e}")
        raise


def show_help():
    """Display help information"""
    print("\n" + "="*50)
    print("Database Initialization Script")
    print("="*50)
    print("\nUsage:")
    print("  python init_db.py [command]")
    print("\nCommands:")
    print("  init     Initialize database with default admin user")
    print("  drop     Drop all database tables")
    print("  reset    Reset database (drop + init + create admin)")
    print("  status   Show database status")
    print("  help     Show this help message")
    print("\nExamples:")
    print("  python init_db.py init")
    print("  python init_db.py status")
    print("\nNote: Default admin credentials are admin/password")
    print("="*50 + "\n")


def main():
    """Main program"""
    if len(sys.argv) < 2:
        show_help()
        return

    command = sys.argv[1].lower()

    try:
        if command == "init":
            init_database()
            show_database_info()

        elif command == "drop":
            drop_database()

        elif command == "reset":
            reset_database()
            show_database_info()

        elif command == "status":
            show_database_info()

        elif command == "help":
            show_help()

        else:
            print(f"\n[ERROR] Unknown command: {command}")
            show_help()

    except KeyboardInterrupt:
        print("\n\nOperation interrupted by user")
    except Exception as e:
        print(f"\n[ERROR] An error occurred: {e}")
        raise


if __name__ == "__main__":
    main()
