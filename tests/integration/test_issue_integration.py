"""
Integration Tests for Issue Management
Trace IDs: STS-TC-INT-004, STS-TC-INT-005, STS-TC-INT-006, STS-TC-INT-007
"""

import pytest
from tests.mocks.app import get_mock_app, reset_mock_app


@pytest.mark.integration
@pytest.mark.issue
class TestIssueCreationFlow:
    """STS-TC-INT-004: Issue Creation Flow Integration"""

    @pytest.mark.asyncio
    async def test_complete_issue_creation(self, mock_app):
        """Verify complete issue creation flow from API request to database persistence"""
        reset_mock_app()
        app = get_mock_app()

        # Register and login
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        token = login_response.json_data["token"]

        # Create issue
        response = await app.handle_request(
            method="POST",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            json_data={
                "title": "Test Issue",
                "description": "This is a test issue",
                "status": "Open",
                "priority": "Medium"
            }
        )

        # Verify API accepts valid issue data
        assert response.status_code == 201
        assert "id" in response.json_data
        assert response.json_data["title"] == "Test Issue"

        # Verify issue record is created in database
        issue_id = response.json_data["id"]
        issue = app.db.get_issue_by_id(issue_id)
        assert issue is not None
        assert issue["title"] == "Test Issue"

        # Verify reporter is set to authenticated user
        assert issue["reporter_id"] == login_response.json_data["user"]["id"]

    @pytest.mark.asyncio
    async def test_create_issue_without_title_fails(self, mock_app):
        """Verify creation fails with 400 status when title is missing"""
        reset_mock_app()
        app = get_mock_app()

        # Register and login
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        token = login_response.json_data["token"]

        # Attempt to create issue without title
        response = await app.handle_request(
            method="POST",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            json_data={
                "description": "This is a test issue",
                "status": "Open"
            }
        )

        # Verify creation fails
        assert response.status_code == 400
        assert "error" in response.json_data

    @pytest.mark.asyncio
    async def test_create_issue_without_authentication_fails(self, mock_app):
        """Verify unauthenticated request is rejected with 401"""
        reset_mock_app()
        app = get_mock_app()

        # Attempt to create issue without authentication
        response = await app.handle_request(
            method="POST",
            path="/api/issues",
            json_data={
                "title": "Test Issue",
                "description": "This is a test issue"
            }
        )

        # Verify request is rejected
        assert response.status_code == 401


@pytest.mark.integration
@pytest.mark.issue
class TestIssueUpdateFlow:
    """STS-TC-INT-005: Issue Update Flow Integration"""

    @pytest.mark.asyncio
    async def test_complete_issue_update(self, mock_app):
        """Verify complete issue update flow from API request to database update"""
        reset_mock_app()
        app = get_mock_app()

        # Setup: Register, login, create issue
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        token = login_response.json_data["token"]

        create_response = await app.handle_request(
            method="POST",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            json_data={"title": "Original Title", "status": "Open"}
        )

        issue_id = create_response.json_data["id"]

        # Update issue
        response = await app.handle_request(
            method="PUT",
            path="/api/issues/{id}",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"},
            json_data={"title": "Updated Title", "status": "In Progress"}
        )

        # Verify API accepts valid update data
        assert response.status_code == 200
        assert response.json_data["title"] == "Updated Title"
        assert response.json_data["status"] == "In Progress"

        # Verify issue is updated in database
        issue = app.db.get_issue_by_id(issue_id)
        assert issue["title"] == "Updated Title"
        assert issue["status"] == "In Progress"

    @pytest.mark.asyncio
    async def test_update_nonexistent_issue_fails(self, mock_app):
        """Verify update fails with 404 for non-existent issue"""
        reset_mock_app()
        app = get_mock_app()

        # Setup: Register and login
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        token = login_response.json_data["token"]

        # Attempt to update non-existent issue
        response = await app.handle_request(
            method="PUT",
            path="/api/issues/{id}",
            path_params={"id": "99999"},
            headers={"Authorization": f"Bearer {token}"},
            json_data={"title": "Updated Title"}
        )

        # Verify update fails
        assert response.status_code == 404


@pytest.mark.integration
@pytest.mark.issue
class TestIssueDeletionFlow:
    """STS-TC-INT-006: Issue Deletion Flow Integration"""

    @pytest.mark.asyncio
    async def test_complete_issue_deletion_with_cascade(self, mock_app):
        """Verify complete issue deletion including cascade deletion of comments"""
        reset_mock_app()
        app = get_mock_app()

        # Setup: Register, login, create issue, add comments
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        token = login_response.json_data["token"]

        create_response = await app.handle_request(
            method="POST",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            json_data={"title": "Test Issue"}
        )

        issue_id = create_response.json_data["id"]

        # Add comments
        await app.handle_request(
            method="POST",
            path="/api/issues/{id}/comments",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"},
            json_data={"text": "First comment"}
        )

        await app.handle_request(
            method="POST",
            path="/api/issues/{id}/comments",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"},
            json_data={"text": "Second comment"}
        )

        # Delete issue
        response = await app.handle_request(
            method="DELETE",
            path="/api/issues/{id}",
            path_params={"id": str(issue_id)},
            headers={"Authorization": f"Bearer {token}"}
        )

        # Verify issue is deleted
        assert response.status_code == 200
        assert app.db.get_issue_by_id(issue_id) is None

        # Verify all associated comments are cascade deleted
        comments = app.db.get_comments_by_issue_id(issue_id)
        assert len(comments) == 0


@pytest.mark.integration
@pytest.mark.issue
class TestIssueListRetrieval:
    """STS-TC-INT-007: Issue List Retrieval Integration"""

    @pytest.mark.asyncio
    async def test_list_issues_with_filters(self, mock_app):
        """Verify issue list retrieval with filtering and search functionality"""
        reset_mock_app()
        app = get_mock_app()

        # Setup: Register, login, create multiple issues
        await app.handle_request(
            method="POST",
            path="/api/auth/register",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        login_response = await app.handle_request(
            method="POST",
            path="/api/auth/login",
            json_data={"username": "testuser", "password": "TestPassword123!"}
        )

        token = login_response.json_data["token"]

        # Create issues with different statuses and titles
        await app.handle_request(
            method="POST",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            json_data={"title": "Bug in login", "status": "Open", "priority": "High"}
        )

        await app.handle_request(
            method="POST",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            json_data={"title": "Feature request", "status": "In Progress", "priority": "Medium"}
        )

        await app.handle_request(
            method="POST",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            json_data={"title": "Bug in API", "status": "Open", "priority": "Low"}
        )

        # Test: Get all issues
        response_all = await app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response_all.status_code == 200
        assert len(response_all.json_data["issues"]) == 3

        # Test: Filter by status
        response_status = await app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            params={"status": "Open"}
        )
        assert response_status.status_code == 200
        assert len(response_status.json_data["issues"]) == 2
        assert all(i["status"] == "Open" for i in response_status.json_data["issues"])

        # Test: Search by term
        response_search = await app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            params={"search": "bug"}
        )
        assert response_search.status_code == 200
        assert len(response_search.json_data["issues"]) == 2
        assert all("bug" in i["title"].lower() for i in response_search.json_data["issues"])

        # Test: Combined filters
        response_combined = await app.handle_request(
            method="GET",
            path="/api/issues",
            headers={"Authorization": f"Bearer {token}"},
            params={"status": "Open", "search": "bug"}
        )
        assert response_combined.status_code == 200
        assert len(response_combined.json_data["issues"]) == 2


@pytest.fixture
def mock_app():
    reset_mock_app()
    app = get_mock_app()
    yield app
    reset_mock_app()
