"""
Integration Tests for Issue Management API Endpoints
Trace IDs: TEST-BE-INT-004, TEST-BE-INT-005, TEST-BE-INT-006, TEST-BE-INT-007

Corresponds to STS-TC-INT-004, STS-TC-INT-005, STS-TC-INT-006, STS-TC-INT-007
"""

import pytest
from tests.backend.mocks.middleware import MockRequest, MockResponse


# TEST-BE-INT-004: Issue Creation API Endpoint (STS-TC-INT-004)
@pytest.mark.integration
async def test_create_issue_authenticated(mock_app, mock_services):
    """Test issue creation with authenticated user"""
    # Create user and session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Create issue request
    request = MockRequest()
    request.method = "POST"
    request.url = "/api/issues"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }
    request.body = {
        'title': 'Test Issue',
        'description': 'This is a test issue',
        'status': 'open'
    }

    response = await mock_app.call_route("/api/issues", "POST", request)

    # Verify successful creation
    assert response.status_code == 201
    assert 'id' in response.content
    assert response.content['title'] == 'Test Issue'
    assert response.content['description'] == 'This is a test issue'
    assert response.content['status'] == 'open'
    assert response.content['created_by'] == user['id']


@pytest.mark.integration
async def test_create_issue_unauthenticated(mock_app):
    """Test issue creation without authentication"""
    request = MockRequest()
    request.method = "POST"
    request.url = "/api/issues"
    request.headers = {}  # No authentication
    request.body = {
        'title': 'Test Issue',
        'description': 'This is a test issue'
    }

    response = await mock_app.call_route("/api/issues", "POST", request)

    # Should fail without authentication
    assert response.status_code == 401
    assert 'error' in response.content


@pytest.mark.integration
async def test_create_issue_invalid_data(mock_app, mock_services):
    """Test issue creation with invalid data"""
    # Create user and session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Create issue with missing title
    request = MockRequest()
    request.method = "POST"
    request.url = "/api/issues"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }
    request.body = {
        'description': 'Issue without title'
    }

    response = await mock_app.call_route("/api/issues", "POST", request)

    # Should fail validation
    assert response.status_code == 400


# TEST-BE-INT-005: Issue Retrieval and Filtering (STS-TC-INT-005)
@pytest.mark.integration
async def test_get_issues_authenticated(mock_app, mock_services, mock_db):
    """Test retrieving issues list"""
    # Create user and session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Create some issues
    mock_db.add('issues', {
        'title': 'Issue 1',
        'description': 'First issue',
        'status': 'open',
        'created_by': user['id']
    })

    mock_db.add('issues', {
        'title': 'Issue 2',
        'description': 'Second issue',
        'status': 'in_progress',
        'created_by': user['id']
    })

    # Get issues
    request = MockRequest()
    request.method = "GET"
    request.url = "/api/issues"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }
    request.query_params = {}

    response = await mock_app.call_route("/api/issues", "GET", request)

    # Verify successful retrieval
    assert response.status_code == 200
    assert 'issues' in response.content
    assert 'count' in response.content
    assert len(response.content['issues']) == 2
    assert response.content['count'] == 2


@pytest.mark.integration
async def test_filter_issues_by_status(mock_app, mock_services, mock_db):
    """Test filtering issues by status"""
    # Create user and session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Create issues with different statuses
    mock_db.add('issues', {
        'title': 'Open Issue',
        'description': 'Open',
        'status': 'open',
        'created_by': user['id']
    })

    mock_db.add('issues', {
        'title': 'In Progress Issue',
        'description': 'In Progress',
        'status': 'in_progress',
        'created_by': user['id']
    })

    # Filter by status
    request = MockRequest()
    request.method = "GET"
    request.url = "/api/issues"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }
    request.query_params = {'status': 'open'}

    response = await mock_app.call_route("/api/issues", "GET", request)

    # Verify filtering works
    assert response.status_code == 200
    assert len(response.content['issues']) == 1
    assert response.content['issues'][0]['status'] == 'open'


@pytest.mark.integration
async def test_search_issues(mock_app, mock_services, mock_db):
    """Test searching issues"""
    # Create user and session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Create issues
    mock_db.add('issues', {
        'title': 'Bug in login',
        'description': 'Login fails',
        'status': 'open',
        'created_by': user['id']
    })

    mock_db.add('issues', {
        'title': 'Feature request',
        'description': 'Add new feature',
        'status': 'open',
        'created_by': user['id']
    })

    # Search for 'login'
    request = MockRequest()
    request.method = "GET"
    request.url = "/api/issues"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }
    request.query_params = {'search': 'login'}

    response = await mock_app.call_route("/api/issues", "GET", request)

    # Verify search works
    assert response.status_code == 200
    assert len(response.content['issues']) == 1
    assert 'login' in response.content['issues'][0]['title'].lower()


