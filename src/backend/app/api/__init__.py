"""
API Routes Package

Trace ID: CODE-BE-API-INIT-001
SDS Trace: SDS-INT-API-001
CAS Trace: CAS-IC-001
"""

from app.api.auth import router as auth_router
from app.api.issues import router as issues_router
from app.api.comments import router as comments_router
from app.api.users import router as users_router

__all__ = [
    'auth_router',
    'issues_router',
    'comments_router',
    'users_router',
]
