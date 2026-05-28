"""
Mock Database Implementation for Testing
Provides in-memory database operations to simulate SQLAlchemy behavior
"""

from typing import Dict, List, Optional, Any
from datetime import datetime
import threading


class MockDatabase:
    """Mock database with in-memory storage for testing"""

    def __init__(self):
        self._storage: Dict[str, List[Dict]] = {
            'users': [],
            'issues': [],
            'comments': [],
            'issue_comments': [],
            'sessions': []
        }
        self._lock = threading.Lock()
        self._next_id = {
            'users': 1,
            'issues': 1,
            'comments': 1,
            'issue_comments': 1,
            'sessions': 1
        }

    def add(self, table: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Add a record to the specified table"""
        with self._lock:
            if table not in self._storage:
                raise ValueError(f"Table '{table}' does not exist")

            # Auto-generate ID if not provided
            if 'id' not in data:
                data = data.copy()
                data['id'] = self._next_id[table]
                self._next_id[table] += 1

            # Add timestamps
            if 'created_at' not in data:
                data['created_at'] = datetime.utcnow()
            if 'updated_at' not in data:
                data['updated_at'] = datetime.utcnow()

            self._storage[table].append(data)
            return data.copy()

    def get(self, table: str, record_id: int) -> Optional[Dict[str, Any]]:
        """Get a record by ID from the specified table"""
        with self._lock:
            if table not in self._storage:
                raise ValueError(f"Table '{table}' does not exist")

            for record in self._storage[table]:
                if record.get('id') == record_id:
                    return record.copy()
            return None

    def find(self, table: str, **filters) -> List[Dict[str, Any]]:
        """Find records matching the given filters"""
        with self._lock:
            if table not in self._storage:
                raise ValueError(f"Table '{table}' does not exist")

            results = self._storage[table].copy()

            for key, value in filters.items():
                results = [r for r in results if r.get(key) == value]

            return results

    def update(self, table: str, record_id: int, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Update a record by ID"""
        with self._lock:
            if table not in self._storage:
                raise ValueError(f"Table '{table}' does not exist")

            for i, record in enumerate(self._storage[table]):
                if record.get('id') == record_id:
                    # Update the record
                    updated_record = {**record, **data, 'updated_at': datetime.utcnow()}
                    self._storage[table][i] = updated_record
                    return updated_record.copy()
            return None

    def delete(self, table: str, record_id: int) -> bool:
        """Delete a record by ID"""
        with self._lock:
            if table not in self._storage:
                raise ValueError(f"Table '{table}' does not exist")

            for i, record in enumerate(self._storage[table]):
                if record.get('id') == record_id:
                    del self._storage[table][i]
                    return True
            return False

    def query(self, table: str, filters: Optional[Dict] = None,
              order_by: Optional[str] = None, limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """Execute a complex query with filtering, ordering, and limiting"""
        with self._lock:
            if table not in self._storage:
                raise ValueError(f"Table '{table}' does not exist")

            results = self._storage[table].copy()

            # Apply filters
            if filters:
                for key, value in filters.items():
                    if isinstance(value, str) and '%' in value:
                        # LIKE query
                        pattern = value.replace('%', '')
                        results = [r for r in results if pattern.lower() in str(r.get(key, '')).lower()]
                    else:
                        results = [r for r in results if r.get(key) == value]

            # Apply ordering
            if order_by:
                reverse = order_by.startswith('-')
                order_field = order_by.lstrip('-')
                results = sorted(results, key=lambda x: x.get(order_field, ''), reverse=reverse)

            # Apply limit
            if limit:
                results = results[:limit]

            return results

    def count(self, table: str, **filters) -> int:
        """Count records matching the given filters"""
        return len(self.find(table, **filters))

    def exists(self, table: str, **filters) -> bool:
        """Check if any records match the given filters"""
        return len(self.find(table, **filters)) > 0

    def clear(self, table: Optional[str] = None):
        """Clear all data from a specific table or all tables"""
        with self._lock:
            if table:
                if table in self._storage:
                    self._storage[table] = []
            else:
                for table_name in self._storage:
                    self._storage[table_name] = []

    def get_all(self, table: str) -> List[Dict[str, Any]]:
        """Get all records from a table"""
        with self._lock:
            if table not in self._storage:
                raise ValueError(f"Table '{table}' does not exist")
            return [record.copy() for record in self._storage[table]]


# Global mock database instance
mock_db = MockDatabase()


def get_mock_db() -> MockDatabase:
    """Get the global mock database instance"""
    return mock_db


def reset_mock_db():
    """Reset the mock database to initial state"""
    mock_db.clear()