# TEST-BE-INT-006: Issue Update with Authorization (STS-TC-INT-006)
@pytest.mark.integration
async def test_update_issue_as_author(mock_app, mock_services, mock_db):
    """Test updating issue as the author"""
    # Create user and session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Create issue
    issue = mock_db.add('issues', {
        'title': 'Original Title',
        'description': 'Original description',
        'status': 'open',
        'created_by': user['id']
    })

    # Update issue
    request = MockRequest()
    request.method = "PUT"
    request.url = f"/api/issues/{issue['id']}"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }
    request.path_params = {'issue_id': issue['id']}
    request.body = {
        'title': 'Updated Title',
        'status': 'in_progress'
    }

    response = await mock_app.call_route(f"/api/issues/{issue['id']}", "PUT", request)

    # Verify successful update
    assert response.status_code == 200
    assert response.content['title'] == 'Updated Title'
    assert response.content['status'] == 'in_progress'


@pytest.mark.integration
async def test_update_issue_invalid_status_transition(mock_app, mock_services, mock_db):
    """Test updating issue with invalid status transition"""
    # Create user and session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Create issue
    issue = mock_db.add('issues', {
        'title': 'Test Issue',
        'description': 'Test',
        'status': 'open',
        'created_by': user['id']
    })

    # Try invalid transition (open -> resolved, skipping in_progress)
    request = MockRequest()
    request.method = "PUT"
    request.url = f"/api/issues/{issue['id']}"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }
    request.path_params = {'issue_id': issue['id']}
    request.body = {
        'status': 'resolved'  # Invalid transition
    }

    response = await mock_app.call_route(f"/api/issues/{issue['id']}", "PUT", request)

    # Should fail with invalid transition
    assert response.status_code == 400
    assert 'error' in response.content


@pytest.mark.integration
async def test_update_issue_unauthorized(mock_app, mock_services, mock_db):
    """Test updating issue without authorization"""
    # Create two users
    author = mock_services['user'].create_user('author', 'Pass1234')
    other_user = mock_services['user'].create_user('other', 'Pass1234')
    other_session = mock_services['auth'].create_session(other_user['id'])

    # Create issue as author
    issue = mock_db.add('issues', {
        'title': 'Test Issue',
        'description': 'Test',
        'status': 'open',
        'created_by': author['id']
    })

    # Try to update as other user
    request = MockRequest()
    request.method = "PUT"
    request.url = f"/api/issues/{issue['id']}"
    request.headers = {
        'Authorization': f'Bearer {other_session["token"]}'
    }
    request.path_params = {'issue_id': issue['id']}
    request.body = {
        'title': 'Hacked Title'
    }

    response = await mock_app.call_route(f"/api/issues/{issue['id']}", "PUT", request)

    # Should fail with permission denied
    assert response.status_code == 403
    assert 'error' in response.content


# TEST-BE-INT-007: Issue Deletion with Authorization (STS-TC-INT-007)
@pytest.mark.integration
async def test_delete_issue_as_author(mock_app, mock_services, mock_db):
    """Test deleting issue as the author"""
    # Create user and session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Create issue
    issue = mock_db.add('issues', {
        'title': 'Test Issue',
        'description': 'Test',
        'status': 'open',
        'created_by': user['id']
    })

    # Delete issue
    request = MockRequest()
    request.method = "DELETE"
    request.url = f"/api/issues/{issue['id']}"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }
    request.path_params = {'issue_id': issue['id']}

    response = await mock_app.call_route(f"/api/issues/{issue['id']}", "DELETE", request)

    # Verify successful deletion
    assert response.status_code == 200
    assert 'message' in response.content

    # Verify issue is deleted
    deleted_issue = mock_db.get('issues', issue['id'])
    assert deleted_issue is None


@pytest.mark.integration
async def test_delete_issue_unauthorized(mock_app, mock_services, mock_db):
    """Test deleting issue without authorization"""
    # Create two users
    author = mock_services['user'].create_user('author', 'Pass1234')
    other_user = mock_services['user'].create_user('other', 'Pass1234')
    other_session = mock_services['auth'].create_session(other_user['id'])

    # Create issue as author
    issue = mock_db.add('issues', {
        'title': 'Test Issue',
        'description': 'Test',
        'status': 'open',
        'created_by': author['id']
    })

    # Try to delete as other user
    request = MockRequest()
    request.method = "DELETE"
    request.url = f"/api/issues/{issue['id']}"
    request.headers = {
        'Authorization': f'Bearer {other_session["token"]}'
    }
    request.path_params = {'issue_id': issue['id']}

    response = await mock_app.call_route(f"/api/issues/{issue['id']}", "DELETE", request)

    # Should fail with permission denied
    assert response.status_code == 403
    assert 'error' in response.content

    # Verify issue still exists
    existing_issue = mock_db.get('issues', issue['id'])
    assert existing_issue is not None


@pytest.mark.integration
async def test_delete_nonexistent_issue(mock_app, mock_services):
    """Test deleting non-existent issue"""
    # Create user and session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Try to delete non-existent issue
    request = MockRequest()
    request.method = "DELETE"
    request.url = "/api/issues/9999"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }
    request.path_params = {'issue_id': 9999}

    response = await mock_app.call_route("/api/issues/9999", "DELETE", request)

    # Should fail with not found
    assert response.status_code == 404
    assert 'error' in response.content