"""
Mock FastAPI Application for Backend Tests

This module provides a mock FastAPI application with routes
to ensure tests can run without requiring actual server setup.
"""

from typing import Optional, Dict, Any, List
from dataclasses import dataclass
from unittest.mock import Mock, MagicMock

from .database import get_mock_db, MockDatabase, User, Issue, Comment, Session, reset_mock_db
from .services import (
    get_mock_auth_service,
    get_mock_issue_service,
    get_mock_comment_service,
    MockAuthService,
    MockIssueService,
    MockCommentService,
    reset_mock_services
)
from .middleware import (
    get_mock_auth_middleware,
    get_mock_error_handler,
    MockAuthMiddleware,
    reset_mock_middleware
)


@dataclass
class MockRequest:
    """Mock HTTP request"""
    method: str
    path: str
    headers: Dict[str, str]
    body: Optional[Dict[str, Any]] = None
    params: Dict[str, Any] = None
    query_params: Dict[str, str] = None

    def __post_init__(self):
        if self.params is None:
            self.params = {}
        if self.query_params is None:
            self.query_params = {}


@dataclass
class MockResponse:
    """Mock HTTP response"""
    status_code: int
    body: Any
    headers: Dict[str, str] = None

    def __post_init__(self):
        if self.headers is None:
            self.headers = {}


class MockRoute:
    """Mock route definition"""

    def __init__(
        self,
        path: str,
        method: str,
        handler: callable,
        protected: bool = False
    ):
        self.path = path
        self.method = method.upper()
        self.handler = handler
        self.protected = protected


