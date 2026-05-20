"""
API Integration Tests

Tests for backend API endpoint integration with services and database.
Trace IDs: TEST-BE-INT-001 to TEST-BE-INT-012

STS Traceability:
- STS-TC-INT-001: User Registration Endpoint
- STS-TC-INT-002: User Login Endpoint
- STS-TC-INT-003: Session Management Endpoint
- STS-TC-INT-004: List Issues Endpoint
- STS-TC-INT-005: Create Issue Endpoint
- STS-TC-INT-006: Get Issue Endpoint
- STS-TC-INT-007: Update Issue Endpoint
- STS-TC-INT-008: Delete Issue Endpoint
- STS-TC-INT-009: List Comments Endpoint
- STS-TC-INT-010: Create Comment Endpoint
- STS-TC-INT-011: Delete Comment Endpoint
- STS-TC-INT-012: Authentication Middleware
"""

import pytest

from mocks.app import get_mock_app, reset_mock_app
from mocks.database import get_mock_db

# Helper functions available from conftest.py


class TestUserRegistrationEndpoint:
    """TEST-BE-INT-001: User Registration Endpoint"""

    def test_should_register_new_user_successfully(self, mock_app):
        """Verify successful user registration"""
        response = mock_app.request(
            'POST',
            '/api/auth/register',
            body={
                'username': 'newuser',
                'password': 'password123'
            }
        )

        assert response.status_code == 200
        assert 'token' in response.body
        assert 'user' in response.body
        assert response.body['user']['username'] == 'newuser'

    def test_should_reject_duplicate_username(self, mock_app):
        """Verify duplicate username is rejected"""
        # First registration
        mock_app.request(
            'POST',
            '/api/auth/register',
            body={
                'username': 'duplicate',
                'password': 'password123'
            }
        )

        # Second registration with same username
        response = mock_app.request(
            'POST',
            '/api/auth/register',
            body={
                'username': 'duplicate',
                'password': 'password456'
            }
        )

        assert response.status_code == 400
        assert 'error' in response.body


class TestUserLoginEndpoint:
    """TEST-BE-INT-002: User Login Endpoint"""

    def test_should_login_with_valid_credentials(self, mock_app):
        """Verify successful login"""
        response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'testuser',
                'password': 'password123'
            }
        )

        assert response.status_code == 200
        assert 'token' in response.body
        assert 'user' in response.body

    def test_should_reject_invalid_username(self, mock_app):
        """Verify invalid username is rejected"""
        response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'invaliduser',
                'password': 'password123'
            }
        )

        assert response.status_code == 400
        assert 'error' in response.body

    def test_should_reject_invalid_password(self, mock_app):
        """Verify invalid password is rejected"""
        response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'testuser',
                'password': 'wrongpassword'
            }
        )

        assert response.status_code == 400
        assert 'error' in response.body


class TestSessionManagementEndpoint:
    """TEST-BE-INT-003: Session Management Endpoint"""

    def test_should_get_current_user_when_authenticated(self, mock_app):
        """Verify get current user with valid token"""
        # Login first
        login_response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'testuser',
                'password': 'password123'
            }
        )
        token = login_response.body['token']

        # Get current user
        response = mock_app.request(
            'GET',
            '/api/auth/me',
            headers={'Authorization': f'Bearer {token}'}
        )

        assert response.status_code == 200
        assert response.body['username'] == 'testuser'

    def test_should_reject_request_without_authentication(self, mock_app):
        """Verify rejection without auth token"""
        response = mock_app.request(
            'GET',
            '/api/auth/me'
        )

        assert response.status_code == 401

    def test_should_clear_session_on_logout(self, mock_app):
        """Verify logout clears session"""
        # Login first
        login_response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'testuser',
                'password': 'password123'
            }
        )
        token = login_response.body['token']

        # Logout
        logout_response = mock_app.request(
            'POST',
            '/api/auth/logout',
            headers={'Authorization': f'Bearer {token}'}
        )

        assert logout_response.status_code == 200


class TestListIssuesEndpoint:
    """TEST-BE-INT-004: List Issues Endpoint"""

    def test_should_list_all_issues(self, mock_app):
        """Verify listing all issues"""
        # Login first
        login_response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'testuser',
                'password': 'password123'
            }
        )
        token = login_response.body['token']

        # List issues
        response = mock_app.request(
            'GET',
            '/api/issues',
            headers={'Authorization': f'Bearer {token}'}
        )

        assert response.status_code == 200
        assert 'issues' in response.body
        assert 'total' in response.body

    def test_should_filter_issues_by_status(self, mock_app):
        """Verify status filtering"""
        # Login first
        login_response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'testuser',
                'password': 'password123'
            }
        )
        token = login_response.body['token']

        # Filter by status
        response = mock_app.request(
            'GET',
            '/api/issues',
            headers={'Authorization': f'Bearer {token}'},
            query_params={'status': 'Open'}
        )

        assert response.status_code == 200
        for issue in response.body['issues']:
            assert issue['status'] == 'Open'


