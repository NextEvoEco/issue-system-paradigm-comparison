"""
API Package
Trace IDs: CL-BE-AUTH-003, CL-BE-ISSUE-003, CL-BE-COMMENT-003
"""

from src.api.auth_routes import router as auth_router
from src.api.issue_routes import router as issue_router
from src.api.comment_routes import router as comment_router

__all__ = [
    "auth_router",
    "issue_router",
    "comment_router"
]
