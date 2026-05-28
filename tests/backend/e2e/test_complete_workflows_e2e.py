"""
End-to-End Tests for Complete User Workflows
Trace IDs: TEST-BE-E2E-001, TEST-BE-E2E-002, TEST-BE-E2E-003

Corresponds to STS-TC-E2E-001, STS-TC-E2E-002, STS-TC-E2E-003
"""

import pytest
from tests.backend.mocks.middleware import MockRequest


# TEST-BE-E2E-001: User Registration and Login Workflow (STS-TC-E2E-001)
@pytest.mark.e2e
async def test_complete_registration_login_workflow(mock_app):
    """Test complete user registration and login workflow"""

    # Step 1: Register new user
    register_request = MockRequest()
    register_request.method = "POST"
    register_request.url = "/api/auth/register"
    register_request.body = {
        'username': 'newuser',
        'password': 'SecurePass123',
        'email': 'newuser@example.com'
    }

    register_response = await mock_app.call_route("/api/auth/register", "POST", register_request)
    assert register_response.status_code == 201
    user_id = register_response.content['id']

    # Step 2: Login with credentials
    login_request = MockRequest()
    login_request.method = "POST"
    login_request.url = "/api/auth/login"
    login_request.body = {
        'username': 'newuser',
        'password': 'SecurePass123'
    }

    # Mock password verification
    from tests.backend.mocks.services import MockAuthService
    original_hash = MockAuthService.hash_password

    def mock_hash(self, password):
        return 'hashed_' + password

    MockAuthService.hash_password = mock_hash

    login_response = await mock_app.call_route("/api/auth/login", "POST", login_request)

    MockAuthService.hash_password = original_hash

    assert login_response.status_code == 200
    assert 'token' in login_response.content
    token = login_response.content['token']

    # Step 3: Validate session
    validate_request = MockRequest()
    validate_request.method = "GET"
    validate_request.url = "/api/auth/validate"
    validate_request.headers = {
        'Authorization': f'Bearer {token}'
    }

    validate_response = await mock_app.call_route("/api/auth/validate", "GET", validate_request)

    assert validate_response.status_code == 200
    assert validate_response.content['valid'] == True
    assert validate_response.content['user']['username'] == 'newuser'

    # Step 4: Logout
    logout_request = MockRequest()
    logout_request.method = "POST"
    logout_request.url = "/api/auth/logout"
    logout_request.headers = {
        'Authorization': f'Bearer {token}'
    }

    logout_response = await mock_app.call_route("/api/auth/logout", "POST", logout_request)

    assert logout_response.status_code == 200
    assert 'message' in logout_response.content

    # Step 5: Verify session is destroyed
    validate_again_request = MockRequest()
    validate_again_request.method = "GET"
    validate_again_request.url = "/api/auth/validate"
    validate_again_request.headers = {
        'Authorization': f'Bearer {token}'
    }

    validate_again_response = await mock_app.call_route("/api/auth/validate", "GET", validate_again_request)

    assert validate_again_response.status_code == 401
    assert validate_again_response.content['valid'] == False


