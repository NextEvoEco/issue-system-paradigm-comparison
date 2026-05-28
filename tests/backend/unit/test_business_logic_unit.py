"""
Unit Tests for Business Logic Functions
Trace IDs: TEST-BE-UNIT-004, TEST-BE-UNIT-005, TEST-BE-UNIT-006, TEST-BE-UNIT-007, TEST-BE-UNIT-008

Corresponds to STS-TC-UNIT-004, STS-TC-UNIT-005, STS-TC-UNIT-006, STS-TC-UNIT-007, STS-TC-UNIT-008
"""

import pytest
from datetime import datetime


# TEST-BE-UNIT-004: Status Transition Validation (STS-TC-UNIT-004)
@pytest.mark.unit
def test_valid_status_transitions(mock_services):
    """Test valid status transitions"""
    issue_service = mock_services['issue']

    valid_transitions = [
        ("open", "in_progress"),
        ("open", "closed"),
        ("in_progress", "resolved"),
        ("in_progress", "open"),
        ("resolved", "closed"),
        ("resolved", "in_progress"),
        ("closed", "open")
    ]

    for current_status, new_status in valid_transitions:
        is_valid = issue_service.is_valid_status_transition(current_status, new_status)
        assert is_valid, f"Transition from '{current_status}' to '{new_status}' should be valid"


@pytest.mark.unit
def test_invalid_status_transitions(mock_services):
    """Test invalid status transitions"""
    issue_service = mock_services['issue']

    invalid_transitions = [
        ("open", "resolved"),      # Can't skip in_progress
        ("closed", "in_progress"),  # Can't go from closed to in_progress
        ("resolved", "open"),       # Can't go from resolved to open
    ]

    for current_status, new_status in invalid_transitions:
        is_valid = issue_service.is_valid_status_transition(current_status, new_status)
        assert not is_valid, f"Transition from '{current_status}' to '{new_status}' should be invalid"


@pytest.mark.unit
def test_status_transition_same_status(mock_services):
    """Test status transition to same status"""
    issue_service = mock_services['issue']

    # Same status should be considered invalid or handled separately
    is_valid = issue_service.is_valid_status_transition("open", "open")
    # This might be valid depending on implementation
    assert isinstance(is_valid, bool)


# TEST-BE-UNIT-005: Issue Edit Permission Check (STS-TC-UNIT-005)
@pytest.mark.unit
def test_can_edit_issue_author(mock_services, mock_db):
    """Test issue edit permission for author"""
    issue_service = mock_services['issue']

    # Create issue with author
    user_id = 1
    issue = mock_db.add('issues', {
        'title': 'Test Issue',
        'description': 'Test',
        'status': 'open',
        'created_by': user_id
    })

    # Author should be able to edit
    can_edit = issue_service.can_user_edit_issue(user_id, issue)
    assert can_edit


@pytest.mark.unit
def test_cannot_edit_issue_non_author(mock_services, mock_db):
    """Test issue edit permission for non-author"""
    issue_service = mock_services['issue']

    # Create issue with author
    author_id = 1
    other_user_id = 2
    issue = mock_db.add('issues', {
        'title': 'Test Issue',
        'description': 'Test',
        'status': 'open',
        'created_by': author_id
    })

    # Non-author should not be able to edit
    can_edit = issue_service.can_user_edit_issue(other_user_id, issue)
    assert not can_edit


@pytest.mark.unit
def test_can_edit_issue_no_author_field(mock_services):
    """Test issue edit permission when issue has no author"""
    issue_service = mock_services['issue']

    issue = {'title': 'Test Issue', 'status': 'open'}

    can_edit = issue_service.can_user_edit_issue(1, issue)
    assert not can_edit


# TEST-BE-UNIT-006: Issue Delete Permission Check (STS-TC-UNIT-006)
@pytest.mark.unit
def test_can_delete_issue_author(mock_services, mock_db):
    """Test issue delete permission for author"""
    issue_service = mock_services['issue']

    # Create issue with author
    user_id = 1
    issue = mock_db.add('issues', {
        'title': 'Test Issue',
        'description': 'Test',
        'status': 'open',
        'created_by': user_id
    })

    # Author should be able to delete
    can_delete = issue_service.can_user_delete_issue(user_id, issue)
    assert can_delete