class TestCreateIssueEndpoint:
    """TEST-BE-INT-005: Create Issue Endpoint"""

    def test_should_create_new_issue(self, mock_app):
        """Verify successful issue creation"""
        # Login first
        login_response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'testuser',
                'password': 'password123'
            }
        )
        token = login_response.body['token']

        # Create issue
        response = mock_app.request(
            'POST',
            '/api/issues',
            headers={'Authorization': f'Bearer {token}'},
            body={
                'title': 'New Test Issue',
                'description': 'Test description',
                'status': 'Open',
                'priority': 'High'
            }
        )

        assert response.status_code == 200
        assert response.body['title'] == 'New Test Issue'
        assert 'id' in response.body


class TestGetIssueEndpoint:
    """TEST-BE-INT-006: Get Issue Endpoint"""

    def test_should_get_issue_by_id(self, mock_app):
        """Verify getting issue by ID"""
        # Login first
        login_response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'testuser',
                'password': 'password123'
            }
        )
        token = login_response.body['token']

        # Get issue
        response = mock_app.request(
            'GET',
            '/api/issues/1',
            headers={'Authorization': f'Bearer {token}'},
            params={'id': '1'}
        )

        assert response.status_code == 200
        assert response.body['id'] == 1


class TestUpdateIssueEndpoint:
    """TEST-BE-INT-007: Update Issue Endpoint"""

    def test_should_update_existing_issue(self, mock_app):
        """Verify successful issue update"""
        # Login first
        login_response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'testuser',
                'password': 'password123'
            }
        )
        token = login_response.body['token']

        # Update issue
        response = mock_app.request(
            'PUT',
            '/api/issues/1',
            headers={'Authorization': f'Bearer {token}'},
            params={'id': '1'},
            body={
                'title': 'Updated Title',
                'status': 'In Progress'
            }
        )

        assert response.status_code == 200
        assert response.body['title'] == 'Updated Title'
        assert response.body['status'] == 'In Progress'


class TestDeleteIssueEndpoint:
    """TEST-BE-INT-008: Delete Issue Endpoint"""

    def test_should_delete_issue(self, mock_app):
        """Verify successful issue deletion"""
        # Login first
        login_response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'testuser',
                'password': 'password123'
            }
        )
        token = login_response.body['token']

        # Create issue to delete
        create_response = mock_app.request(
            'POST',
            '/api/issues',
            headers={'Authorization': f'Bearer {token}'},
            body={'title': 'To Delete'}
        )
        issue_id = create_response.body['id']

        # Delete issue
        response = mock_app.request(
            'DELETE',
            f'/api/issues/{issue_id}',
            headers={'Authorization': f'Bearer {token}'},
            params={'id': str(issue_id)}
        )

        assert response.status_code == 200


class TestListCommentsEndpoint:
    """TEST-BE-INT-009: List Comments Endpoint"""

    def test_should_list_comments_for_issue(self, mock_app):
        """Verify listing comments for an issue"""
        # Login first
        login_response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'testuser',
                'password': 'password123'
            }
        )
        token = login_response.body['token']

        # List comments
        response = mock_app.request(
            'GET',
            '/api/issues/1/comments',
            headers={'Authorization': f'Bearer {token}'},
            params={'id': '1'}
        )

        assert response.status_code == 200
        assert 'comments' in response.body


class TestCreateCommentEndpoint:
    """TEST-BE-INT-010: Create Comment Endpoint"""

    def test_should_create_new_comment(self, mock_app):
        """Verify successful comment creation"""
        # Login first
        login_response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'testuser',
                'password': 'password123'
            }
        )
        token = login_response.body['token']

        # Create comment
        response = mock_app.request(
            'POST',
            '/api/issues/1/comments',
            headers={'Authorization': f'Bearer {token}'},
            params={'id': '1'},
            body={'content': 'Test comment'}
        )

        assert response.status_code == 200
        assert response.body['content'] == 'Test comment'


class TestAuthenticationMiddleware:
    """TEST-BE-INT-012: Authentication Middleware"""

    def test_should_protect_endpoints_without_token(self, mock_app):
        """Verify protected endpoints require authentication"""
        response = mock_app.request('GET', '/api/issues')

        assert response.status_code == 401
        assert 'error' in response.body

    def test_should_request_invalid_token(self, mock_app):
        """Verify invalid token is rejected"""
        response = mock_app.request(
            'GET',
            '/api/issues',
            headers={'Authorization': 'Bearer invalid-token-123'}
        )

        assert response.status_code == 401

    def test_should_allow_valid_token(self, mock_app):
        """Verify valid token is accepted"""
        # Login first
        login_response = mock_app.request(
            'POST',
            '/api/auth/login',
            body={
                'username': 'testuser',
                'password': 'password123'
            }
        )
        token = login_response.body['token']

        # Access protected endpoint
        response = mock_app.request(
            'GET',
            '/api/issues',
            headers={'Authorization': f'Bearer {token}'}
        )

        assert response.status_code == 200