# TEST-BE-E2E-002: Issue Creation and Management Workflow (STS-TC-E2E-002)
@pytest.mark.e2e
async def test_complete_issue_management_workflow(mock_app, mock_services):
    """Test complete issue creation and management workflow"""

    # Step 1: Login
    user = mock_services['user'].create_user('testuser', 'Pass1234')
    session = mock_services['auth'].create_session(user['id'])
    token = session['token']

    # Step 2: Create issue
    create_request = MockRequest()
    create_request.method = "POST"
    create_request.url = "/api/issues"
    create_request.headers = {
        'Authorization': f'Bearer {token}'
    }
    create_request.body = {
        'title': 'Bug in login page',
        'description': 'Login page shows error when using special characters',
        'status': 'open'
    }

    create_response = await mock_app.call_route("/api/issues", "POST", create_request)

    assert create_response.status_code == 201
    issue_id = create_response.content['id']

    # Step 3: Get issue details
    get_request = MockRequest()
    get_request.method = "GET"
    get_request.url = f"/api/issues/{issue_id}"
    get_request.headers = {
        'Authorization': f'Bearer {token}'
    }
    get_request.path_params = {'issue_id': issue_id}

    get_response = await mock_app.call_route(f"/api/issues/{issue_id}", "GET", get_request)

    assert get_response.status_code == 200
    assert get_response.content['issue']['title'] == 'Bug in login page'

    # Step 4: Update issue status
    update_request = MockRequest()
    update_request.method = "PUT"
    update_request.url = f"/api/issues/{issue_id}"
    update_request.headers = {
        'Authorization': f'Bearer {token}'
    }
    update_request.path_params = {'issue_id': issue_id}
    update_request.body = {
        'status': 'in_progress'
    }

    update_response = await mock_app.call_route(f"/api/issues/{issue_id}", "PUT", update_request)

    assert update_response.status_code == 200
    assert update_response.content['status'] == 'in_progress'

    # Step 5: Add comment to issue
    comment_request = MockRequest()
    comment_request.method = "POST"
    comment_request.url = f"/api/issues/{issue_id}/comments"
    comment_request.headers = {
        'Authorization': f'Bearer {token}'
    }
    comment_request.path_params = {'issue_id': issue_id}
    comment_request.body = {
        'content': 'Working on fixing this bug'
    }

    comment_response = await mock_app.call_route(f"/api/issues/{issue_id}/comments", "POST", comment_request)

    assert comment_response.status_code == 201
    assert comment_response.content['content'] == 'Working on fixing this bug'

    # Step 6: Resolve issue
    resolve_request = MockRequest()
    resolve_request.method = "PUT"
    resolve_request.url = f"/api/issues/{issue_id}"
    resolve_request.headers = {
        'Authorization': f'Bearer {token}'
    }
    resolve_request.path_params = {'issue_id': issue_id}
    resolve_request.body = {
        'status': 'resolved'
    }

    resolve_response = await mock_app.call_route(f"/api/issues/{issue_id}", "PUT", resolve_request)

    assert resolve_response.status_code == 200
    assert resolve_response.content['status'] == 'resolved'

    # Step 7: Close issue
    close_request = MockRequest()
    close_request.method = "PUT"
    close_request.url = f"/api/issues/{issue_id}"
    close_request.headers = {
        'Authorization': f'Bearer {token}'
    }
    close_request.path_params = {'issue_id': issue_id}
    close_request.body = {
        'status': 'closed'
    }

    close_response = await mock_app.call_route(f"/api/issues/{issue_id}", "PUT", close_request)

    assert close_response.status_code == 200
    assert close_response.content['status'] == 'closed'


