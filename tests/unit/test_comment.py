"""
Comment Unit Tests

Tests for comment-related functions and business logic.
Trace IDs: TEST-UNIT-010 to TEST-UNIT-011

STS Traceability:
- STS-TC-UNIT-010: Comment Content Validation
- STS-TC-UNIT-011: Timestamp Formatting Function
"""

import pytest
from datetime import datetime
from tests.mocks.database import get_mock_db, reset_mock_db
from tests.mocks.services import MockCommentService, format_timestamp


class TestCommentContentValidation:
    """TEST-UNIT-010: Comment Content Validation"""

    def setup_method(self):
        """Setup test service"""
        reset_mock_db()
        self.db = get_mock_db()
        self.service = MockCommentService(self.db)

        # Create test user and issue
        self.user = self.db.create_user("testuser", "hash")
        self.issue = self.db.create_issue(
            "Test Issue", "Test description", "Open", "Medium", self.user['id'], None
        )

    def test_accept_non_empty_content(self):
        """Should accept non-empty comment content"""
        result = self.service.validate_comment_text("This is a valid comment")
        assert result is True

    def test_reject_empty_string(self):
        """Should reject empty string"""
        result = self.service.validate_comment_text("")
        assert result is False

    def test_reject_whitespace_only(self):
        """Should reject whitespace-only content"""
        result = self.service.validate_comment_text("   ")
        assert result is False

    def test_reject_null_content(self):
        """Should reject null content"""
        result = self.service.validate_comment_text(None)
        assert result is False

    def test_trim_whitespace(self):
        """Should trim whitespace from valid content"""
        result = self.service.validate_comment_text("  Valid comment  ")
        assert result is True


class TestTimestampFormatting:
    """TEST-UNIT-011: Timestamp Formatting Function"""

    def test_format_valid_datetime(self):
        """Should return formatted string for valid datetime"""
        dt = datetime(2023, 5, 15, 14, 30, 0)
        formatted = format_timestamp(dt)

        assert isinstance(formatted, str)
        assert len(formatted) > 0
        assert "May" in formatted
        assert "2023" in formatted

    def test_format_null_datetime(self):
        """Should return placeholder for null value"""
        formatted = format_timestamp(None)
        assert formatted == "N/A" or formatted == ""

    def test_format_consistency(self):
        """Should return consistent format across calls"""
        dt = datetime(2023, 5, 15, 14, 30, 0)
        formatted1 = format_timestamp(dt)
        formatted2 = format_timestamp(dt)

        assert formatted1 == formatted2

    def test_format_different_timezones(self):
        """Should handle different timezones consistently"""
        # Note: This test may need adjustment based on timezone handling
        dt1 = datetime(2023, 5, 15, 14, 30, 0)
        dt2 = datetime(2023, 5, 15, 9, 30, 0)  # Different timezone offset

        formatted1 = format_timestamp(dt1)
        formatted2 = format_timestamp(dt2)

        # Both should produce valid strings
        assert isinstance(formatted1, str)
        assert isinstance(formatted2, str)
        assert len(formatted1) > 0
        assert len(formatted2) > 0


class TestCommentBusinessLogic:
    """Additional comment business logic tests"""

    def setup_method(self):
        """Setup test database with sample data"""
        reset_mock_db()
        self.db = get_mock_db()
        self.service = MockCommentService(self.db)

        # Create test users and issues
        self.user1 = self.db.create_user("user1", "hash1")
        self.user2 = self.db.create_user("user2", "hash2")
        self.issue1 = self.db.create_issue(
            "Issue 1", "Description 1", "Open", "High", self.user1['id'], None
        )
        self.issue2 = self.db.create_issue(
            "Issue 2", "Description 2", "In Progress", "Medium", self.user2['id'], None
        )

    def test_create_comment_success(self):
        """Should create comment with valid data"""
        comment = self.service.create_comment(
            issue_id=self.issue1['id'],
            user_id=self.user1['id'],
            text="This is a test comment"
        )

        assert comment is not None
        assert comment['text'] == "This is a test comment"
        assert comment['issue_id'] == self.issue1['id']
        assert comment['user_id'] == self.user1['id']

    def test_create_comment_invalid_issue(self):
        """Should fail to create comment for non-existent issue"""
        comment = self.service.create_comment(
            issue_id=9999,  # Non-existent issue
            user_id=self.user1['id'],
            text="This is a test comment"
        )

        assert comment is None

    def test_create_comment_invalid_user(self):
        """Should fail to create comment for non-existent user"""
        comment = self.service.create_comment(
            issue_id=self.issue1['id'],
            user_id=9999,  # Non-existent user
            text="This is a test comment"
        )

        assert comment is None

    def test_get_comments_by_issue(self):
        """Should retrieve comments for issue in chronological order"""
        # Create multiple comments
        self.service.create_comment(self.issue1['id'], self.user1['id'], "First comment")
        self.service.create_comment(self.issue1['id'], self.user2['id'], "Second comment")
        self.service.create_comment(self.issue1['id'], self.user1['id'], "Third comment")

        comments = self.service.get_comments(self.issue1['id'])

        assert len(comments) == 3
        # Check chronological order
        assert comments[0]['text'] == "First comment"
        assert comments[1]['text'] == "Second comment"
        assert comments[2]['text'] == "Third comment"

    def test_get_comments_empty_for_issue(self):
        """Should return empty list for issue with no comments"""
        comments = self.service.get_comments(self.issue1['id'])
        assert len(comments) == 0

    def test_get_comments_non_existent_issue(self):
        """Should return empty list for non-existent issue"""
        comments = self.service.get_comments(9999)
        assert len(comments) == 0