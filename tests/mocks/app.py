"""
Mock FastAPI Application
Provides a mock FastAPI application with routes for testing.
"""

from typing import Dict, Any, Optional, List
from tests.mocks.database import get_mock_db, MockDatabase
from tests.mocks.services import (
    MockAuthService, MockIssueService, MockCommentService
)
from tests.mocks.middleware import (
    MockRequest, MockResponse, MockAuthMiddleware,
    MockErrorHandlingMiddleware, MockCORSMiddleware
)


class MockFastAPI:
    """Mock FastAPI application for testing"""

    def __init__(self, db: Optional[MockDatabase] = None):
        """Initialize mock application with services and middleware"""
        self.db = db or get_mock_db()
        self.auth_service = MockAuthService(self.db)
        self.issue_service = MockIssueService(self.db)
        self.comment_service = MockCommentService(self.db)

        # Middleware
        self.auth_middleware = MockAuthMiddleware(self.auth_service)
        self.error_middleware = MockErrorHandlingMiddleware()
        self.cors_middleware = MockCORSMiddleware()

        # Routes storage
        self.routes = {}

        # Setup routes
        self._setup_routes()

    def _setup_routes(self):
        """Setup application routes"""
        # Auth routes
        self.routes['POST /api/auth/register'] = self._register
        self.routes['POST /api/auth/login'] = self._login
        self.routes['POST /api/auth/logout'] = self._logout

        # Issue routes
        self.routes['GET /api/issues'] = self._list_issues
        self.routes['POST /api/issues'] = self._create_issue
        self.routes['GET /api/issues/{id}'] = self._get_issue
        self.routes['PUT /api/issues/{id}'] = self._update_issue
        self.routes['DELETE /api/issues/{id}'] = self._delete_issue

        # Comment routes
        self.routes['GET /api/issues/{id}/comments'] = self._list_comments
        self.routes['POST /api/issues/{id}/comments'] = self._create_comment

    async def _register(self, request: MockRequest) -> MockResponse:
        """Handle user registration"""
        try:
            data = request.json_data
            username = data.get('username')
            password = data.get('password')

            if not username or not password:
                return MockResponse(
                    status_code=400,
                    json_data={'error': 'Username and password required', 'code': 'validation_error'}
                )

            user = self.auth_service.register_user(username, password)
            if not user:
                return MockResponse(
                    status_code=400,
                    json_data={'error': 'Username already exists', 'code': 'duplicate_user'}
                )

            # Return user data without password
            user_data = {
                'id': user['id'],
                'username': user['username'],
                'created_at': user['created_at'].isoformat()
            }
            return MockResponse(status_code=201, json_data=user_data)

        except Exception as e:
            return await self.error_middleware.process_exception(e)

    async def _login(self, request: MockRequest) -> MockResponse:
        """Handle user login"""
        try:
            data = request.json_data
            username = data.get('username')
            password = data.get('password')

            if not username or not password:
                return MockResponse(
                    status_code=400,
                    json_data={'error': 'Username and password required', 'code': 'validation_error'}
                )

            user = self.auth_service.authenticate_user(username, password)
            if not user:
                return MockResponse(
                    status_code=401,
                    json_data={'error': 'Invalid credentials', 'code': 'invalid_credentials'}
                )

            # Create session
            session = self.auth_service.create_session(user['id'])

            return MockResponse(
                status_code=200,
                json_data={
                    'token': session['token'],
                    'user': {
                        'id': user['id'],
                        'username': user['username']
                    },
                    'expires_at': session['expires_at'].isoformat()
                }
            )

        except Exception as e:
            return await self.error_middleware.process_exception(e)

    async def _logout(self, request: MockRequest) -> MockResponse:
        """Handle user logout"""
        try:
            # Invalidate session
            self.auth_service.invalidate_session(request.state.get('session_token', ''))
            return MockResponse(status_code=200, json_data={'message': 'Logged out successfully'})

        except Exception as e:
            return await self.error_middleware.process_exception(e)

    async def _list_issues(self, request: MockRequest) -> MockResponse:
        """Handle issue list retrieval"""
        try:
            status = request.params.get('status')
            search = request.params.get('search')

            issues = self.issue_service.list_issues(status=status, search_term=search)

            # Convert to response format
            issue_list = []
            for issue in issues:
                # Get reporter and assignee info
                reporter = self.db.get_user_by_id(issue['reporter_id'])
                assignee = self.db.get_user_by_id(issue['assignee_id']) if issue['assignee_id'] else None

                issue_list.append({
                    'id': issue['id'],
                    'title': issue['title'],
                    'status': issue['status'],
                    'priority': issue['priority'],
                    'reporter': reporter['username'] if reporter else None,
                    'assignee': assignee['username'] if assignee else None,
                    'created_at': issue['created_at'].isoformat(),
                    'updated_at': issue['updated_at'].isoformat()
                })

            return MockResponse(status_code=200, json_data={'issues': issue_list})

        except Exception as e:
            return await self.error_middleware.process_exception(e)

    async def _create_issue(self, request: MockRequest) -> MockResponse:
        """Handle issue creation"""
        try:
            data = request.json_data
            user_id = request.state.get('user_id')

            issue = self.issue_service.create_issue(
                title=data.get('title', ''),
                description=data.get('description', ''),
                status=data.get('status', 'Open'),
                priority=data.get('priority', 'Medium'),
                reporter_id=user_id,
                assignee_id=data.get('assignee_id')
            )

            if not issue:
                return MockResponse(
                    status_code=400,
                    json_data={'error': 'Invalid issue data', 'code': 'validation_error'}
                )

            # Get reporter and assignee info
            reporter = self.db.get_user_by_id(issue['reporter_id'])
            assignee = self.db.get_user_by_id(issue['assignee_id']) if issue['assignee_id'] else None

            issue_data = {
                'id': issue['id'],
                'title': issue['title'],
                'description': issue['description'],
                'status': issue['status'],
                'priority': issue['priority'],
                'reporter': reporter['username'] if reporter else None,
                'assignee': assignee['username'] if assignee else None,
                'created_at': issue['created_at'].isoformat(),
                'updated_at': issue['updated_at'].isoformat()
            }

            return MockResponse(status_code=201, json_data=issue_data)

        except Exception as e:
            return await self.error_middleware.process_exception(e)

    async def _get_issue(self, request: MockRequest) -> MockResponse:
        """Handle issue retrieval by ID"""
        try:
            issue_id = int(request.path_params.get('id'))
            issue = self.issue_service.get_issue(issue_id)

            if not issue:
                return MockResponse(
                    status_code=404,
                    json_data={'error': 'Issue not found', 'code': 'not_found'}
                )

            # Get reporter and assignee info
            reporter = self.db.get_user_by_id(issue['reporter_id'])
            assignee = self.db.get_user_by_id(issue['assignee_id']) if issue['assignee_id'] else None

            issue_data = {
                'id': issue['id'],
                'title': issue['title'],
                'description': issue['description'],
                'status': issue['status'],
                'priority': issue['priority'],
                'reporter': reporter['username'] if reporter else None,
                'assignee': assignee['username'] if assignee else None,
                'created_at': issue['created_at'].isoformat(),
                'updated_at': issue['updated_at'].isoformat()
            }

            return MockResponse(status_code=200, json_data=issue_data)

        except Exception as e:
            return await self.error_middleware.process_exception(e)

    async def _update_issue(self, request: MockRequest) -> MockResponse:
        """Handle issue update"""
        try:
            issue_id = int(request.path_params.get('id'))
            user_id = request.state.get('user_id')
            data = request.json_data

            issue = self.issue_service.update_issue(issue_id, user_id, **data)

            if not issue:
                return MockResponse(
                    status_code=404,
                    json_data={'error': 'Issue not found or invalid data', 'code': 'not_found'}
                )

            # Get reporter and assignee info
            reporter = self.db.get_user_by_id(issue['reporter_id'])
            assignee = self.db.get_user_by_id(issue['assignee_id']) if issue['assignee_id'] else None

            issue_data = {
                'id': issue['id'],
                'title': issue['title'],
                'description': issue['description'],
                'status': issue['status'],
                'priority': issue['priority'],
                'reporter': reporter['username'] if reporter else None,
                'assignee': assignee['username'] if assignee else None,
                'created_at': issue['created_at'].isoformat(),
                'updated_at': issue['updated_at'].isoformat()
            }

            return MockResponse(status_code=200, json_data=issue_data)

        except Exception as e:
            return await self.error_middleware.process_exception(e)

    async def _delete_issue(self, request: MockRequest) -> MockResponse:
        """Handle issue deletion"""
        try:
            issue_id = int(request.path_params.get('id'))
            user_id = request.state.get('user_id')

            success = self.issue_service.delete_issue(issue_id, user_id)

            if not success:
                return MockResponse(
                    status_code=404,
                    json_data={'error': 'Issue not found', 'code': 'not_found'}
                )

            return MockResponse(status_code=200, json_data={'message': 'Issue deleted successfully'})

        except Exception as e:
            return await self.error_middleware.process_exception(e)

    async def _list_comments(self, request: MockRequest) -> MockResponse:
        """Handle comment list retrieval"""
        try:
            issue_id = int(request.path_params.get('id'))
            comments = self.comment_service.get_comments(issue_id)

            # Convert to response format
            comment_list = []
            for comment in comments:
                user = self.db.get_user_by_id(comment['user_id'])
                comment_list.append({
                    'id': comment['id'],
                    'text': comment['text'],
                    'author': user['username'] if user else None,
                    'created_at': comment['created_at'].isoformat()
                })

            return MockResponse(status_code=200, json_data={'comments': comment_list})

        except Exception as e:
            return await self.error_middleware.process_exception(e)

    async def _create_comment(self, request: MockRequest) -> MockResponse:
        """Handle comment creation"""
        try:
            issue_id = int(request.path_params.get('id'))
            user_id = request.state.get('user_id')
            data = request.json_data

            comment = self.comment_service.create_comment(
                issue_id=issue_id,
                user_id=user_id,
                text=data.get('text', '')
            )

            if not comment:
                return MockResponse(
                    status_code=400,
                    json_data={'error': 'Invalid comment data or issue not found', 'code': 'validation_error'}
                )

            # Get user info
            user = self.db.get_user_by_id(comment['user_id'])

            comment_data = {
                'id': comment['id'],
                'text': comment['text'],
                'author': user['username'] if user else None,
                'created_at': comment['created_at'].isoformat()
            }

            return MockResponse(status_code=201, json_data=comment_data)

        except Exception as e:
            return await self.error_middleware.process_exception(e)

    async def handle_request(self, method: str, path: str,
                           headers: Optional[Dict[str, str]] = None,
                           json_data: Optional[Dict[str, Any]] = None,
                           params: Optional[Dict[str, str]] = None,
                           path_params: Optional[Dict[str, str]] = None) -> MockResponse:
        """
        Main request handler
        Simulates FastAPI request processing through middleware
        """
        # Create request object
        request = MockRequest(
            method=method,
            path=path,
            headers=headers or {},
            json_data=json_data or {},
            params=params or {}
        )
        request.path_params = path_params or {}

        # CORS middleware
        cors_response = await self.cors_middleware.process_request(request)
        if cors_response:
            return cors_response

        # Auth middleware (skip for public endpoints)
        if path not in ['/api/auth/register', '/api/auth/login']:
            auth_response = await self.auth_middleware.process_request(request)
            if auth_response:
                return auth_response

        # Route to handler
        route_key = f"{method} {path}"
        handler = self.routes.get(route_key)

        if not handler:
            return MockResponse(
                status_code=404,
                json_data={'error': 'Not found', 'code': 'not_found'}
            )

        # Call handler
        response = await handler(request)

        # CORS headers
        response = await self.cors_middleware.process_response(request, response)

        return response


# Global mock app instance
_mock_app = None


def get_mock_app() -> MockFastAPI:
    """Get the global mock app instance"""
    global _mock_app
    if _mock_app is None:
        _mock_app = MockFastAPI()
    return _mock_app


def reset_mock_app():
    """Reset the mock app to clean state"""
    global _mock_app
    _mock_app = None
    # Also clear the database to ensure data isolation between tests
    db = get_mock_db()
    db.clear_all()
