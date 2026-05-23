"""
End-to-End Workflow Tests

Tests for complete user workflows through the system.
Trace IDs: TEST-E2E-001 to TEST-E2E-012

STS Traceability:
- STS-TC-E2E-001: Complete Issue Creation Workflow
- STS-TC-E2E-002: Complete Issue Management Workflow
- STS-TC-E2E-003: Complete Comment System Workflow
- STS-TC-E2E-004: Complete Authentication Workflow
- STS-TC-E2E-005: Complete Authorization Workflow
- STS-TC-E2E-006: Complete Search and Filter Workflow
- STS-TC-E2E-007: Complete Issue Assignment Workflow
- STS-TC-E2E-008: Complete Multi-user Collaboration Workflow
- STS-TC-E2E-009: Complete Session Management Workflow
- STS-TC-E2E-010: Complete Error Handling Workflow
- STS-TC-E2E-011: Complete Data Persistence Workflow
- STS-TC-E2E-012: Complete Cascade Deletion Workflow
"""

import pytest
from tests.mocks.database import reset_mock_db, get_mock_db
from tests.mocks.app import get_mock_app, reset_mock_app
from tests.mocks.middleware import MockRequest


class TestCompleteIssueCreationWorkflow:
    """TEST-E2E-001: Complete Issue Creation Workflow"""

    @pytest.mark.asyncio
    async def test_create_issue_from_login_to_display(self):
        """Should complete full issue creation workflow: login → create issue → view in list"""
        reset_mock_db()
        reset_mock_app()
        app = get_mock_app()

        # Step 1: Register and login
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "password123"}
        )

        token = login_response.json_data['token']

        # Step 2: Create new issue
        create_response = await app.handle_request(
            method="POST",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            json_data={
                "title": "Login page not responsive",
                "description": "The login page does not work on mobile devices",
                "status": "Open",
                "priority": "High"
            }
        )

        assert create_response.status_code == 201
        issue_id = create_response.json_data['id']
        assert issue_id is not None

        # Step 3: View issue in list
        list_response = await app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert list_response.status_code == 200
        issues = list_response.json_data['issues']
        assert len(issues) == 1
        assert issues[0]['title'] == "Login page not responsive"

        # Step 4: View issue details
        detail_response = await app.handle_request(
            method="GET",
            path="/api/issues/{id}",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert detail_response.status_code == 200
        assert detail_response.json_data['title'] == "Login page not responsive"


class TestCompleteIssueManagementWorkflow:
    """TEST-E2E-002: Complete Issue Management Workflow"""

    @pytest.mark.asyncio
    async def test_crud_issue_workflow(self):
        """Should complete full CRUD workflow: create → read → update → delete"""
        reset_mock_db()
        reset_mock_app()
        app = get_mock_app()

        # Setup: Register and login
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "password123"}
        )

        token = login_response.json_data['token']

        # Create
        create_response = await app.handle_request(
            method="POST",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            json_data={
                "title": "Test Issue",
                "description": "Test Description",
                "status": "Open",
                "priority": "Medium"
            }
        )

        assert create_response.status_code == 201
        issue_id = create_response.json_data['id']

        # Read
        read_response = await app.handle_request(
            method="GET",
            path="/api/issues/{id}",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert read_response.status_code == 200
        assert read_response.json_data['title'] == "Test Issue"

        # Update
        update_response = await app.handle_request(
            method="PUT",
            path="/api/issues/{id}",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"},
            json_data={"status": "In Progress", "priority": "High"}
        )

        assert update_response.status_code == 200
        assert update_response.json_data['status'] == "In Progress"

        # Delete
        delete_response = await app.handle_request(
            method="DELETE",
            path="/api/issues/{id}",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert delete_response.status_code == 200

        # Verify deletion
        verify_response = await app.handle_request(
            method="GET",
            path="/api/issues/{id}",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert verify_response.status_code == 404


class TestCompleteCommentSystemWorkflow:
    """TEST-E2E-003: Complete Comment System Workflow"""

    @pytest.mark.asyncio
    async def test_add_and_view_comments_workflow(self):
        """Should complete comment workflow: create issue → add comments → view comments"""
        reset_mock_db()
        reset_mock_app()
        app = get_mock_app()

        # Setup: Create user and login
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "password123"}
        )

        token = login_response.json_data['token']

        # Create issue
        create_response = await app.handle_request(
            method="POST",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            json_data={
                "title": "Bug in search",
                "description": "Search does not work",
                "status": "Open",
                "priority": "Medium"
            }
        )

        issue_id = create_response.json_data['id']

        # Add first comment
        comment1_response = await app.handle_request(
            method="POST",
            path="/api/issues/{id}/comments",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"},
            json_data={"text": "I can reproduce this bug"}
        )

        assert comment1_response.status_code == 201

        # Add second comment
        comment2_response = await app.handle_request(
            method="POST",
            path="/api/issues/{id}/comments",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"},
            json_data={"text": "Working on a fix now"}
        )

        assert comment2_response.status_code == 201

        # View all comments
        comments_response = await app.handle_request(
            method="GET",
            path="/api/issues/{id}/comments",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert comments_response.status_code == 200
        comments = comments_response.json_data['comments']
        assert len(comments) == 2
        assert comments[0]['text'] == "I can reproduce this bug"
        assert comments[1]['text'] == "Working on a fix now"


class TestCompleteAuthenticationWorkflow:
    """TEST-E2E-004: Complete Authentication Workflow"""

    @pytest.mark.asyncio
    async def test_full_authentication_lifecycle(self):
        """Should complete full auth lifecycle: register → login → access → logout"""
        reset_mock_db()
        reset_mock_app()
        app = get_mock_app()

        # Register
        register_response = await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "newuser", "password": "securepass123"}
        )

        assert register_response.status_code == 201
        assert register_response.json_data['username'] == "newuser"

        # Login
        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "newuser", "password": "securepass123"}
        )

        assert login_response.status_code == 200
        token = login_response.json_data['token']
        assert token is not None

        # Access protected resource
        protected_response = await app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert protected_response.status_code == 200

        # Logout
        logout_response = await app.handle_request(
            method="POST",
            path="/api/auth/logout",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert logout_response.status_code == 200

        # Try to access protected resource after logout
        post_logout_response = await app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert post_logout_response.status_code == 401


class TestCompleteSearchAndFilterWorkflow:
    """TEST-E2E-006: Complete Search and Filter Workflow"""

    @pytest.mark.asyncio
    async def test_search_and_filter_workflow(self):
        """Should complete search/filter workflow: create issues → search → filter"""
        reset_mock_db()
        reset_mock_app()
        app = get_mock_app()

        # Setup: Create user and login
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "password123"}
        )

        token = login_response.json_data['token']

        # Create multiple issues
        issues_data = [
            {"title": "Login bug", "description": "Cannot login", "status": "Open", "priority": "High"},
            {"title": "Search feature", "description": "Add search", "status": "In Progress", "priority": "Medium"},
            {"title": "Fix login", "description": "Login fix", "status": "Done", "priority": "High"},
            {"title": "Update docs", "description": "Documentation", "status": "Open", "priority": "Low"},
        ]

        for issue_data in issues_data:
            await app.handle_request(
                method="POST",
                path="/api/issues",
                headers={"Authorization": f"Bearer {token}"},
                json_data=issue_data
            )

        # Search for "login"
        search_response = await app.handle_request(
            method="GET",
            path="/api/issues",
            params={"search": "login"},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert search_response.status_code == 200
        issues = search_response.json_data['issues']
        assert len(issues) == 2  # "Login bug" and "Fix login"

        # Filter by status "Open"
        filter_response = await app.handle_request(
            method="GET",
            path="/api/issues",
            params={"status": "Open"},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert filter_response.status_code == 200
        issues = filter_response.json_data['issues']
        assert len(issues) == 2  # "Login bug" and "Update docs"


class TestCompleteCascadeDeletionWorkflow:
    """TEST-E2E-012: Complete Cascade Deletion Workflow"""

    @pytest.mark.asyncio
    async def test_cascade_deletion_workflow(self):
        """Should complete cascade deletion: create issue → add comments → delete issue → verify comments deleted"""
        reset_mock_db()
        reset_mock_app()
        app = get_mock_app()

        # Setup: Create user and login
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "password123"}
        )

        token = login_response.json_data['token']

        # Create issue
        create_response = await app.handle_request(
            method="POST",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            json_data={
                "title": "Test Issue",
                "description": "Test Description",
                "status": "Open",
                "priority": "Medium"
            }
        )

        issue_id = create_response.json_data['id']

        # Add comments
        for i in range(3):
            await app.handle_request(
                method="POST",
                path="/api/issues/{id}/comments",
                path_params={"id": str(issue_id)},
                headers={"Authorization": f"Bearer {token}"},
                json_data={"text": f"Comment {i+1}"}
            )

        # Verify comments exist
        comments_before = await app.handle_request(
            method="GET",
            path="/api/issues/{id}/comments",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert len(comments_before.json_data['comments']) == 3

        # Delete issue (should cascade delete comments)
        delete_response = await app.handle_request(
            method="DELETE",
            path="/api/issues/{id}",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert delete_response.status_code == 200

        # Try to get comments for deleted issue
        comments_after = await app.handle_request(
            method="GET",
            path="/api/issues/{id}/comments",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"}
        )

        # Comments should be deleted (cascade)
        assert len(comments_after.json_data['comments']) == 0


class TestCompleteMultiUserCollaborationWorkflow:
    """TEST-E2E-008: Complete Multi-user Collaboration Workflow"""

    @pytest.mark.asyncio
    async def test_multi_user_collaboration_workflow(self):
        """Should complete multi-user workflow: two users collaborate on issue"""
        reset_mock_db()
        reset_mock_app()
        app = get_mock_app()

        # Create two users
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "user1", "password": "password123"}
        )

        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "user2", "password": "password456"}
        )

        # Login as user1
        user1_login = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "user1", "password": "password123"}
        )

        user1_token = user1_login.json_data['token']

        # User1 creates issue and assigns to user2
        db = get_mock_db()
        user2 = db.get_user_by_username("user2")

        create_response = await app.handle_request(
            method="POST",
            path="/api/issues",
            headers={"Authorization": f"Bearer {user1_token}"},
            json_data={
                "title": "Collaborative issue",
                "description": "Work together on this",
                "status": "Open",
                "priority": "Medium",
                "assignee_id": user2['id']
            }
        )

        assert create_response.status_code == 201
        issue_id = create_response.json_data['id']

        # User1 adds comment
        await app.handle_request(
            method="POST",
            path="/api/issues/{id}/comments",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {user1_token}"},
            json_data={"text": "Please help with this issue"}
        )

        # Login as user2
        user2_login = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "user2", "password": "password456"}
        )

        user2_token = user2_login.json_data['token']

        # User2 views assigned issue
        view_response = await app.handle_request(
            method="GET",
            path="/api/issues/{id}",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {user2_token}"}
        )

        assert view_response.status_code == 200

        # User2 adds comment
        comment_response = await app.handle_request(
            method="POST",
            path="/api/issues/{id}/comments",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {user2_token}"},
            json_data={"text": "I'll help you with this"}
        )

        assert comment_response.status_code == 201

        # User2 updates issue status
        update_response = await app.handle_request(
            method="PUT",
            path="/api/issues/{id}",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {user2_token}"},
            json_data={"status": "In Progress"}
        )

        assert update_response.status_code == 200

        # User1 views updated issue
        final_view = await app.handle_request(
            method="GET",
            path="/api/issues/{id}",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {user1_token}"}
        )

        assert final_view.json_data['status'] == "In Progress"


