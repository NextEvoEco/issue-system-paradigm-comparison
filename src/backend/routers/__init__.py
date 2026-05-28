# FL-BE-005: API Router Aggregation File
# Responsibility: Aggregate and export all API routers for organized routing

from . import auth, issues, comments

__all__ = ["auth", "issues", "comments"]