class MockFastAPIApp:
    """
    Mock FastAPI application with all routes defined in SDS.
    """

    def __init__(self):
        self.db = get_mock_db()
        self.auth_service = get_mock_auth_service()
        self.issue_service = get_mock_issue_service()
        self.comment_service = get_mock_comment_service()
        self.auth_middleware = get_mock_auth_middleware()
        self.error_handler = get_mock_error_handler()

        # Link auth middleware with auth service
        self.auth_middleware.set_auth_service(self.auth_service)

        # Define routes
        self.routes: Dict[str, MockRoute] = {}
        self._setup_routes()

    def _setup_routes(self):
        """Setup all application routes"""

        # Authentication routes
        self.add_route("/api/auth/register", "POST", self.register, protected=False)
        self.add_route("/api/auth/login", "POST", self.login, protected=False)
        self.add_route("/api/auth/logout", "POST", self.logout, protected=True)
        self.add_route("/api/auth/me", "GET", self.get_current_user, protected=True)

        # Issue routes
        self.add_route("/api/issues", "GET", self.list_issues, protected=True)
        self.add_route("/api/issues", "POST", self.create_issue, protected=True)
        self.add_route("/api/issues/{id}", "GET", self.get_issue, protected=True)
        self.add_route("/api/issues/{id}", "PUT", self.update_issue, protected=True)
        self.add_route("/api/issues/{id}", "DELETE", self.delete_issue, protected=True)

        # Comment routes
        self.add_route("/api/issues/{id}/comments", "GET", self.list_comments, protected=True)
        self.add_route("/api/issues/{id}/comments", "POST", self.create_comment, protected=True)
        self.add_route("/api/comments/{id}", "DELETE", self.delete_comment, protected=True)

    def add_route(self, path: str, method: str, handler: callable, protected: bool = False):
        """Add a route to the application"""
        key = f"{method}:{path}"
        self.routes[key] = MockRoute(path, method, handler, protected)

    def get_route(self, path: str, method: str) -> Optional[MockRoute]:
        """Get a route by path and method"""
        # First try exact match
        key = f"{method.upper()}:{path}"
        if key in self.routes:
            return self.routes[key]

        # Try pattern matching for path parameters
        for route_key, route in self.routes.items():
            route_method, route_path = route_key.split(":", 1)
            if route_method != method.upper():
                continue

            # Convert route path to regex pattern
            import re
            pattern = re.sub(r'\{([^}]+)\}', r'([^/]+)', route_path)
            if re.fullmatch(pattern, path):
                return route

        return None

    def request(self, method: str, path: str, **kwargs) -> MockResponse:
        """
        Simulate an HTTP request to the application.

        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            path: Request path
            **kwargs: Additional request parameters
                - headers: Dict of request headers
                - body: Request body for POST/PUT
                - params: Path parameters
                - query_params: Query parameters

        Returns:
            MockResponse with status code and body
        """
        headers = kwargs.get('headers', {})
        body = kwargs.get('body')
        params = kwargs.get('params', {})
        query_params = kwargs.get('query_params', {})

        # Resolve path parameters
        resolved_path = path
        for key, value in params.items():
            resolved_path = resolved_path.replace(f"{{{key}}}", str(value))

        # Find route
        route = self.get_route(resolved_path, method)
        if not route:
            return MockResponse(status_code=404, body={"error": "Not found"})

        # Check authentication
        if route.protected:
            token = headers.get('Authorization', '').replace('Bearer ', '')
            if not token:
                return MockResponse(
                    status_code=401,
                    body={"error": "Authentication required"}
                )

            user = self.auth_middleware.authenticate(token)
            if not user:
                return MockResponse(
                    status_code=401,
                    body={"error": "Invalid or expired token"}
                )

        # Call handler
        try:
            result = route.handler(body=body, params=params, query_params=query_params)
            return MockResponse(status_code=200, body=result)
        except ValueError as e:
            return MockResponse(status_code=400, body={"error": str(e)})
        except PermissionError as e:
            return MockResponse(status_code=403, body={"error": str(e)})
        except Exception as e:
            return self.error_handler.handle_error(e)

    # Route handlers

    def register(self, body: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Register a new user"""
        username = body.get('username')
        password = body.get('password')

        user = self.auth_service.register(username, password)
        session = self.db.create_session(user.id)

        return {
            "token": session.token,
            "user": {
                "id": user.id,
                "username": user.username,
                "created_at": user.created_at.isoformat()
            }
        }

    def login(self, body: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Login a user"""
        username = body.get('username')
        password = body.get('password')

        user, session = self.auth_service.login(username, password)
        self.auth_middleware.set_current_user(user)

        return {
            "token": session.token,
            "user": {
                "id": user.id,
                "username": user.username,
                "created_at": user.created_at.isoformat()
            }
        }

    def logout(self, **kwargs) -> Dict[str, Any]:
        """Logout current user"""
        user = self.auth_middleware.get_current_user()
        if user:
            self.auth_service.logout(user.id)
            self.auth_middleware.set_current_user(None)
        return {"message": "Logged out successfully"}

    def get_current_user(self, **kwargs) -> Dict[str, Any]:
        """Get current authenticated user"""
        user = self.auth_middleware.get_current_user()
        if not user:
            raise ValueError("Not authenticated")

        return {
            "id": user.id,
            "username": user.username,
            "created_at": user.created_at.isoformat()
        }

    def list_issues(self, query_params: Dict[str, str], **kwargs) -> Dict[str, Any]:
        """List issues with optional filters"""
        status = query_params.get('status')
        search = query_params.get('search')

        issues = self.issue_service.list_issues(status=status, search=search)

        return {
            "issues": [
                {
                    "id": i.id,
                    "title": i.title,
                    "description": i.description,
                    "status": i.status,
                    "priority": i.priority,
                    "assignee_id": i.assignee_id,
                    "reporter_id": i.reporter_id,
                    "created_at": i.created_at.isoformat(),
                    "updated_at": i.updated_at.isoformat()
                }
                for i in issues
            ],
            "total": len(issues)
        }

    def create_issue(self, body: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Create a new issue"""
        user = self.auth_middleware.get_current_user()

        issue = self.issue_service.create_issue(
            title=body.get('title'),
            reporter_id=user.id,
            description=body.get('description'),
            status=body.get('status', 'Open'),
            priority=body.get('priority', 'Medium'),
            assignee_id=body.get('assignee_id')
        )

        return {
            "id": issue.id,
            "title": issue.title,
            "description": issue.description,
            "status": issue.status,
            "priority": issue.priority,
            "assignee_id": issue.assignee_id,
            "reporter_id": issue.reporter_id,
            "created_at": issue.created_at.isoformat(),
            "updated_at": issue.updated_at.isoformat()
        }

    def get_issue(self, params: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Get an issue by ID"""
        issue_id = int(params.get('id'))
        issue = self.issue_service.get_issue(issue_id)

        if not issue:
            raise ValueError("Issue not found")

        return {
            "id": issue.id,
            "title": issue.title,
            "description": issue.description,
            "status": issue.status,
            "priority": issue.priority,
            "assignee_id": issue.assignee_id,
            "reporter_id": issue.reporter_id,
            "created_at": issue.created_at.isoformat(),
            "updated_at": issue.updated_at.isoformat()
        }

    def update_issue(self, params: Dict[str, Any], body: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Update an issue"""
        user = self.auth_middleware.get_current_user()
        issue_id = int(params.get('id'))

        issue = self.issue_service.update_issue(
            issue_id=issue_id,
            user_id=user.id,
            **body
        )

        return {
            "id": issue.id,
            "title": issue.title,
            "description": issue.description,
            "status": issue.status,
            "priority": issue.priority,
            "assignee_id": issue.assignee_id,
            "reporter_id": issue.reporter_id,
            "created_at": issue.created_at.isoformat(),
            "updated_at": issue.updated_at.isoformat()
        }

    def delete_issue(self, params: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Delete an issue"""
        user = self.auth_middleware.get_current_user()
        issue_id = int(params.get('id'))

        self.issue_service.delete_issue(issue_id, user.id)

        return {"message": "Issue deleted successfully"}

    def list_comments(self, params: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """List comments for an issue"""
        issue_id = int(params.get('id'))
        comments = self.comment_service.list_comments(issue_id)

        return {
            "comments": [
                {
                    "id": c.id,
                    "issue_id": c.issue_id,
                    "user_id": c.user_id,
                    "content": c.content,
                    "created_at": c.created_at.isoformat()
                }
                for c in comments
            ]
        }

    def create_comment(self, params: Dict[str, Any], body: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Create a new comment"""
        user = self.auth_middleware.get_current_user()
        issue_id = int(params.get('id'))

        comment = self.comment_service.create_comment(
            issue_id=issue_id,
            user_id=user.id,
            content=body.get('content')
        )

        return {
            "id": comment.id,
            "issue_id": comment.issue_id,
            "user_id": comment.user_id,
            "content": comment.content,
            "created_at": comment.created_at.isoformat()
        }

    def delete_comment(self, params: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Delete a comment"""
        user = self.auth_middleware.get_current_user()
        comment_id = int(params.get('id'))

        self.comment_service.delete_comment(comment_id, user.id)

        return {"message": "Comment deleted successfully"}

    def reset(self):
        """Reset application state"""
        self.db.reset()
        self.auth_middleware.reset()
        self.error_handler.clear_errors()


# Global app instance
_mock_app: Optional[MockFastAPIApp] = None


def get_mock_app() -> MockFastAPIApp:
    """Get or create the global mock application"""
    global _mock_app
    if _mock_app is None:
        _mock_app = MockFastAPIApp()
    return _mock_app


def reset_mock_app():
    """Reset the mock application"""
    global _mock_app
    if _mock_app:
        _mock_app.reset()
    reset_mock_db()
    reset_mock_services()
    reset_mock_middleware()
