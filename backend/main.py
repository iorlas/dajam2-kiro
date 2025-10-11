from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, vehicles, fuel_entries, statistics, profile

app = FastAPI(title="Fuel Tracker API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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