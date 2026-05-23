"""
Mock Middleware Implementations
Provides mock middleware for testing request/response handling.
"""

from typing import Callable, Optional, Dict, Any
from datetime import datetime

from tests.mocks.services import MockAuthService


class MockRequest:
    """Mock HTTP request"""

    def __init__(self, method: str = "GET", path: str = "/",
                 headers: Optional[Dict[str, str]] = None,
                 json_data: Optional[Dict[str, Any]] = None,
                 params: Optional[Dict[str, str]] = None):
        """Initialize mock request"""
        self.method = method
        self.path = path
        self.headers = headers or {}
        self.json_data = json_data or {}
        self.params = params or {}
        self.state = {}  # For middleware to store request context


class MockResponse:
    """Mock HTTP response"""

    def __init__(self, status_code: int = 200,
                 json_data: Optional[Dict[str, Any]] = None,
                 headers: Optional[Dict[str, str]] = None):
        """Initialize mock response"""
        self.status_code = status_code
        self.json_data = json_data or {}
        self.headers = headers or {}

    def to_dict(self) -> Dict[str, Any]:
        """Convert response to dictionary"""
        return {
            'status_code': self.status_code,
            'json': self.json_data,
            'headers': self.headers
        }


class MockAuthMiddleware:
    """Mock authentication middleware"""

    def __init__(self, auth_service: Optional[MockAuthService] = None):
        """Initialize with auth service"""
        self.auth_service = auth_service or MockAuthService()

    async def process_request(self, request: MockRequest) -> Optional[MockResponse]:
        """
        Process request and validate authentication
        Returns MockResponse if authentication fails, None if successful
        """
        # Extract token from Authorization header or cookie
        token = None

        # Try Authorization header first
        auth_header = request.headers.get('Authorization', '')
        if auth_header.startswith('Bearer '):
            token = auth_header[7:]

        # Try cookie
        if not token:
            cookie_header = request.headers.get('Cookie', '')
            if 'session_token=' in cookie_header:
                # Extract token from cookie
                token_part = [p for p in cookie_header.split('; ') if p.startswith('session_token=')]
                if token_part:
                    token = token_part[0].split('=')[1]

        # Validate token
        if not token:
            return MockResponse(
                status_code=401,
                json_data={'error': 'Authentication required', 'code': 'AUTH_REQUIRED'}
            )

        session = self.auth_service.validate_session(token)
        if not session:
            return MockResponse(
                status_code=401,
                json_data={'error': 'Invalid or expired session', 'code': 'INVALID_SESSION'}
            )

        # Store user context in request state
        request.state['user_id'] = session['user_id']
        request.state['session_id'] = session['id']

        return None  # Authentication successful, continue to next middleware/handler


class MockErrorHandlingMiddleware:
    """Mock error handling middleware"""

    def __init__(self):
        """Initialize error handler"""
        pass

    async def process_exception(self, exc: Exception) -> MockResponse:
        """Process exception and return appropriate error response"""
        error_type = type(exc).__name__

        # Map exception types to HTTP status codes
        error_mapping = {
            'ValueError': (400, 'validation_error'),
            'KeyError': (400, 'missing_field'),
            'PermissionError': (403, 'forbidden'),
            'LookupError': (404, 'not_found'),
        }

        if error_type in error_mapping:
            status_code, error_code = error_mapping[error_type]
            return MockResponse(
                status_code=status_code,
                json_data={
                    'error': str(exc),
                    'code': error_code
                }
            )

        # Default to 500 server error
        return MockResponse(
            status_code=500,
            json_data={
                'error': 'Internal server error',
                'code': 'server_error'
            }
        )


class MockLoggingMiddleware:
    """Mock logging middleware"""

    def __init__(self):
        """Initialize logger"""
        self.logs = []  # Store logs for testing

    async def log_request(self, request: MockRequest):
        """Log incoming request"""
        log_entry = {
            'timestamp': datetime.utcnow().isoformat(),
            'method': request.method,
            'path': request.path,
            'headers': request.headers
        }
        self.logs.append(log_entry)

    async def log_response(self, response: MockResponse, duration_ms: float):
        """Log outgoing response"""
        log_entry = {
            'timestamp': datetime.utcnow().isoformat(),
            'status_code': response.status_code,
            'duration_ms': duration_ms
        }
        self.logs.append(log_entry)

    def get_logs(self) -> list:
        """Get all logged entries"""
        return self.logs.copy()

    def clear_logs(self):
        """Clear all logs"""
        self.logs.clear()


class MockCORSMiddleware:
    """Mock CORS middleware for testing cross-origin requests"""

    def __init__(self, allowed_origins: list = None):
        """Initialize with allowed origins"""
        self.allowed_origins = allowed_origins or ['http://localhost:3000']

    async def process_request(self, request: MockRequest) -> Optional[MockResponse]:
        """
        Process preflight OPTIONS request
        Returns MockResponse for preflight, None for normal requests
        """
        origin = request.headers.get('Origin', '')

        # Handle preflight request
        if request.method == 'OPTIONS':
            if origin in self.allowed_origins:
                return MockResponse(
                    status_code=200,
                    headers={
                        'Access-Control-Allow-Origin': origin,
                        'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE, OPTIONS',
                        'Access-Control-Allow-Headers': 'Content-Type, Authorization',
                        'Access-Control-Allow-Credentials': 'true'
                    }
                )
            else:
                return MockResponse(status_code=403)

        return None  # Not a preflight request

    async def process_response(self, request: MockRequest, response: MockResponse) -> MockResponse:
        """Add CORS headers to response"""
        origin = request.headers.get('Origin', '')

        if origin in self.allowed_origins:
            response.headers['Access-Control-Allow-Origin'] = origin
            response.headers['Access-Control-Allow-Credentials'] = 'true'

        return response
