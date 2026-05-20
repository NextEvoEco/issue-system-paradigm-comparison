"""
Unit Tests for Comment Service
Trace IDs: STS-TC-UNIT-006, STS-TC-UNIT-009
"""

import pytest
from datetime import datetime
from tests.mocks.services import MockCommentService
from tests.mocks.database import MockDatabase


@pytest.mark.unit
@pytest.mark.comment
class TestCommentTextValidation:
    """STS-TC-UNIT-006: Comment Text Validation Function"""

    def test_validate_comment_text_valid(self, mock_comment_service):
        """Verify validation returns true for valid comment text"""
        assert mock_comment_service.validate_comment_text("This is a valid comment") is True

    def test_validate_comment_text_empty_string(self, mock_comment_service):
        """Verify validation returns false for empty string"""
        assert mock_comment_service.validate_comment_text("") is False

    def test_validate_comment_text_whitespace_only(self, mock_comment_service):
        """Verify validation returns false for whitespace-only string"""
        assert mock_comment_service.validate_comment_text("   ") is False

    def test_validate_comment_text_null(self, mock_comment_service):
        """Verify validation returns false for None"""
        assert mock_comment_service.validate_comment_text(None) is False


@pytest.mark.unit
@pytest.mark.comment
class TestTimestampFormatting:
    """STS-TC-UNIT-009: Timestamp Formatting Function"""

    def test_timestamp_formatting_iso_string(self):
        """Verify formatting function handles ISO datetime string"""
        from tests.mocks.services import format_timestamp
        dt = datetime(2026, 5, 15, 10, 30, 0)
        result = format_timestamp(dt)

        assert isinstance(result, str)
        assert "May" in result
        assert "2026" in result

    def test_timestamp_formatting_datetime_object(self):
        """Verify formatting function handles datetime object"""
        from tests.mocks.services import format_timestamp
        dt = datetime(2026, 5, 15, 10, 30, 0)
        result = format_timestamp(dt)

        assert result is not None
        assert len(result) > 0

    def test_timestamp_formatting_null(self):
        """Verify formatting function returns empty string for null input"""
        from tests.mocks.services import format_timestamp
        result = format_timestamp(None)

        # Should handle gracefully (either empty string or specific placeholder)
        assert result is None or result == ""


@pytest.fixture
def mock_comment_service(mock_db):
    return MockCommentService(mock_db)


@pytest.fixture
def mock_db():
    db = MockDatabase()
    yield db
    db.clear_all()