# TEST-BE-E2E-003: Comment System Workflow (STS-TC-E2E-003)
@pytest.mark.e2e
async def test_complete_comment_system_workflow(mock_app, mock_services):
    """Test complete comment system workflow"""

    # Step 1: Setup - Create users and issue
    author = mock_services['user'].create_user('author', 'Pass1234')
    commenter = mock_services['user'].create_user('commenter', 'Pass1234')

    author_session = mock_services['auth'].create_session(author['id'])
    commenter_session = mock_services['auth'].create_session(commenter['id'])

    issue = mock_services['services']['issue'].db.add('issues', {
        'title': 'Feature Request',
        'description': 'Add dark mode support',
        'status': 'open',
        'created_by': author['id']
    })

    issue_id = issue['id']

    # Step 2: Author creates first comment
    first_comment_request = MockRequest()
    first_comment_request.method = "POST"
    first_comment_request.url = f"/api/issues/{issue_id}/comments"
    first_comment_request.headers = {
        'Authorization': f'Bearer {author_session["token"]}'
    }
    first_comment_request.path_params = {'issue_id': issue_id}
    first_comment_request.body = {
        'content': 'I will work on this feature'
    }

    first_comment_response = await mock_app.call_route(
        f"/api/issues/{issue_id}/comments", "POST", first_comment_request
    )

    assert first_comment_response.status_code == 201
    first_comment_id = first_comment_response.content['id']

    # Step 3: Other user adds comment
    second_comment_request = MockRequest()
    second_comment_request.method = "POST"
    second_comment_request.url = f"/api/issues/{issue_id}/comments"
    second_comment_request.headers = {
        'Authorization': f'Bearer {commenter_session["token"]}'
    }
    second_comment_request.path_params = {'issue_id': issue_id}
    second_comment_request.body = {
        'content': 'Looking forward to this feature!'
    }

    second_comment_response = await mock_app.call_route(
        f"/api/issues/{issue_id}/comments", "POST", second_comment_request
    )

    assert second_comment_response.status_code == 201
    second_comment_id = second_comment_response.content['id']

    # Step 4: Author updates their comment
    update_comment_request = MockRequest()
    update_comment_request.method = "PUT"
    update_comment_request.url = f"/api/comments/{first_comment_id}"
    update_comment_request.headers = {
        'Authorization': f'Bearer {author_session["token"]}'
    }
    update_comment_request.path_params = {'comment_id': first_comment_id}
    update_comment_request.body = {
        'content': 'I will start working on this feature next week'
    }

    update_comment_response = await mock_app.call_route(
        f"/api/comments/{first_comment_id}", "PUT", update_comment_request
    )

    assert update_comment_response.status_code == 200
    assert update_comment_response.content['content'] == 'I will start working on this feature next week'

    # Step 5: Other user tries to edit author's comment (should fail)
    unauthorized_edit_request = MockRequest()
    unauthorized_edit_request.method = "PUT"
    unauthorized_edit_request.url = f"/api/comments/{first_comment_id}"
    unauthorized_edit_request.headers = {
        'Authorization': f'Bearer {commenter_session["token"]}'
    }
    unauthorized_edit_request.path_params = {'comment_id': first_comment_id}
    unauthorized_edit_request.body = {
        'content': 'Unauthorized edit'
    }

    unauthorized_edit_response = await mock_app.call_route(
        f"/api/comments/{first_comment_id}", "PUT", unauthorized_edit_request
    )

    assert unauthorized_edit_response.status_code == 403

    # Step 6: Get all comments for issue
    get_comments_request = MockRequest()
    get_comments_request.method = "GET"
    get_comments_request.url = f"/api/issues/{issue_id}/comments"
    get_comments_request.headers = {
        'Authorization': f'Bearer {author_session["token"]}'
    }
    get_comments_request.path_params = {'issue_id': issue_id}

    get_comments_response = await mock_app.call_route(
        f"/api/issues/{issue_id}/comments", "GET", get_comments_request
    )

    assert get_comments_response.status_code == 200
    assert len(get_comments_response.content['comments']) == 2

    # Step 7: Author deletes their comment
    delete_comment_request = MockRequest()
    delete_comment_request.method = "DELETE"
    delete_comment_request.url = f"/api/comments/{first_comment_id}"
    delete_comment_request.headers = {
        'Authorization': f'Bearer {author_session["token"]}'
    }
    delete_comment_request.path_params = {'comment_id': first_comment_id}

    delete_comment_response = await mock_app.call_route(
        f"/api/comments/{first_comment_id}", "DELETE", delete_comment_request
    )

    assert delete_comment_response.status_code == 200

    # Step 8: Verify only one comment remains
    final_comments_request = MockRequest()
    final_comments_request.method = "GET"
    final_comments_request.url = f"/api/issues/{issue_id}/comments"
    final_comments_request.headers = {
        'Authorization': f'Bearer {author_session["token"]}'
    }
    final_comments_request.path_params = {'issue_id': issue_id}

    final_comments_response = await mock_app.call_route(
        f"/api/issues/{issue_id}/comments", "GET", final_comments_request
    )

    assert final_comments_response.status_code == 200
    assert len(final_comments_response.content['comments']) == 1
    assert final_comments_response.content['comments'][0]['id'] == second_comment_id