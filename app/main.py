"""
FastAPI application entry point for AYUSH-ICD11 Integration
SIH25026: Develop API code to integrate AYUSH terminologies with ICD-11 via TM2
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from contextlib import asynccontextmanager

from app.database import engine, Base, get_db
from app.routes.mappings import router as mappings_router
from app.utils.seed_data import seed_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    # Create database tables
    Base.metadata.create_all(bind=engine)
    
    # Seed database with dummy data
    db = next(get_db())
    seed_database(db)
    
    yield


# Initialize FastAPI app
app = FastAPI(
    title="AYUSH-ICD11 Integration API",
    description="API for integrating AYUSH terminologies with ICD-11 via Traditional Medicine Module (TM2) for EMR systems",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(mappings_router, prefix="/api/v1", tags=["mappings"])

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "success",
        "message": "AYUSH-ICD11 Integration API is running",
        "version": "1.0.0"
    }

@app.get("/health")
async def health_check():
    """Detailed health check endpoint"""
    return {
        "status": "success",
        "data": {
            "service": "AYUSH-ICD11 Integration API",
            "status": "healthy",
            "version": "1.0.0"
        }
    }

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)