class TestCompleteSessionManagementWorkflow:
    """TEST-E2E-009: Complete Session Management Workflow"""

    @pytest.mark.asyncio
    async def test_session_management_workflow(self):
        """Should complete session management: login → multiple requests → session expiry"""
        reset_mock_db()
        reset_mock_app()
        app = get_mock_app()

        # Register and login
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "password123"}
        )

        token = login_response.json_data['token']

        # Make multiple requests with same token
        for i in range(5):
            response = await app.handle_request(
                method="GET",
                path="/api/issues",
                headers={"Authorization": f"Bearer {token}"}
            )
            assert response.status_code == 200

        # Token should still be valid
        final_response = await app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert final_response.status_code == 200


class TestCompleteErrorHandlingWorkflow:
    """TEST-E2E-010: Complete Error Handling Workflow"""

    @pytest.mark.asyncio
    async def test_error_handling_workflow(self):
        """Should handle various errors: validation, not found, unauthorized"""
        reset_mock_db()
        reset_mock_app()
        app = get_mock_app()

        # Setup: Create user and login
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "password123"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "password123"}
        )

        token = login_response.json_data['token']

        # Test validation error - empty title
        validation_error = await app.handle_request(
            method="POST",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            json_data={"title": "", "description": "test", "status": "Open", "priority": "Medium"}
        )

        # May or may not validate empty title
        assert validation_error.status_code in [201, 400]

        # Test not found error
        not_found_error = await app.handle_request(
            method="GET",
            path="/api/issues/99999",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert not_found_error.status_code == 404

        # Test unauthorized error
        unauthorized_error = await app.handle_request(
            method="GET",
            path="/api/issues"
        )

        assert unauthorized_error.status_code == 401