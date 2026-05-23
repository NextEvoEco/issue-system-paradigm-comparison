#!/usr/bin/env python3
"""
Database Migration Script

This script handles database schema migrations for the Issue Management System.
It safely adds new columns, updates existing data, and preserves user data.

Trace ID: CODE-BE-MIGRATE-001
Usage: python migrate_database.py [--force] [--backup]
"""

import sqlite3
import shutil
from pathlib import Path
from datetime import datetime
import argparse
import sys


class DatabaseMigrator:
    """Database migration handler."""

    def __init__(self, db_path: str):
        self.db_path = Path(db_path)
        self.conn = None
        self.cursor = None

    def connect(self):
        """Establish database connection."""
        self.conn = sqlite3.connect(str(self.db_path))
        self.cursor = self.conn.cursor()

    def close(self):
        """Close database connection."""
        if self.conn:
            self.conn.close()

    def backup_database(self):
        """Create a backup of the current database."""
        if not self.db_path.exists():
            print(f"[INFO] Database file not found at {self.db_path}")
            return None

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = self.db_path.parent / f"{self.db_path.stem}_backup_{timestamp}.db"

        try:
            shutil.copy2(self.db_path, backup_path)
            print(f"[SUCCESS] Database backed up to: {backup_path}")
            return backup_path
        except Exception as e:
            print(f"[ERROR] Backup failed: {e}")
            return None

    def get_table_info(self, table_name: str) -> list:
        """Get column information for a table."""
        self.cursor.execute(f"PRAGMA table_info({table_name})")
        return self.cursor.fetchall()

    def column_exists(self, table_name: str, column_name: str) -> bool:
        """Check if a column exists in a table."""
        columns = self.get_table_info(table_name)
        return any(col[1] == column_name for col in columns)

    def migrate_users_table(self):
        """Migrate users table with user management fields."""
        print("\n[INFO] Checking users table structure...")

        # Check if table exists
        self.cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='users'
        """)
        if not self.cursor.fetchone():
            print("[INFO] users table does not exist, will be created on next init")
            return

        columns = self.get_table_info('users')
        current_columns = [col[1] for col in columns]
        print(f"[INFO] Current columns: {current_columns}")

        # Add email column if it doesn't exist
        if 'email' not in current_columns:
            print("[INFO] Adding email column...")
            self.cursor.execute("""
                ALTER TABLE users ADD COLUMN email VARCHAR(255)
            """)
            print("[SUCCESS] email column added (without UNIQUE constraint)")
        else:
            print("[INFO] email column already exists")

        # Add status column if it doesn't exist
        if 'status' not in current_columns:
            print("[INFO] Adding status column...")
            self.cursor.execute("""
                ALTER TABLE users ADD COLUMN status VARCHAR(20) DEFAULT 'active'
            """)

            # Update existing users to have 'active' status
            self.cursor.execute("""
                UPDATE users SET status = 'active' WHERE status IS NULL
            """)
            print("[SUCCESS] status column added and existing data updated")
        else:
            print("[INFO] status column already exists")

        # Add updated_at column if it doesn't exist
        if 'updated_at' not in current_columns:
            print("[INFO] Adding updated_at column...")
            self.cursor.execute("""
                ALTER TABLE users ADD COLUMN updated_at TIMESTAMP
            """)
            # Update existing records to have created_at as updated_at
            self.cursor.execute("""
                UPDATE users SET updated_at = created_at WHERE updated_at IS NULL
            """)
            print("[SUCCESS] updated_at column added and existing data updated")
        else:
            print("[INFO] updated_at column already exists")

        # Add deleted_at column if it doesn't exist (soft delete support)
        if 'deleted_at' not in current_columns:
            print("[INFO] Adding deleted_at column (soft delete support)...")
            self.cursor.execute("""
                ALTER TABLE users ADD COLUMN deleted_at TIMESTAMP
            """)

            # Create index on deleted_at for performance
            try:
                self.cursor.execute("""
                    CREATE INDEX ix_users_deleted_at ON users(deleted_at)
                """)
                print("[SUCCESS] deleted_at column and index added")
            except sqlite3.OperationalError as e:
                if "duplicate column name" not in str(e).lower():
                    print(f"[WARNING] Could not create index: {e}")
        else:
            print("[INFO] deleted_at column already exists")

        # Create unique index on email if it doesn't exist and there's data
        try:
            self.cursor.execute("""
                SELECT name FROM sqlite_master
                WHERE type='index' AND name='ix_users_email'
            """)
            if not self.cursor.fetchone():
                # Check if we have duplicate emails before creating index
                self.cursor.execute("""
                    SELECT email, COUNT(*) as count FROM users
                    WHERE email IS NOT NULL AND email != ''
                    GROUP BY email HAVING count > 1
                """)

                duplicates = self.cursor.fetchall()
                if duplicates:
                    print("[WARNING] Found duplicate email addresses:")
                    for email, count in duplicates:
                        print(f"  - {email}: {count} occurrences")
                    print("[INFO] Skipping unique index creation due to duplicates")
                    print("[INFO] Please resolve duplicate emails manually")
                else:
                    print("[INFO] Creating unique index on email...")
                    self.cursor.execute("""
                        CREATE UNIQUE INDEX ix_users_email ON users(email)
                    """)
                    print("[SUCCESS] email index created")
            else:
                print("[INFO] email index already exists")
        except sqlite3.OperationalError as e:
            print(f"[WARNING] Could not create email index: {e}")

    def migrate_issues_table(self):
        """Migrate issues table if needed."""
        print("\n[INFO] Checking issues table structure...")

        self.cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='issues'
        """)
        if not self.cursor.fetchone():
            print("[INFO] issues table does not exist, will be created on next init")
            return

        # Add any new issue-related columns here if needed
        columns = self.get_table_info('issues')
        current_columns = [col[1] for col in columns]
        print(f"[INFO] Current columns: {current_columns}")

    def migrate_comments_table(self):
        """Migrate comments table if needed."""
        print("\n[INFO] Checking comments table structure...")

        self.cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='comments'
        """)
        if not self.cursor.fetchone():
            print("[INFO] comments table does not exist, will be created on next init")
            return

        columns = self.get_table_info('comments')
        current_columns = [col[1] for col in columns]
        print(f"[INFO] Current columns: {current_columns}")

    def migrate_sessions_table(self):
        """Migrate sessions table if needed."""
        print("\n[INFO] Checking sessions table structure...")

        self.cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='sessions'
        """)
        if not self.cursor.fetchone():
            print("[INFO] sessions table does not exist, will be created on next init")
            return

        columns = self.get_table_info('sessions')
        current_columns = [col[1] for col in columns]
        print(f"[INFO] Current columns: {current_columns}")

    def verify_migration(self):
        """Verify that migration was successful."""
        print("\n[INFO] Verifying migration...")

        try:
            # Check users table
            self.cursor.execute("""
                SELECT name FROM sqlite_master
                WHERE type='table' AND name='users'
            """)
            if self.cursor.fetchone():
                columns = self.get_table_info('users')
                column_names = [col[1] for col in columns]

                required_columns = ['id', 'username', 'password_hash', 'email',
                                  'status', 'created_at', 'updated_at', 'deleted_at']

                for required in required_columns:
                    if required in column_names:
                        print(f"  [OK] {required} column exists")
                    else:
                        print(f"  [MISSING] {required} column missing")

            # Check data integrity
            self.cursor.execute("SELECT COUNT(*) FROM users")
            user_count = self.cursor.fetchone()[0]
            print(f"\n[INFO] Total users in database: {user_count}")

            print("[SUCCESS] Migration verification completed")

        except Exception as e:
            print(f"[ERROR] Verification failed: {e}")

    def run_migration(self):
        """Run complete migration process."""
        print("=" * 50)
        print("Issue Management System - Database Migration")
        print("=" * 50)

        if not self.db_path.exists():
            print(f"[INFO] Database file not found at {self.db_path}")
            print("[INFO] A new database will be created when you initialize the system")
            return True

        try:
            self.connect()

            # Run migrations for each table
            self.migrate_users_table()
            self.migrate_issues_table()
            self.migrate_comments_table()
            self.migrate_sessions_table()

            # Commit changes
            self.conn.commit()
            print("\n[SUCCESS] All changes committed successfully")

            # Verify migration
            self.verify_migration()

            return True

        except Exception as e:
            print(f"\n[ERROR] Migration failed: {e}")
            if self.conn:
                self.conn.rollback()
                print("[INFO] Changes rolled back due to error")
            return False

        finally:
            self.close()


