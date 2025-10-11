"""
Vehicle management API endpoints.
"""
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from pydantic import BaseModel, validator
from typing import List, Optional
from datetime import datetime

from app.database.connection import get_db
from app.models.vehicle import Vehicle
from app.api.auth import get_current_user
from app.models.user import User

router = APIRouter()


# Request/Response models
class VehicleCreateRequest(BaseModel):
    name: str
    make: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = None
    fuel_type: Optional[str] = None

    @validator('name')
    def validate_name(cls, v):
        if not v or not v.strip():
            raise ValueError('Vehicle name is required')
        if len(v.strip()) > 100:
            raise ValueError('Vehicle name must be 100 characters or less')
        return v.strip()

    @validator('make')
    def validate_make(cls, v):
        if v is not None:
            v = v.strip()
            if len(v) > 50:
                raise ValueError('Make must be 50 characters or less')
            return v if v else None
        return None

    @validator('model')
    def validate_model(cls, v):
        if v is not None:
            v = v.strip()
            if len(v) > 50:
                raise ValueError('Model must be 50 characters or less')
            return v if v else None
        return None

    @validator('year')
    def validate_year(cls, v):
        if v is not None:
            if v < 1900 or v > 2030:
                raise ValueError('Year must be between 1900 and 2030')
        return v

    @validator('fuel_type')
    def validate_fuel_type(cls, v):
        if v is not None:
            v = v.strip()
            if len(v) > 20:
                raise ValueError('Fuel type must be 20 characters or less')
            return v if v else None
        return None


class VehicleUpdateRequest(BaseModel):
    name: Optional[str] = None
    make: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = None
    fuel_type: Optional[str] = None

    @validator('name')
    def validate_name(cls, v):
        if v is not None:
            if not v or not v.strip():
                raise ValueError('Vehicle name cannot be empty')
            if len(v.strip()) > 100:
                raise ValueError('Vehicle name must be 100 characters or less')
            return v.strip()
        return v

    @validator('make')
    def validate_make(cls, v):
        if v is not None:
            v = v.strip()
            if len(v) > 50:
                raise ValueError('Make must be 50 characters or less')
            return v if v else None
        return None

    @validator('model')
    def validate_model(cls, v):
        if v is not None:
            v = v.strip()
            if len(v) > 50:
                raise ValueError('Model must be 50 characters or less')
            return v if v else None
        return None

    @validator('year')
    def validate_year(cls, v):
        if v is not None:
            if v < 1900 or v > 2030:
                raise ValueError('Year must be between 1900 and 2030')
        return v

    @validator('fuel_type')
    def validate_fuel_type(cls, v):
        if v is not None:
            v = v.strip()
            if len(v) > 20:
                raise ValueError('Fuel type must be 20 characters or less')
            return v if v else None
        return None


class VehicleResponse(BaseModel):
    id: int
    user_id: int
    name: str
    make: Optional[str]
    model: Optional[str]
    year: Optional[int]
    fuel_type: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


def require_authenticated_user(request: Request, db: Session = Depends(get_db)) -> User:
    """Dependency to require authenticated user."""
    user = get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="Authentication required")
    return user


def get_user_vehicle(vehicle_id: int, user: User, db: Session) -> Vehicle:
    """Get vehicle by ID ensuring user ownership."""
    vehicle = db.query(Vehicle).filter(
        Vehicle.id == vehicle_id,
        Vehicle.user_id == user.id
    ).first()
    
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    
    return vehicle


@router.get("/", response_model=List[VehicleResponse])
async def get_vehicles(
    user: User = Depends(require_authenticated_user),
    db: Session = Depends(get_db)
):
    """
    Get all vehicles for the current user.
    
    Requirements: 3.2, 8.1
    """
    vehicles = db.query(Vehicle).filter(Vehicle.user_id == user.id).order_by(Vehicle.name).all()
    return [VehicleResponse.from_orm(vehicle) for vehicle in vehicles]


@router.post("/", response_model=VehicleResponse)
async def create_vehicle(
    vehicle_data: VehicleCreateRequest,
    user: User = Depends(require_authenticated_user),
    db: Session = Depends(get_db)
):
    """
    Create a new vehicle for the current user.
    
    Requirements: 3.1, 8.1
    """
    # Check if user already has a vehicle with this name
    existing_vehicle = db.query(Vehicle).filter(
        Vehicle.user_id == user.id,
        Vehicle.name == vehicle_data.name
    ).first()
    
    if existing_vehicle:
        raise HTTPException(
            status_code=400, 
            detail="You already have a vehicle with this name"
        )
    
    # Create new vehicle
    vehicle = Vehicle(
        user_id=user.id,
        name=vehicle_data.name,
        make=vehicle_data.make,
        model=vehicle_data.model,
        year=vehicle_data.year,
        fuel_type=vehicle_data.fuel_type
    )
    
    db.add(vehicle)
    db.commit()
    db.refresh(vehicle)
    
    return VehicleResponse.from_orm(vehicle)


@router.get("/{vehicle_id}", response_model=VehicleResponse)
async def get_vehicle(
    vehicle_id: int,
    user: User = Depends(require_authenticated_user),
    db: Session = Depends(get_db)
):
    """
    Get a specific vehicle by ID.
    
    Requirements: 3.2, 8.1
    """
    vehicle = get_user_vehicle(vehicle_id, user, db)
    return VehicleResponse.from_orm(vehicle)


@router.put("/{vehicle_id}", response_model=VehicleResponse)
async def update_vehicle(
    vehicle_id: int,
    vehicle_data: VehicleUpdateRequest,
    user: User = Depends(require_authenticated_user),
    db: Session = Depends(get_db)
):
    """
    Update a specific vehicle.
    
    Requirements: 3.2, 8.1
    """
    vehicle = get_user_vehicle(vehicle_id, user, db)
    
    # Check for name conflicts if name is being updated
    if vehicle_data.name and vehicle_data.name != vehicle.name:
        existing_vehicle = db.query(Vehicle).filter(
            Vehicle.user_id == user.id,
            Vehicle.name == vehicle_data.name,
            Vehicle.id != vehicle_id
        ).first()
        
        if existing_vehicle:
            raise HTTPException(
                status_code=400,
                detail="You already have a vehicle with this name"
            )
    
    # Update fields that were provided
    update_data = vehicle_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(vehicle, field, value)
    
    db.commit()
    db.refresh(vehicle)
    
    return VehicleResponse.from_orm(vehicle)


@router.delete("/{vehicle_id}")
async def delete_vehicle(
    vehicle_id: int,
    user: User = Depends(require_authenticated_user),
    db: Session = Depends(get_db)
):
    """
    Delete a specific vehicle and all associated fuel entries.
    
    Requirements: 3.3, 8.1
    """
    vehicle = get_user_vehicle(vehicle_id, user, db)
    
    # Get count of associated fuel entries for response
    fuel_entries_count = len(vehicle.fuel_entries)
    
    # Delete vehicle (cascade will handle fuel entries)
    db.delete(vehicle)
    db.commit()
    
    return {
        "message": "Vehicle deleted successfully",
        "deleted_fuel_entries": fuel_entries_count
    }