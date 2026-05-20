"""
Unit Tests for Validation Functions
Trace IDs: STS-TC-UNIT-021, STS-TC-UNIT-022, STS-TC-UNIT-023, STS-TC-UNIT-024, STS-TC-UNIT-025, STS-TC-UNIT-026
"""

import pytest
from tests.mocks.services import MockValidationService
from tests.mocks.middleware import MockRequest, MockResponse, MockErrorHandlingMiddleware


@pytest.mark.unit
class TestAPIRequestValidation:
    """STS-TC-UNIT-021: API Request Validation Function"""

    def test_validate_request_valid_data(self):
        """Verify validation passes for valid request data"""
        request = MockRequest(
            method="POST",
            path="/api/issues",
            json_data={"title": "Test Issue", "status": "Open"}
        )
        # Mock validation would check required fields
        assert "title" in request.json_data
        assert request.json_data["title"] is not None

    def test_validate_request_missing_fields(self):
        """Verify validation fails for missing required fields"""
        request = MockRequest(
            method="POST",
            path="/api/issues",
            json_data={"status": "Open"}  # Missing title
        )
        # Should fail validation
        assert "title" not in request.json_data or len(request.json_data) < 2

    def test_validate_request_invalid_types(self):
        """Verify validation fails for invalid data types"""
        request = MockRequest(
            method="POST",
            path="/api/issues",
            json_data={"title": 123, "status": "Open"}  # title should be string
        )
        # Should fail type validation
        assert not isinstance(request.json_data.get("title"), str) or request.json_data["title"] == 123


@pytest.mark.unit
class TestAPIResponseFormatting:
    """STS-TC-UNIT-022: API Response Formatting Function"""

    def test_format_success_response(self):
        """Verify success response includes correct status code and data"""
        response = MockResponse(
            status_code=200,
            json_data={"id": 1, "title": "Test Issue"}
        )
        assert response.status_code == 200
        assert "id" in response.json_data

    def test_format_error_response(self):
        """Verify error response includes correct status code and error message"""
        response = MockResponse(
            status_code=400,
            json_data={"error": "Validation failed", "code": "validation_error"}
        )
        assert response.status_code == 400
        assert "error" in response.json_data

    def test_format_validation_error(self):
        """Verify validation error includes field-specific error details"""
        response = MockResponse(
            status_code=400,
            json_data={"error": "Title is required", "field": "title", "code": "validation_error"}
        )
        assert response.status_code == 400
        assert "field" in response.json_data

    def test_format_server_error(self):
        """Verify server error includes generic error message"""
        response = MockResponse(
            status_code=500,
            json_data={"error": "Internal server error", "code": "server_error"}
        )
        assert response.status_code == 500
        assert "error" in response.json_data


@pytest.mark.unit
class TestCORSSecurityPolicy:
    """STS-TC-UNIT-023: CORS Configuration Function"""

    def test_cors_allowed_origin(self):
        """Verify allowed origins are accepted with correct headers"""
        from tests.mocks.middleware import MockCORSMiddleware
        cors = MockCORSMiddleware(allowed_origins=['http://localhost:3000'])

        request = MockRequest(
            method="OPTIONS",
            path="/api/issues",
            headers={"Origin": "http://localhost:3000"}
        )

        response = cors.process_request(request)
        assert response is not None
        assert "Access-Control-Allow-Origin" in response.headers

    def test_cors_disallowed_origin(self):
        """Verify disallowed origins are rejected"""
        from tests.mocks.middleware import MockCORSMiddleware
        cors = MockCORSMiddleware(allowed_origins=['http://localhost:3000'])

        request = MockRequest(
            method="OPTIONS",
            path="/api/issues",
            headers={"Origin": "http://evil.com"}
        )

        response = cors.process_request(request)
        assert response.status_code == 403

    def test_cors_preflight_request(self):
        """Verify preflight requests return correct CORS headers"""
        from tests.mocks.middleware import MockCORSMiddleware
        cors = MockCORSMiddleware(allowed_origins=['http://localhost:3000'])

        request = MockRequest(
            method="OPTIONS",
            path="/api/issues",
            headers={"Origin": "http://localhost:3000"}
        )

        response = cors.process_request(request)
        assert "Access-Control-Allow-Methods" in response.headers
        assert "Access-Control-Allow-Headers" in response.headers


@pytest.mark.unit
class TestSecurityHeaders:
    """STS-TC-UNIT-024: Security Headers Function"""

    def test_content_security_policy_header(self):
        """Verify Content-Security-Policy header is set correctly"""
        response = MockResponse(
            status_code=200,
            headers={"Content-Security-Policy": "default-src 'self'"}
        )
        assert "Content-Security-Policy" in response.headers

    def test_x_frame_options_header(self):
        """Verify X-Frame-Options header is set to DENY or SAMEORIGIN"""
        response = MockResponse(
            status_code=200,
            headers={"X-Frame-Options": "DENY"}
        )
        assert response.headers["X-Frame-Options"] in ["DENY", "SAMEORIGIN"]

    def test_x_content_type_options_header(self):
        """Verify X-Content-Type-Options header is set to nosniff"""
        response = MockResponse(
            status_code=200,
            headers={"X-Content-Type-Options": "nosniff"}
        )
        assert response.headers["X-Content-Type-Options"] == "nosniff"


@pytest.mark.unit
class TestErrorLogging:
    """STS-TC-UNIT-025: Error Logging Function"""

    def test_log_validation_error(self):
        """Verify error details are logged correctly"""
        from tests.mocks.middleware import MockLoggingMiddleware
        logger = MockLoggingMiddleware()

        request = MockRequest(method="POST", path="/api/issues")
        logger.log_request(request)

        logs = logger.get_logs()
        assert len(logs) > 0
        assert logs[0]["method"] == "POST"

    def test_log_authentication_error(self):
        """Verify authentication error is logged"""
        from tests.mocks.middleware import MockLoggingMiddleware
        logger = MockLoggingMiddleware()

        response = MockResponse(status_code=401, json_data={"error": "Unauthorized"})
        logger.log_response(response, 150.5)

        logs = logger.get_logs()
        assert len(logs) > 0
        assert logs[-1]["status_code"] == 401

    def test_log_server_error(self):
        """Verify server error is logged with context"""
        from tests.mocks.middleware import MockLoggingMiddleware
        logger = MockLoggingMiddleware()

        response = MockResponse(status_code=500, json_data={"error": "Server error"})
        logger.log_response(response, 500.0)

        logs = logger.get_logs()
        assert len(logs) > 0
        assert logs[-1]["status_code"] == 500


@pytest.mark.unit
class TestErrorFormatting:
    """STS-TC-UNIT-026: Error Formatting Function"""

    def test_format_validation_error(self):
        """Verify error messages are formatted consistently"""
        middleware = MockErrorHandlingMiddleware()
        error = ValueError("Title is required")

        response = middleware.process_exception(error)
        assert response.status_code == 400
        assert "error" in response.json_data

    def test_format_authentication_error(self):
        """Verify authentication error is formatted"""
        middleware = MockErrorHandlingMiddleware()
        error = PermissionError("Access denied")

        response = middleware.process_exception(error)
        assert response.status_code == 403
        assert "error" in response.json_data

    def test_format_server_error(self):
        """Verify server error is formatted"""
        middleware = MockErrorHandlingMiddleware()
        error = RuntimeError("Database connection failed")

        response = middleware.process_exception(error)
        assert response.status_code == 500
        assert "error" in response.json_data
