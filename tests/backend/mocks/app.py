"""
Mock FastAPI Application for Testing
Simulates FastAPI app with all routes and middleware
"""

from typing import Dict, Callable, Any, Optional
from .database import get_mock_db, MockDatabase
from .services import get_mock_services
from .middleware import MockRequest, MockResponse, MockAuthenticationMiddleware, MockErrorHandlingMiddleware


class MockFastAPI:
    """Mock FastAPI application for testing"""

    def __init__(self):
        self.routes: Dict[str, Dict[str, Callable]] = {}
        self.middleware = []
        self.state: Dict[str, Any] = {}
        self.startup_handlers = []
        self.shutdown_handlers = []

        # Initialize mock dependencies
        self.db: MockDatabase = get_mock_db()
        self.services = get_mock_services(self.db)
        self.auth_middleware = MockAuthenticationMiddleware(self.services['auth'])
        self.error_middleware = MockErrorHandlingMiddleware()

        # Setup routes
        self._setup_routes()

    def _setup_routes(self):
        """Setup all API routes"""

        # Auth routes
        self.add_route("/api/auth/register", "POST", self.register_user)
        self.add_route("/api/auth/login", "POST", self.login_user)
        self.add_route("/api/auth/logout", "POST", self.logout_user)
        self.add_route("/api/auth/validate", "GET", self.validate_session)

        # Issue routes
        self.add_route("/api/issues", "GET", self.get_issues)
        self.add_route("/api/issues", "POST", self.create_issue)
        self.add_route("/api/issues/{issue_id}", "GET", self.get_issue)
        self.add_route("/api/issues/{issue_id}", "PUT", self.update_issue)
        self.add_route("/api/issues/{issue_id}", "DELETE", self.delete_issue)

        # Comment routes
        self.add_route("/api/issues/{issue_id}/comments", "GET", self.get_comments)
        self.add_route("/api/issues/{issue_id}/comments", "POST", self.create_comment)
        self.add_route("/api/comments/{comment_id}", "PUT", self.update_comment)
        self.add_route("/api/comments/{comment_id}", "DELETE", self.delete_comment)

        # Health check
        self.add_route("/api/health", "GET", self.health_check)

    def add_route(self, path: str, method: str, handler: Callable):
        """Add a route to the application"""
        if path not in self.routes:
            self.routes[path] = {}

        self.routes[path][method] = handler

    async def call_route(self, path: str, method: str, request: MockRequest) -> MockResponse:
        """Call a route handler"""
        # Try exact match first
        if path not in self.routes:
            # Try pattern match for routes with path parameters
            matched_route = None
            path_params = {}

            for route_path in self.routes.keys():
                if '{' in route_path:
                    # Split both paths into segments
                    route_segments = route_path.split('/')
                    path_segments = path.split('/')

                    if len(route_segments) != len(path_segments):
                        continue

                    # Match segments and extract parameters
                    match = True
                    for route_seg, path_seg in zip(route_segments, path_segments):
                        if route_seg.startswith('{') and route_seg.endswith('}'):
                            param_name = route_seg[1:-1]
                            # Try to convert to int if it's numeric
                            try:
                                path_params[param_name] = int(path_seg)
                            except ValueError:
                                path_params[param_name] = path_seg
                        elif route_seg != path_seg:
                            match = False
                            break

                    if match:
                        matched_route = route_path
                        break

            if not matched_route:
                return MockResponse({'error': 'Not found'}, 404)

            # Use matched route and extract path params
            path = matched_route
            request.path_params = path_params

        if method not in self.routes[path]:
            return MockResponse({'error': 'Method not allowed'}, 405)

        # Process authentication middleware
        is_authenticated, auth_error = await self.auth_middleware.process_request(request)
        if not is_authenticated:
            return MockResponse(auth_error, auth_error['status_code'])

        handler = self.routes[path][method]

        try:
            return await handler(request)
        except Exception as e:
            return self.error_middleware.create_error_response(e)

    # Route handlers

    async def register_user(self, request: MockRequest) -> MockResponse:
        """Register new user"""
        data = request.body

        # Validate input
        is_valid, error = self.services['auth'].validate_username(data.get('username', ''))
        if not is_valid:
            return MockResponse({'error': error}, 400)

        is_valid, error = self.services['auth'].validate_password(data.get('password', ''))
        if not is_valid:
            return MockResponse({'error': error}, 400)

        # Create user
        try:
            user = self.services['user'].create_user(
                data['username'],
                data['password'],
                data.get('email')
            )

            return MockResponse({
                'id': user['id'],
                'username': user['username'],
                'email': user['email'],
                'created_at': user['created_at'].isoformat()
            }, 201)

        except Exception as e:
            return MockResponse({'error': str(e)}, 400)

    async def login_user(self, request: MockRequest) -> MockResponse:
        """Login user"""
        data = request.body

        # Get user
        user = self.services['user'].get_user_by_username(data.get('username', ''))
        if not user:
            return MockResponse({'error': 'Invalid credentials'}, 401)

        # Verify password
        if not self.services['auth'].verify_password(data.get('password', ''), user['password']):
            return MockResponse({'error': 'Invalid credentials'}, 401)

        # Create session
        session = self.services['auth'].create_session(user['id'])

        return MockResponse({
            'token': session['token'],
            'user': {
                'id': user['id'],
                'username': user['username']
            },
            'expires_at': session['expires_at'].isoformat()
        }, 200)

    async def logout_user(self, request: MockRequest) -> MockResponse:
        """Logout user"""
        token = request.headers.get('Authorization', '').replace('Bearer ', '')

        if self.services['auth'].destroy_session(token):
            return MockResponse({'message': 'Logged out successfully'}, 200)
        else:
            return MockResponse({'error': 'Invalid token'}, 401)

    async def validate_session(self, request: MockRequest) -> MockResponse:
        """Validate session"""
        token = request.headers.get('Authorization', '').replace('Bearer ', '')

        session = self.services['auth'].validate_session(token)
        if session:
            user = self.services['user'].get_user_by_id(session['user_id'])
            return MockResponse({
                'valid': True,
                'user': {
                    'id': user['id'],
                    'username': user['username']
                }
            }, 200)
        else:
            return MockResponse({'valid': False}, 401)

    async def get_issues(self, request: MockRequest) -> MockResponse:
        """Get all issues with optional filtering"""
        filters = request.query_params

        # Check authentication
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        session = self.services['auth'].validate_session(token)

        if not session:
            return MockResponse({'error': 'Authentication required'}, 401)

        # Get issues
        issues = self.services['issue'].filter_issues(filters)

        return MockResponse({
            'issues': issues,
            'count': len(issues)
        }, 200)

    async def create_issue(self, request: MockRequest) -> MockResponse:
        """Create new issue"""
        data = request.body

        # Check authentication
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        session = self.services['auth'].validate_session(token)

        if not session:
            return MockResponse({'error': 'Authentication required'}, 401)

        # Validate input
        if not data.get('title') or not isinstance(data.get('title'), str):
            return MockResponse({'error': 'Title is required and must be a string'}, 400)

        if not data.get('description') or not isinstance(data.get('description'), str):
            return MockResponse({'error': 'Description is required and must be a string'}, 400)

        status = data.get('status', 'open')
        if status not in ['open', 'in_progress', 'resolved', 'closed']:
            return MockResponse({'error': 'Invalid status value'}, 400)

        # Create issue
        issue_data = {
            'title': data.get('title'),
            'description': data.get('description'),
            'status': status,
            'created_by': session['user_id']
        }

        issue = self.db.add('issues', issue_data)

        return MockResponse(issue, 201)

    async def get_issue(self, request: MockRequest) -> MockResponse:
        """Get single issue"""
        issue_id = int(request.path_params.get('issue_id'))

        # Check authentication
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        session = self.services['auth'].validate_session(token)

        if not session:
            return MockResponse({'error': 'Authentication required'}, 401)

        # Get issue
        issue = self.db.get('issues', issue_id)

        if not issue:
            return MockResponse({'error': 'Issue not found'}, 404)

        # Get comments
        comments = self.services['comment'].get_comments_by_issue(issue_id)

        return MockResponse({
            'issue': issue,
            'comments': comments
        }, 200)

    async def update_issue(self, request: MockRequest) -> MockResponse:
        """Update issue"""
        issue_id = int(request.path_params.get('issue_id'))
        data = request.body

        # Check authentication
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        session = self.services['auth'].validate_session(token)

        if not session:
            return MockResponse({'error': 'Authentication required'}, 401)

        # Get issue
        issue = self.db.get('issues', issue_id)

        if not issue:
            return MockResponse({'error': 'Issue not found'}, 404)

        # Check permissions
        if not self.services['issue'].can_user_edit_issue(session['user_id'], issue):
            return MockResponse({'error': 'Permission denied'}, 403)

        # Validate status transition
        new_status = data.get('status')
        if new_status and not self.services['issue'].is_valid_status_transition(issue['status'], new_status):
            return MockResponse({'error': 'Invalid status transition'}, 400)

        # Update issue
        updated_issue = self.db.update('issues', issue_id, data)

        return MockResponse(updated_issue, 200)

    async def delete_issue(self, request: MockRequest) -> MockResponse:
        """Delete issue"""
        issue_id = int(request.path_params.get('issue_id'))

        # Check authentication
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        session = self.services['auth'].validate_session(token)

        if not session:
            return MockResponse({'error': 'Authentication required'}, 401)

        # Get issue
        issue = self.db.get('issues', issue_id)

        if not issue:
            return MockResponse({'error': 'Issue not found'}, 404)

        # Check permissions
        if not self.services['issue'].can_user_delete_issue(session['user_id'], issue):
            return MockResponse({'error': 'Permission denied'}, 403)

        # Delete issue
        if self.db.delete('issues', issue_id):
            return MockResponse({'message': 'Issue deleted'}, 200)
        else:
            return MockResponse({'error': 'Failed to delete issue'}, 400)

    async def get_comments(self, request: MockRequest) -> MockResponse:
        """Get comments for issue"""
        issue_id = int(request.path_params.get('issue_id'))

        # Check authentication
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        session = self.services['auth'].validate_session(token)

        if not session:
            return MockResponse({'error': 'Authentication required'}, 401)

        # Get comments
        comments = self.services['comment'].get_comments_by_issue(issue_id)

        return MockResponse({
            'comments': comments,
            'count': len(comments)
        }, 200)

    async def create_comment(self, request: MockRequest) -> MockResponse:
        """Create comment"""
        issue_id = int(request.path_params.get('issue_id'))
        data = request.body

        # Check authentication
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        session = self.services['auth'].validate_session(token)

        if not session:
            return MockResponse({'error': 'Authentication required'}, 401)

        # Create comment
        comment_data = {
            'issue_id': issue_id,
            'content': data.get('content'),
            'created_by': session['user_id']
        }

        comment = self.db.add('issue_comments', comment_data)

        return MockResponse(comment, 201)

    async def update_comment(self, request: MockRequest) -> MockResponse:
        """Update comment"""
        comment_id = int(request.path_params.get('comment_id'))
        data = request.body

        # Check authentication
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        session = self.services['auth'].validate_session(token)

        if not session:
            return MockResponse({'error': 'Authentication required'}, 401)

        # Get comment
        comment = self.db.get('issue_comments', comment_id)

        if not comment:
            return MockResponse({'error': 'Comment not found'}, 404)

        # Check permissions
        if not self.services['comment'].can_user_edit_comment(session['user_id'], comment):
            return MockResponse({'error': 'Permission denied'}, 403)

        # Update comment
        updated_comment = self.db.update('issue_comments', comment_id, data)

        return MockResponse(updated_comment, 200)

    async def delete_comment(self, request: MockRequest) -> MockResponse:
        """Delete comment"""
        comment_id = int(request.path_params.get('comment_id'))

        # Check authentication
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        session = self.services['auth'].validate_session(token)

        if not session:
            return MockResponse({'error': 'Authentication required'}, 401)

        # Get comment
        comment = self.db.get('issue_comments', comment_id)

        if not comment:
            return MockResponse({'error': 'Comment not found'}, 404)

        # Check permissions
        if not self.services['comment'].can_user_delete_comment(session['user_id'], comment):
            return MockResponse({'error': 'Permission denied'}, 403)

        # Delete comment
        if self.db.delete('issue_comments', comment_id):
            return MockResponse({'message': 'Comment deleted'}, 200)
        else:
            return MockResponse({'error': 'Failed to delete comment'}, 400)

    async def health_check(self, request: MockRequest) -> MockResponse:
        """Health check endpoint"""
        return MockResponse({
            'status': 'healthy',
            'timestamp': self.services['auth'].__class__.__name__
        }, 200)


# Global mock app instance
mock_app = MockFastAPI()


def get_mock_app() -> MockFastAPI:
    """Get the global mock app instance"""
    return mock_app


def reset_mock_app():
    """Reset the mock app to initial state"""
    from .database import reset_mock_db

    reset_mock_db()

    # Reinitialize services with fresh database
    mock_app.db = get_mock_db()
    mock_app.services = get_mock_services(mock_app.db)