from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import SQLAlchemyError

from app.api import auth, vehicles, fuel_entries, statistics, profile
from app.core.exceptions import FuelTrackerException
from app.core.error_handlers import (
    fuel_tracker_exception_handler,
    http_exception_handler,
    validation_exception_handler,
    sqlalchemy_exception_handler,
    generic_exception_handler
)
from app.core.logging_config import setup_logging

# Initialize logging
setup_logging()

app = FastAPI(title="Fuel Tracker API", version="1.0.0")

# Add compression middleware for better performance
app.add_middleware(GZipMiddleware, minimum_size=1000)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register exception handlers
app.add_exception_handler(FuelTrackerException, fuel_tracker_exception_handler)
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(SQLAlchemyError, sqlalchemy_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(vehicles.router, prefix="/api/vehicles", tags=["vehicles"])
app.include_router(fuel_entries.router, prefix="/api/fuel-entries", tags=["fuel-entries"])
app.include_router(statistics.router, prefix="/api/statistics", tags=["statistics"])
app.include_router(profile.router, prefix="/api/profile", tags=["profile"])

@app.get("/")
async def root():
    return {"message": "Fuel Tracker API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get("/cache-stats")
async def cache_stats():
    """Get cache statistics for monitoring."""
    from app.core.cache import get_cache_stats
    return get_cache_stats()