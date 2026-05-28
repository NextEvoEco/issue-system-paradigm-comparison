"""
Integration Tests for Comments API Endpoints
Trace IDs: TEST-BE-INT-008

Corresponds to STS-TC-INT-008
"""

import pytest
from tests.backend.mocks.middleware import MockRequest


# TEST-BE-INT-008: Comment Creation and Retrieval (STS-TC-INT-008)
@pytest.mark.integration
async def test_create_comment_authenticated(mock_app, mock_services, mock_db):
    """Test creating comment on issue"""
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

    # Create comment
    request = MockRequest()
    request.method = "POST"
    request.url = f"/api/issues/{issue['id']}/comments"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }
    request.path_params = {'issue_id': issue['id']}
    request.body = {
        'content': 'This is a test comment'
    }

    response = await mock_app.call_route(f"/api/issues/{issue['id']}/comments", "POST", request)

    # Verify successful creation
    assert response.status_code == 201
    assert 'id' in response.content
    assert response.content['content'] == 'This is a test comment'
    assert response.content['issue_id'] == issue['id']
    assert response.content['created_by'] == user['id']


@pytest.mark.integration
async def test_get_comments_for_issue(mock_app, mock_services, mock_db):
    """Test retrieving comments for an issue"""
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

    # Create comments
    mock_db.add('issue_comments', {
        'issue_id': issue['id'],
        'content': 'First comment',
        'created_by': user['id']
    })

    mock_db.add('issue_comments', {
        'issue_id': issue['id'],
        'content': 'Second comment',
        'created_by': user['id']
    })

    # Get comments
    request = MockRequest()
    request.method = "GET"
    request.url = f"/api/issues/{issue['id']}/comments"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }
    request.path_params = {'issue_id': issue['id']}

    response = await mock_app.call_route(f"/api/issues/{issue['id']}/comments", "GET", request)

    # Verify successful retrieval
    assert response.status_code == 200
    assert 'comments' in response.content
    assert 'count' in response.content
    assert len(response.content['comments']) == 2
    assert response.content['count'] == 2


@pytest.mark.integration
async def test_update_comment_as_author(mock_app, mock_services, mock_db):
    """Test updating comment as author"""
    # Create user and session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Create issue and comment
    issue = mock_db.add('issues', {
        'title': 'Test Issue',
        'description': 'Test',
        'status': 'open',
        'created_by': user['id']
    })

    comment = mock_db.add('issue_comments', {
        'issue_id': issue['id'],
        'content': 'Original comment',
        'created_by': user['id']
    })

    # Update comment
    request = MockRequest()
    request.method = "PUT"
    request.url = f"/api/comments/{comment['id']}"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }
    request.path_params = {'comment_id': comment['id']}
    request.body = {
        'content': 'Updated comment'
    }

    response = await mock_app.call_route(f"/api/comments/{comment['id']}", "PUT", request)

    # Verify successful update
    assert response.status_code == 200
    assert response.content['content'] == 'Updated comment'


@pytest.mark.integration
async def test_update_comment_unauthorized(mock_app, mock_services, mock_db):
    """Test updating comment without authorization"""
    # Create two users
    author = mock_services['user'].create_user('author', 'Pass1234')
    other_user = mock_services['user'].create_user('other', 'Pass1234')
    other_session = mock_services['auth'].create_session(other_user['id'])

    # Create issue and comment
    issue = mock_db.add('issues', {
        'title': 'Test Issue',
        'description': 'Test',
        'status': 'open',
        'created_by': author['id']
    })

    comment = mock_db.add('issue_comments', {
        'issue_id': issue['id'],
        'content': 'Original comment',
        'created_by': author['id']
    })

    # Try to update as other user
    request = MockRequest()
    request.method = "PUT"
    request.url = f"/api/comments/{comment['id']}"
    request.headers = {
        'Authorization': f'Bearer {other_session["token"]}'
    }
    request.path_params = {'comment_id': comment['id']}
    request.body = {
        'content': 'Hacked comment'
    }

    response = await mock_app.call_route(f"/api/comments/{comment['id']}", "PUT", request)

    # Should fail with permission denied
    assert response.status_code == 403
    assert 'error' in response.content


@pytest.mark.integration
async def test_delete_comment_as_author(mock_app, mock_services, mock_db):
    """Test deleting comment as author"""
    # Create user and session
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])

    # Create issue and comment
    issue = mock_db.add('issues', {
        'title': 'Test Issue',
        'description': 'Test',
        'status': 'open',
        'created_by': user['id']
    })

    comment = mock_db.add('issue_comments', {
        'issue_id': issue['id'],
        'content': 'Comment to delete',
        'created_by': user['id']
    })

    # Delete comment
    request = MockRequest()
    request.method = "DELETE"
    request.url = f"/api/comments/{comment['id']}"
    request.headers = {
        'Authorization': f'Bearer {session["token"]}'
    }
    request.path_params = {'comment_id': comment['id']}

    response = await mock_app.call_route(f"/api/comments/{comment['id']}", "DELETE", request)

    # Verify successful deletion
    assert response.status_code == 200
    assert 'message' in response.content

    # Verify comment is deleted
    deleted_comment = mock_db.get('issue_comments', comment['id'])
    assert deleted_comment is None


@pytest.mark.integration
async def test_create_comment_unauthenticated(mock_app):
    """Test creating comment without authentication"""
    request = MockRequest()
    request.method = "POST"
    request.url = "/api/issues/1/comments"
    request.headers = {}  # No authentication
    request.path_params = {'issue_id': 1}
    request.body = {
        'content': 'Test comment'
    }

    response = await mock_app.call_route("/api/issues/1/comments", "POST", request)

    # Should fail without authentication
    assert response.status_code == 401
    assert 'error' in response.content


@pytest.mark.integration
async def test_get_comments_unauthenticated(mock_app):
    """Test retrieving comments without authentication"""
    request = MockRequest()
    request.method = "GET"
    request.url = "/api/issues/1/comments"
    request.headers = {}  # No authentication
    request.path_params = {'issue_id': 1}

    response = await mock_app.call_route("/api/issues/1/comments", "GET", request)

    # Should fail without authentication
    assert response.status_code == 401
    assert 'error' in response.content