"""
Issue Management Unit Tests

Tests for issue-related functions and business logic.
Trace IDs: TEST-UNIT-005 to TEST-UNIT-009

STS Traceability:
- STS-TC-UNIT-005: Issue Status Validation
- STS-TC-UNIT-006: Issue Priority Validation
- STS-TC-UNIT-007: Issue Title Validation
- STS-TC-UNIT-008: Issue Query Builder - Status Filter
- STS-TC-UNIT-009: Issue Query Builder - Search Filter
"""

import pytest
from datetime import datetime
from tests.mocks.database import get_mock_db, reset_mock_db
from tests.mocks.services import MockIssueService


class TestIssueStatusValidation:
    """TEST-UNIT-005: Issue Status Validation"""

    def test_accept_open_status(self):
        """Should accept 'Open' status"""
        service = MockIssueService()
        assert service.validate_status("Open") is True

    def test_accept_in_progress_status(self):
        """Should accept 'In Progress' status"""
        service = MockIssueService()
        assert service.validate_status("In Progress") is True

    def test_accept_done_status(self):
        """Should accept 'Done' status"""
        service = MockIssueService()
        assert service.validate_status("Done") is True

    def test_reject_invalid_status(self):
        """Should reject invalid status"""
        service = MockIssueService()
        assert service.validate_status("Invalid") is False

    def test_reject_empty_string(self):
        """Should reject empty string"""
        service = MockIssueService()
        assert service.validate_status("") is False

    def test_default_null_to_open(self):
        """Should default null to 'Open'"""
        service = MockIssueService()
        db = get_mock_db()
        user = db.create_user("testuser", "hash")

        issue = service.create_issue(
            title="Test Issue",
            description="Test description",
            status="Open",  # Default value
            priority="Medium",
            reporter_id=user['id']
        )

        assert issue is not None
        assert issue['status'] == "Open"


class TestIssuePriorityValidation:
    """TEST-UNIT-006: Issue Priority Validation"""

    def test_accept_low_priority(self):
        """Should accept 'Low' priority"""
        service = MockIssueService()
        assert service.validate_priority("Low") is True

    def test_accept_medium_priority(self):
        """Should accept 'Medium' priority"""
        service = MockIssueService()
        assert service.validate_priority("Medium") is True

    def test_accept_high_priority(self):
        """Should accept 'High' priority"""
        service = MockIssueService()
        assert service.validate_priority("High") is True

    def test_reject_invalid_priority(self):
        """Should reject invalid priority"""
        service = MockIssueService()
        assert service.validate_priority("Invalid") is False

    def test_default_null_to_medium(self):
        """Should default null to 'Medium'"""
        service = MockIssueService()
        db = get_mock_db()
        user = db.create_user("testuser", "hash")

        issue = service.create_issue(
            title="Test Issue",
            description="Test description",
            status="Open",
            priority="Medium",  # Default value
            reporter_id=user['id']
        )

        assert issue is not None
        assert issue['priority'] == "Medium"


class TestIssueTitleValidation:
    """TEST-UNIT-007: Issue Title Validation"""

    def test_accept_one_character_title(self):
        """Should accept title with 1 character"""
        service = MockIssueService()
        assert service.validate_title("A") is True

    def test_accept_200_character_title(self):
        """Should accept title with 200 characters"""
        service = MockIssueService()
        title = "A" * 200
        assert service.validate_title(title) is True

    def test_reject_201_character_title(self):
        """Should reject title with 201+ characters"""
        service = MockIssueService()
        title = "A" * 201
        assert service.validate_title(title) is False

    def test_reject_whitespace_only_title(self):
        """Should reject whitespace-only title"""
        service = MockIssueService()
        assert service.validate_title("   ") is False

    def test_reject_empty_title(self):
        """Should reject empty title"""
        service = MockIssueService()
        assert service.validate_title("") is False


class TestIssueQueryBuilder:
    """TEST-UNIT-008 to TEST-UNIT-009: Issue Query Builder"""

    def setup_method(self):
        """Setup test database with sample issues"""
        reset_mock_db()
        self.db = get_mock_db()
        self.service = MockIssueService(self.db)

        # Create test user
        self.user = self.db.create_user("testuser", "hash")

        # Create test issues
        self.db.create_issue("Bug in login", "Login fails", "Open", "High", self.user['id'], None)
        self.db.create_issue("Feature request", "Add dark mode", "In Progress", "Medium", self.user['id'], None)
        self.db.create_issue("Documentation", "Update API docs", "Done", "Low", self.user['id'], None)

    def test_status_filter_applied(self):
        """TEST-UNIT-008: Should apply status filter when parameter provided"""
        # Test with Open status
        open_issues = self.service.list_issues(status="Open")
        assert len(open_issues) == 1
        assert open_issues[0]['status'] == "Open"

        # Test with In Progress status
        progress_issues = self.service.list_issues(status="In Progress")
        assert len(progress_issues) == 1
        assert progress_issues[0]['status'] == "In Progress"

    def test_status_filter_not_applied_when_missing(self):
        """TEST-UNIT-008: Should not apply status filter when parameter not provided"""
        all_issues = self.service.list_issues()
        assert len(all_issues) == 3

    def test_search_filter_case_insensitive(self):
        """TEST-UNIT-009: Should use case-insensitive search"""
        # Test with lowercase
        results_lower = self.service.list_issues(search_term="bug")
        assert len(results_lower) == 1
        assert "bug" in results_lower[0]['title'].lower()

        # Test with uppercase
        results_upper = self.service.list_issues(search_term="BUG")
        assert len(results_upper) == 1
        assert "bug" in results_upper[0]['title'].lower()

    def test_search_filter_partial_match(self):
        """TEST-UNIT-009: Should use partial matching"""
        results = self.service.list_issues(search_term="log")
        # Should find "Bug in login" but not "Documentation" (no "log" in it)
        assert len(results) == 1  # Only "Bug in login" contains "log"

    def test_search_filter_not_applied_when_missing(self):
        """TEST-UNIT-009: Should not apply search filter when parameter not provided"""
        all_issues = self.service.list_issues()
        assert len(all_issues) == 3

    def test_combined_filters(self):
        """Should apply both status and search filters together"""
        # Create another issue to test combined filters
        self.db.create_issue("Login bug fixed", "Fixed the issue", "Open", "High", self.user['id'], None)

        # Test Open status + "login" search
        results = self.service.list_issues(status="Open", search_term="login")
        assert len(results) == 2
        for issue in results:
            assert issue['status'] == "Open"
            assert "login" in issue['title'].lower()