"""
Issue Management Unit Tests

Tests for issue-related functions and services.
Trace IDs: TEST-BE-UNIT-005 to TEST-BE-UNIT-009

STS Traceability:
- STS-TC-UNIT-005: Issue Status Validation
- STS-TC-UNIT-006: Issue Priority Validation
- STS-TC-UNIT-007: Issue Title Validation
- STS-TC-UNIT-008: Issue Query Builder - Status Filter
- STS-TC-UNIT-009: Issue Query Builder - Search Filter
"""

import pytest

from mocks.database import get_mock_db
from mocks.services import get_mock_issue_service, MockIssueService


class TestIssueStatusValidation:
    """TEST-BE-UNIT-005: Issue Status Validation"""

    def test_should_accept_open_status(self):
        """Verify 'Open' status is accepted"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_issue_status('Open')

        assert is_valid is True
        assert error is None

    def test_should_accept_in_progress_status(self):
        """Verify 'In Progress' status is accepted"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_issue_status('In Progress')

        assert is_valid is True
        assert error is None

    def test_should_accept_done_status(self):
        """Verify 'Done' status is accepted"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_issue_status('Done')

        assert is_valid is True
        assert error is None

    def test_should_reject_invalid_status(self):
        """Verify invalid status is rejected"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_issue_status('Invalid')

        assert is_valid is False
        assert error is not None


class TestIssuePriorityValidation:
    """TEST-BE-UNIT-006: Issue Priority Validation"""

    def test_should_accept_low_priority(self):
        """Verify 'Low' priority is accepted"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_issue_priority('Low')

        assert is_valid is True
        assert error is None

    def test_should_accept_medium_priority(self):
        """Verify 'Medium' priority is accepted"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_issue_priority('Medium')

        assert is_valid is True
        assert error is None

    def test_should_accept_high_priority(self):
        """Verify 'High' priority is accepted"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_issue_priority('High')

        assert is_valid is True
        assert error is None

    def test_should_reject_invalid_priority(self):
        """Verify invalid priority is rejected"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_issue_priority('Invalid')

        assert is_valid is False
        assert error is not None


class TestIssueTitleValidation:
    """TEST-BE-UNIT-007: Issue Title Validation"""

    def test_should_accept_title_with_1_character(self):
        """Verify title with 1 char is accepted"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_issue_title('A')

        assert is_valid is True
        assert error is None

    def test_should_accept_title_with_200_characters(self):
        """Verify title with 200 chars is accepted"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_issue_title('A' * 200)

        assert is_valid is True
        assert error is None

    def test_should_reject_title_with_201_characters(self):
        """Verify title with 201+ chars is rejected"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_issue_title('A' * 201)

        assert is_valid is False
        assert 'at most 200 characters' in error

    def test_should_reject_whitespace_only_title(self):
        """Verify whitespace-only title is rejected"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_issue_title('   ')

        assert is_valid is False
        assert error is not None

    def test_should_reject_empty_title(self):
        """Verify empty title is rejected"""
        from mocks.middleware import MockValidationMiddleware

        validator = MockValidationMiddleware()
        is_valid, error = validator.validate_issue_title('')

        assert is_valid is False
        assert 'required' in error


class TestIssueQueryBuilder:
    """TEST-BE-UNIT-008/009: Issue Query Builder"""

    def test_should_apply_status_filter_when_provided(self, mock_issue_service):
        """Verify status filter is applied"""
        # Create issues with different statuses
        mock_issue_service.create_issue(
            title='Open Issue',
            reporter_id=1,
            status='Open'
        )
        mock_issue_service.create_issue(
            title='Done Issue',
            reporter_id=1,
            status='Done'
        )

        # Query with status filter
        results = mock_issue_service.list_issues(status='Open')

        assert all(i.status == 'Open' for i in results)

    def test_should_not_include_status_filter_when_not_provided(self, mock_issue_service):
        """Verify no status filter when not provided"""
        results = mock_issue_service.list_issues()

        assert len(results) > 0

    def test_should_apply_search_filter_when_provided(self, mock_issue_service):
        """Verify search filter is applied"""
        results = mock_issue_service.list_issues(search='Test')

        assert all('test' in i.title.lower() for i in results)

    def test_should_not_include_search_filter_when_not_provided(self, mock_issue_service):
        """Verify no search filter when not provided"""
        results = mock_issue_service.list_issues()

        assert len(results) > 0
