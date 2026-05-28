from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import auth, issues, comments
from scripts.init_db import init_database

# FL-BE-001: Application Entry Point File
# Responsibility: Initialize FastAPI application with middleware, routers, and database

app = FastAPI(title="Issue Management System")

# CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(issues.router, prefix="/api/issues", tags=["issues"])
app.include_router(comments.router, prefix="/api/issues", tags=["comments"])

@app.on_event("startup")
async def startup_event():
    """Initialize database on application startup"""
    init_database()

@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on application shutdown"""
    engine.dispose()

@app.get("/")
async def root():
    return {"message": "Issue Management System API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)