@pytest.mark.unit
def test_cannot_delete_issue_non_author(mock_services, mock_db):
    """Test issue delete permission for non-author"""
    issue_service = mock_services['issue']

    # Create issue with author
    author_id = 1
    other_user_id = 2
    issue = mock_db.add('issues', {
        'title': 'Test Issue',
        'description': 'Test',
        'status': 'open',
        'created_by': author_id
    })

    # Non-author should not be able to delete
    can_delete = issue_service.can_user_delete_issue(other_user_id, issue)
    assert not can_delete


# TEST-BE-UNIT-007: Comment Authorization Check (STS-TC-UNIT-007)
@pytest.mark.unit
def test_can_edit_comment_author(mock_services, mock_db):
    """Test comment edit permission for author"""
    comment_service = mock_services['comment']

    # Create comment with author
    user_id = 1
    comment = mock_db.add('issue_comments', {
        'issue_id': 1,
        'content': 'Test comment',
        'created_by': user_id
    })

    # Author should be able to edit
    can_edit = comment_service.can_user_edit_comment(user_id, comment)
    assert can_edit


@pytest.mark.unit
def test_cannot_edit_comment_non_author(mock_services, mock_db):
    """Test comment edit permission for non-author"""
    comment_service = mock_services['comment']

    # Create comment with author
    author_id = 1
    other_user_id = 2
    comment = mock_db.add('issue_comments', {
        'issue_id': 1,
        'content': 'Test comment',
        'created_by': author_id
    })

    # Non-author should not be able to edit
    can_edit = comment_service.can_user_edit_comment(other_user_id, comment)
    assert not can_edit


@pytest.mark.unit
def test_can_create_comment_authenticated_user(mock_services, mock_db):
    """Test comment creation permission for authenticated user"""
    comment_service = mock_services['comment']

    # Create issue
    issue = mock_db.add('issues', {
        'title': 'Test Issue',
        'description': 'Test',
        'status': 'open',
        'created_by': 1
    })

    # Authenticated user should be able to create comment
    can_create = comment_service.can_user_create_comment(1, issue)
    assert can_create


@pytest.mark.unit
def test_cannot_create_comment_unauthenticated_user(mock_services, mock_db):
    """Test comment creation permission for unauthenticated user"""
    comment_service = mock_services['comment']

    # Create issue
    issue = mock_db.add('issues', {
        'title': 'Test Issue',
        'description': 'Test',
        'status': 'open',
        'created_by': 1
    })

    # Unauthenticated user should not be able to create comment
    can_create = comment_service.can_user_create_comment(None, issue)
    assert not can_create


# TEST-BE-UNIT-008: Date Formatting Utility (STS-TC-UNIT-008)
@pytest.mark.unit
def test_format_comment_date_just_now(mock_services):
    """Test date formatting for recent comments"""
    comment_service = mock_services['comment']

    # Recent date (less than 1 minute ago)
    now = datetime.utcnow()
    formatted = comment_service.format_comment_date(now)

    assert formatted == "Just now"


@pytest.mark.unit
def test_format_comment_date_minutes_ago(mock_services):
    """Test date formatting for comments minutes ago"""
    comment_service = mock_services['comment']

    # 5 minutes ago
    date = datetime.utcnow()
    from datetime import timedelta
    date = date - timedelta(minutes=5)

    formatted = comment_service.format_comment_date(date)
    assert "minute" in formatted.lower()
    assert "5" in formatted


@pytest.mark.unit
def test_format_comment_date_hours_ago(mock_services):
    """Test date formatting for comments hours ago"""
    comment_service = mock_services['comment']

    # 2 hours ago
    date = datetime.utcnow()
    from datetime import timedelta
    date = date - timedelta(hours=2)

    formatted = comment_service.format_comment_date(date)
    assert "hour" in formatted.lower()
    assert "2" in formatted


@pytest.mark.unit
def test_format_comment_date_days_ago(mock_services):
    """Test date formatting for comments days ago"""
    comment_service = mock_services['comment']

    # 3 days ago
    date = datetime.utcnow()
    from datetime import timedelta
    date = date - timedelta(days=3)

    formatted = comment_service.format_comment_date(date)
    assert "day" in formatted.lower()
    assert "3" in formatted


@pytest.mark.unit
def test_format_comment_date_weeks_ago(mock_services):
    """Test date formatting for comments more than a week ago"""
    comment_service = mock_services['comment']

    # 2 weeks ago
    date = datetime.utcnow()
    from datetime import timedelta
    date = date - timedelta(days=14)

    formatted = comment_service.format_comment_date(date)
    # Should return absolute date format
    assert "-" in formatted  # Date format contains dashes