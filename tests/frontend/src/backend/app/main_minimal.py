"""
Minimal FastAPI Application to isolate OpenAPI issue
"""

from fastapi import FastAPI
from app.core.config import settings
from app.api import auth_router, issues_router, comments_router

# Create FastAPI application with minimal config
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)

# Include API routers
app.include_router(auth_router)
app.include_router(issues_router)
app.include_router(comments_router)

# Health check endpoint
@app.get("/api/health", tags=["Health"])
async def health_check():
    return {"status": "healthy"}

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Issue Management System API", "docs": "/docs"}

if __name__ == "__main__":
    import uvicorn
    print("Starting minimal server...")
    print(f"OpenAPI schema: http://127.0.0.1:8004/openapi.json")
    uvicorn.run(app, host="127.0.0.1", port=8004)