def main():
    """Main entry point."""
    # Get database path
    project_root = Path(__file__).parent.parent.parent
    db_path = project_root / "data" / "issue_system.db"

    parser = argparse.ArgumentParser(description="Database migration tool")
    parser.add_argument("--force", action="store_true",
                       help="Force migration even if database doesn't exist")
    parser.add_argument("--backup", action="store_true", default=True,
                       help="Create backup before migration (default: True)")
    parser.add_argument("--no-backup", action="store_true",
                       help="Skip backup creation")

    args = parser.parse_args()

    # Create migrator
    migrator = DatabaseMigrator(str(db_path))

    # Create backup if requested and database exists
    if not args.no_backup and db_path.exists():
        print("[INFO] Creating database backup...")
        backup_path = migrator.backup_database()
        if not backup_path:
            print("[ERROR] Backup creation failed, aborting migration")
            print("[HINT] Use --no-backup to skip backup (not recommended)")
            sys.exit(1)
    elif args.no_backup:
        print("[WARNING] Backup skipped (--no-backup flag used)")

    # Run migration
    success = migrator.run_migration()

    if success:
        print("\n" + "=" * 50)
        print("Migration completed successfully!")
        print("=" * 50)
        print("\nNext steps:")
        print("1. Start the backend server: ./start.sh")
        print("2. Start the frontend server: cd ../frontend && ./start.sh")
        print("3. Access the application at http://localhost:5173")
        sys.exit(0)
    else:
        print("\n" + "=" * 50)
        print("Migration failed!")
        print("=" * 50)
        print("\nTroubleshooting:")
        print("1. Check the error messages above")
        print("2. Restore from backup if needed")
        print("3. Ensure you have write permissions to the data directory")
        sys.exit(1)


if __name__ == "__main__":
    main()