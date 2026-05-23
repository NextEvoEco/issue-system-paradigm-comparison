"""
FastAPI Application Entry Point

Trace ID: CODE-BE-MAIN-001
SDS Trace: SDS-DES-BE-001, SDS-INT-API-001
CAS Trace: CAS-IC-001, CAS-IC-002
CIS Trace: DC-ERROR-001
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.exceptions import AppException
from app.api import auth_router, issues_router, comments_router, users_router
from app.db.base import init_db


# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)


# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)


# Include API routers
app.include_router(auth_router)
app.include_router(issues_router)
app.include_router(comments_router)
app.include_router(users_router)


# Global exception handler
@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    """
    Handle application exceptions with consistent error response format.

    Trace: DC-ERROR-001, DC-ERROR-003
    """
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "message": exc.message,
                "code": exc.__class__.__name__,
                "details": exc.details
            }
        }
    )


# Startup event
@app.on_event("startup")
async def startup_event():
    """
    Initialize database on application startup.

    Trace: EV-BE-STARTUP-001
    """
    init_db()


# Health check endpoint
@app.get("/api/health", tags=["Health"])
async def health_check():
    """
    Health check endpoint.

    Trace: EP-BE-HEALTH-001
    """
    return {
        "status": "healthy",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


# Root endpoint
@app.get("/")
async def root():
    """
    Root endpoint with API information.

    Trace: EP-BE-ROOT-001
    """
    return {
        "message": "Issue Management System API",
        "version": settings.APP_VERSION,
        "docs": "/api/docs"
    }
