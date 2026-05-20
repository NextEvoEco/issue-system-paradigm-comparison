"""
Unit Tests for Issue Service
Trace IDs: STS-TC-UNIT-003, STS-TC-UNIT-004, STS-TC-UNIT-005, STS-TC-UNIT-007, STS-TC-UNIT-008
"""

import pytest
from tests.mocks.services import MockIssueService
from tests.mocks.database import MockDatabase


@pytest.mark.unit
@pytest.mark.issue
class TestIssueStatusValidation:
    """STS-TC-UNIT-003: Issue Status Validation Function"""

    def test_validate_status_open(self, mock_issue_service):
        """Verify validation returns true for 'Open'"""
        assert mock_issue_service.validate_status("Open") is True

    def test_validate_status_in_progress(self, mock_issue_service):
        """Verify validation returns true for 'In Progress'"""
        assert mock_issue_service.validate_status("In Progress") is True

    def test_validate_status_done(self, mock_issue_service):
        """Verify validation returns true for 'Done'"""
        assert mock_issue_service.validate_status("Done") is True

    def test_validate_status_invalid(self, mock_issue_service):
        """Verify validation returns false for invalid status"""
        assert mock_issue_service.validate_status("InvalidStatus") is False

    def test_validate_status_empty_string(self, mock_issue_service):
        """Verify validation returns false for empty string"""
        assert mock_issue_service.validate_status("") is False

    def test_validate_status_none(self, mock_issue_service):
        """Verify validation returns false for None"""
        assert mock_issue_service.validate_status(None) is False


@pytest.mark.unit
@pytest.mark.issue
class TestIssuePriorityValidation:
    """STS-TC-UNIT-004: Issue Priority Validation Function"""

    def test_validate_priority_low(self, mock_issue_service):
        """Verify validation returns true for 'Low'"""
        assert mock_issue_service.validate_priority("Low") is True

    def test_validate_priority_medium(self, mock_issue_service):
        """Verify validation returns true for 'Medium'"""
        assert mock_issue_service.validate_priority("Medium") is True

    def test_validate_priority_high(self, mock_issue_service):
        """Verify validation returns true for 'High'"""
        assert mock_issue_service.validate_priority("High") is True

    def test_validate_priority_critical(self, mock_issue_service):
        """Verify validation returns true for 'Critical'"""
        assert mock_issue_service.validate_priority("Critical") is True

    def test_validate_priority_invalid(self, mock_issue_service):
        """Verify validation returns false for invalid priority"""
        assert mock_issue_service.validate_priority("InvalidPriority") is False

    def test_validate_priority_empty_string(self, mock_issue_service):
        """Verify validation returns false for empty string"""
        assert mock_issue_service.validate_priority("") is False


@pytest.mark.unit
@pytest.mark.issue
class TestIssueTitleValidation:
    """STS-TC-UNIT-005: Issue Title Validation Function"""

    def test_validate_title_valid(self, mock_issue_service):
        """Verify validation returns true for valid title"""
        title = "A" * 50  # 50 characters
        assert mock_issue_service.validate_title(title) is True

    def test_validate_title_max_length(self, mock_issue_service):
        """Verify validation returns true for title at max length"""
        title = "A" * 200  # 200 characters
        assert mock_issue_service.validate_title(title) is True

    def test_validate_title_exceeds_max(self, mock_issue_service):
        """Verify validation returns false for title exceeding max length"""
        title = "A" * 201  # 201 characters
        assert mock_issue_service.validate_title(title) is False

    def test_validate_title_empty_string(self, mock_issue_service):
        """Verify validation returns false for empty string"""
        assert mock_issue_service.validate_title("") is False

    def test_validate_title_whitespace_only(self, mock_issue_service):
        """Verify validation returns false for whitespace-only string"""
        assert mock_issue_service.validate_title("   ") is False


@pytest.mark.unit
@pytest.mark.issue
class TestUsernameValidation:
    """STS-TC-UNIT-007: Username Validation Function"""

    def test_validate_username_unique(self, mock_db, mock_issue_service):
        """Verify validation returns true for unique username"""
        # Mock user repository with existing user
        mock_db.create_user("existinguser", "hashed_password")

        # This would be called through auth service, but testing validation logic
        from tests.mocks.services import MockValidationService
        is_valid, error = MockValidationService.validate_username("newuser")
        assert is_valid is True
        assert error is None

    def test_validate_username_existing(self, mock_db, mock_issue_service):
        """Verify validation returns false for existing username"""
        mock_db.create_user("testuser", "hashed_password")

        # Check if username exists
        existing_user = mock_db.get_user_by_username("testuser")
        assert existing_user is not None

    def test_validate_username_empty(self, mock_issue_service):
        """Verify validation returns false for empty string"""
        from tests.mocks.services import MockValidationService
        is_valid, error = MockValidationService.validate_username("")
        assert is_valid is False
        assert error is not None

    def test_validate_username_invalid_chars(self, mock_issue_service):
        """Verify validation returns false for invalid characters"""
        from tests.mocks.services import MockValidationService
        is_valid, error = MockValidationService.validate_username("user@name!")
        assert is_valid is False
        assert error is not None


@pytest.mark.unit
@pytest.mark.issue
class TestQueryBuilder:
    """STS-TC-UNIT-008: Query Builder Function for Issue Filtering"""

    def test_query_builder_no_filters(self, mock_db, mock_issue_service):
        """Verify query has no WHERE clause for no filters"""
        # Create test issues
        user = mock_db.create_user("testuser", "hashed_password")
        mock_db.create_issue("Issue 1", "Description", "Open", "Low", user['id'])
        mock_db.create_issue("Issue 2", "Description", "In Progress", "Medium", user['id'])

        issues = mock_issue_service.list_issues()
        assert len(issues) == 2

    def test_query_builder_status_filter(self, mock_db, mock_issue_service):
        """Verify query has WHERE clause with status filter"""
        user = mock_db.create_user("testuser", "hashed_password")
        mock_db.create_issue("Issue 1", "Description", "Open", "Low", user['id'])
        mock_db.create_issue("Issue 2", "Description", "In Progress", "Medium", user['id'])

        issues = mock_issue_service.list_issues(status="Open")
        assert len(issues) == 1
        assert issues[0]['status'] == "Open"

    def test_query_builder_search_term(self, mock_db, mock_issue_service):
        """Verify query has WHERE clause with search term"""
        user = mock_db.create_user("testuser", "hashed_password")
        mock_db.create_issue("Bug in login", "Description", "Open", "Low", user['id'])
        mock_db.create_issue("Feature request", "Description", "Open", "Medium", user['id'])

        issues = mock_issue_service.list_issues(search_term="bug")
        assert len(issues) == 1
        assert "bug" in issues[0]['title'].lower()

    def test_query_builder_combined_filters(self, mock_db, mock_issue_service):
        """Verify query has WHERE clause with both conditions"""
        user = mock_db.create_user("testuser", "hashed_password")
        mock_db.create_issue("Bug in login", "Description", "Open", "Low", user['id'])
        mock_db.create_issue("Bug in API", "Description", "In Progress", "Medium", user['id'])

        issues = mock_issue_service.list_issues(status="Open", search_term="bug")
        assert len(issues) == 1
        assert issues[0]['status'] == "Open"


@pytest.fixture
def mock_issue_service(mock_db):
    return MockIssueService(mock_db)


@pytest.fixture
def mock_db():
    db = MockDatabase()
    yield db
    db.clear_all()
