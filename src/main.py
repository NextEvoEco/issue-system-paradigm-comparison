"""
Main Application Entry Point
Trace IDs: SDS-OVW-001, CAS-AC-001, CAS-AC-002
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.models.database import init_db
from src.api import auth_router, issue_router, comment_router


# Create FastAPI application
app = FastAPI(
    title="Issue Management System API",
    description="RESTful API for issue tracking with authentication and comments",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)


# CORS middleware configuration
# CAS-INT-003: CORS policy for cross-origin communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include API routers
# CAS-AC-004: Service layer organization
app.include_router(auth_router)
app.include_router(issue_router)
app.include_router(comment_router)


# Application startup event
@app.on_event("startup")
async def startup_event():
    """
    Initialize database on application startup

    Trace ID: SDS-DES-DB-002
    CIS: DC-DATA-001
    """
    init_db()


# Health check endpoint
@app.get("/health", status_code=200)
async def health_check():
    """
    Health check endpoint for monitoring

    Trace ID: CAS-XCUT-001
    """
    return {"status": "healthy", "service": "issue-management-api"}


# Root endpoint
@app.get("/", status_code=200)
async def root():
    """
    Root endpoint with API information

    Trace ID: CAS-INT-001
    """
    return {
        "message": "Issue Management System API",
        "version": "1.0.0",
        "documentation": "/docs"
    }


if __name__ == "__main__":
    import uvicorn

    # Run development server
    # CAS-AC-002: Stateless API with embedded server
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )


__all__ = ["app"]
