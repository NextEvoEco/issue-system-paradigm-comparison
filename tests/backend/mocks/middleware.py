"""
Mock Middleware Implementations for Testing
Simulates FastAPI middleware behavior
"""

from typing import Dict, Optional, Callable, Any
from functools import wraps
from datetime import datetime


class MockRequest:
    """Mock HTTP request object"""

    def __init__(self):
        self.headers: Dict[str, str] = {}
        self.query_params: Dict[str, Any] = {}
        self.path_params: Dict[str, Any] = {}
        self.body: Dict[str, Any] = {}
        self.state: Dict[str, Any] = {}
        self.method: str = "GET"
        self.url: str = "/"
        self.client_host: str = "127.0.0.1"


class MockResponse:
    """Mock HTTP response object"""

    def __init__(self, content: Any = None, status_code: int = 200):
        self.content = content
        self.status_code = status_code
        self.headers: Dict[str, str] = {}

    def json(self):
        """Convert response content to JSON"""
        return self.content


class MockAuthenticationMiddleware:
    """Mock authentication middleware for testing"""

    def __init__(self, auth_service):
        self.auth_service = auth_service
        self.public_paths = {"/api/auth/login", "/api/auth/register", "/api/auth/validate", "/api/health", "/docs"}

    def is_public_path(self, path: str) -> bool:
        """Check if path is public (doesn't require authentication)"""
        # Check exact matches
        if path in self.public_paths:
            return True

        # Check path prefixes
        for public_path in self.public_paths:
            if path.startswith(public_path):
                return True

        return False

    def extract_token(self, request: MockRequest) -> Optional[str]:
        """Extract authentication token from request headers"""
        auth_header = request.headers.get('Authorization')

        if not auth_header:
            return None

        if auth_header.startswith('Bearer '):
            return auth_header[7:]  # Remove 'Bearer ' prefix

        return None

    async def process_request(self, request: MockRequest) -> tuple[bool, Optional[Dict[str, Any]]]:
        """Process incoming request and validate authentication"""

        # Skip authentication for public paths
        if self.is_public_path(request.url):
            return True, None

        # Extract token
        token = self.extract_token(request)

        if not token:
            return False, {
                'error': 'Authentication required',
                'status_code': 401
            }

        # Validate token
        session = self.auth_service.validate_session(token)

        if not session:
            return False, {
                'error': 'Invalid or expired token',
                'status_code': 401
            }

        # Store user info in request state
        request.state['user_id'] = session['user_id']
        request.state['token'] = token

        return True, None


class MockErrorHandlingMiddleware:
    """Mock error handling middleware for testing"""

    def __init__(self):
        self.error_handlers = {
            ValueError: {'status_code': 400, 'error': 'Bad Request'},
            PermissionError: {'status_code': 403, 'error': 'Forbidden'},
            FileNotFoundError: {'status_code': 404, 'error': 'Not Found'},
            Exception: {'status_code': 500, 'error': 'Internal Server Error'}
        }

    async def handle_error(self, error: Exception) -> Dict[str, Any]:
        """Handle error and return appropriate response"""

        error_type = type(error)

        # Find matching error handler
        handler = self.error_handlers.get(Exception)
        for error_class in self.error_handlers:
            if isinstance(error, error_class):
                handler = self.error_handlers[error_class]
                break

        return {
            'error': handler['error'],
            'detail': str(error),
            'status_code': handler['status_code']
        }

    def create_error_response(self, error: Exception) -> MockResponse:
        """Create error response from exception"""
        error_data = {
            'detail': str(error),
            'type': type(error).__name__
        }

        # Determine status code
        if isinstance(error, (ValueError, TypeError)):
            status_code = 400
        elif isinstance(error, PermissionError):
            status_code = 403
        elif isinstance(error, FileNotFoundError):
            status_code = 404
        else:
            status_code = 500

        return MockResponse(error_data, status_code)


class MockLoggingMiddleware:
    """Mock logging middleware for testing"""

    def __init__(self):
        self.request_log = []
        self.response_log = []

    async def log_request(self, request: MockRequest):
        """Log incoming request"""
        log_entry = {
            'timestamp': datetime.utcnow(),
            'method': request.method,
            'url': request.url,
            'client_host': request.client_host,
            'user_agent': request.headers.get('User-Agent', 'Unknown')
        }

        self.request_log.append(log_entry)

    async def log_response(self, request: MockRequest, response: MockResponse):
        """Log outgoing response"""
        log_entry = {
            'timestamp': datetime.utcnow(),
            'method': request.method,
            'url': request.url,
            'status_code': response.status_code,
            'processing_time': 0  # Mock value
        }

        self.response_log.append(log_entry)

    def get_request_count(self) -> int:
        """Get total request count"""
        return len(self.request_log)

    def get_last_requests(self, count: int = 10) -> list:
        """Get last N requests"""
        return self.request_log[-count:]


def require_authentication(middleware: MockAuthenticationMiddleware):
    """Decorator to require authentication for endpoint"""
    def decorator(func: Callable):
        @wraps(func)
        async def wrapper(request: MockRequest, *args, **kwargs):
            # Check authentication
            is_authenticated, error = await middleware.process_request(request)

            if not is_authenticated:
                return MockResponse(error, error['status_code'])

            # Call the actual function
            return await func(request, *args, **kwargs)

        return wrapper
    return decorator


def handle_errors(middleware: MockErrorHandlingMiddleware):
    """Decorator to handle errors in endpoint"""
    def decorator(func: Callable):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            try:
                return await func(*args, **kwargs)
            except Exception as e:
                return middleware.create_error_response(e)

        return wrapper
    return decorator