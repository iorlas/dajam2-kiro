"""
Fuel entry API endpoints.

This module provides CRUD operations for fuel entries with:
- Comprehensive validation using the validation module
- Filtering by date range, brand, grade, station, and vehicle
- Sorting by date, odometer, station, brand, grade
- Pagination for large datasets
"""
from datetime import date, datetime
from decimal import Decimal
from typing import Optional, List, Dict, Any
from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import and_, or_, desc, asc
from pydantic import BaseModel, Field, validator

from ..database.connection import get_db
from .auth import get_current_user
from ..core.fuel_entry_validation import validate_fuel_entry_data
from ..models.user import User
from ..models.vehicle import Vehicle
from ..models.fuel_entry import FuelEntry


router = APIRouter(tags=["fuel-entries"])


def require_authenticated_user(request: Request, db: Session = Depends(get_db)) -> User:
    """Dependency to require authenticated user."""
    user = get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="Authentication required")
    return user


# Pydantic models for request/response
class FuelEntryCreate(BaseModel):
    """Request model for creating a fuel entry."""
    vehicle_id: int
    date: date
    odometer_reading: int = Field(gt=0, description="Odometer reading must be positive")
    station_name: str = Field(min_length=1, max_length=100, description="Station name is required")
    fuel_brand: str = Field(min_length=1, max_length=50, description="Fuel brand is required")
    fuel_grade: str = Field(min_length=1, max_length=30, description="Fuel grade is required")
    quantity_liters: Decimal = Field(gt=0, max_digits=8, decimal_places=3, description="Quantity must be positive")
    total_amount: Decimal = Field(gt=0, max_digits=10, decimal_places=2, description="Total amount must be positive")
    notes: Optional[str] = Field(None, max_length=1000, description="Optional notes")

    @validator('date')
    def validate_date_not_future(cls, v):
        if v > date.today():
            raise ValueError('Entry date cannot be in the future')
        return v

    class Config:
        json_encoders = {
            Decimal: str
        }


class FuelEntryUpdate(BaseModel):
    """Request model for updating a fuel entry."""
    vehicle_id: Optional[int] = None
    date: Optional[date] = None
    odometer_reading: Optional[int] = Field(None, gt=0, description="Odometer reading must be positive")
    station_name: Optional[str] = Field(None, min_length=1, max_length=100)
    fuel_brand: Optional[str] = Field(None, min_length=1, max_length=50)
    fuel_grade: Optional[str] = Field(None, min_length=1, max_length=30)
    quantity_liters: Optional[Decimal] = Field(None, gt=0, max_digits=8, decimal_places=3)
    total_amount: Optional[Decimal] = Field(None, gt=0, max_digits=10, decimal_places=2)
    notes: Optional[str] = Field(None, max_length=1000)

    @validator('date')
    def validate_date_not_future(cls, v):
        if v and v > date.today():
            raise ValueError('Entry date cannot be in the future')
        return v

    class Config:
        json_encoders = {
            Decimal: str
        }


class FuelEntryResponse(BaseModel):
    """Response model for fuel entry data."""
    id: int
    vehicle_id: int
    vehicle_name: str
    date: date
    odometer_reading: int
    station_name: str
    fuel_brand: str
    fuel_grade: str
    quantity_liters: Decimal
    total_amount: Decimal
    notes: Optional[str]
    unit_price: Decimal
    distance_since_last: Optional[int]
    consumption_l100km: Optional[Decimal]
    cost_per_km: Optional[Decimal]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {
            Decimal: str
        }


class FuelEntryListResponse(BaseModel):
    """Response model for paginated fuel entry list."""
    entries: List[FuelEntryResponse]
    total_count: int
    page: int
    page_size: int
    total_pages: int


class ValidationErrorResponse(BaseModel):
    """Response model for validation errors."""
    errors: List[Dict[str, str]]


def calculate_entry_metrics(entry: FuelEntry, previous_entry: Optional[FuelEntry]) -> Dict[str, Any]:
    """Calculate metrics for a fuel entry."""
    metrics = {
        "unit_price": entry.total_amount / entry.quantity_liters,
        "distance_since_last": None,
        "consumption_l100km": None,
        "cost_per_km": None
    }
    
    if previous_entry:
        distance = entry.odometer_reading - previous_entry.odometer_reading
        metrics["distance_since_last"] = distance
        
        if distance > 0:
            # L/100km consumption
            metrics["consumption_l100km"] = (entry.quantity_liters / distance) * 100
            # Cost per km
            metrics["cost_per_km"] = entry.total_amount / distance
    
    return metrics


def get_previous_entry(session: Session, user_id: int, vehicle_id: int, entry_date: date, exclude_id: Optional[int] = None) -> Optional[FuelEntry]:
    """Get the previous fuel entry for a vehicle before the given date."""
    query = session.query(FuelEntry).filter(
        and_(
            FuelEntry.user_id == user_id,
            FuelEntry.vehicle_id == vehicle_id,
            FuelEntry.date <= entry_date
        )
    )
    
    if exclude_id:
        query = query.filter(FuelEntry.id != exclude_id)
    
    return query.order_by(desc(FuelEntry.date), desc(FuelEntry.id)).first()


@router.post("/", response_model=FuelEntryResponse, status_code=201)
def create_fuel_entry(
    entry_data: FuelEntryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_authenticated_user)
):
    """Create a new fuel entry with comprehensive validation."""
    
    # Verify vehicle belongs to user
    vehicle = db.query(Vehicle).filter(
        and_(Vehicle.id == entry_data.vehicle_id, Vehicle.user_id == current_user.id)
    ).first()
    
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    
    # Validate fuel entry data
    validation_errors = validate_fuel_entry_data(
        session=db,
        vehicle_id=entry_data.vehicle_id,
        entry_date=entry_data.date,
        odometer_reading=entry_data.odometer_reading,
        station_name=entry_data.station_name,
        fuel_brand=entry_data.fuel_brand,
        fuel_grade=entry_data.fuel_grade,
        quantity_liters=entry_data.quantity_liters,
        total_amount=entry_data.total_amount
    )
    
    if validation_errors:
        raise HTTPException(status_code=422, detail={"errors": validation_errors})
    
    # Create fuel entry
    fuel_entry = FuelEntry(
        user_id=current_user.id,
        vehicle_id=entry_data.vehicle_id,
        date=entry_data.date,
        odometer_reading=entry_data.odometer_reading,
        station_name=entry_data.station_name,
        fuel_brand=entry_data.fuel_brand,
        fuel_grade=entry_data.fuel_grade,
        quantity_liters=entry_data.quantity_liters,
        total_amount=entry_data.total_amount,
        notes=entry_data.notes
    )
    
    db.add(fuel_entry)
    db.commit()
    db.refresh(fuel_entry)
    
    # Calculate metrics
    previous_entry = get_previous_entry(db, current_user.id, entry_data.vehicle_id, entry_data.date, fuel_entry.id)
    metrics = calculate_entry_metrics(fuel_entry, previous_entry)
    
    # Build response
    response_data = FuelEntryResponse(
        id=fuel_entry.id,
        vehicle_id=fuel_entry.vehicle_id,
        vehicle_name=vehicle.name,
        date=fuel_entry.date,
        odometer_reading=fuel_entry.odometer_reading,
        station_name=fuel_entry.station_name,
        fuel_brand=fuel_entry.fuel_brand,
        fuel_grade=fuel_entry.fuel_grade,
        quantity_liters=fuel_entry.quantity_liters,
        total_amount=fuel_entry.total_amount,
        notes=fuel_entry.notes,
        unit_price=metrics["unit_price"],
        distance_since_last=metrics["distance_since_last"],
        consumption_l100km=metrics["consumption_l100km"],
        cost_per_km=metrics["cost_per_km"],
        created_at=fuel_entry.created_at,
        updated_at=fuel_entry.updated_at
    )
    
    return response_data


@router.get("/", response_model=FuelEntryListResponse)
def list_fuel_entries(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_authenticated_user),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(25, ge=1, le=100, description="Items per page"),
    vehicle_id: Optional[int] = Query(None, description="Filter by vehicle ID"),
    date_from: Optional[date] = Query(None, description="Filter entries from this date"),
    date_to: Optional[date] = Query(None, description="Filter entries to this date"),
    station_name: Optional[str] = Query(None, description="Filter by station name (partial match)"),
    fuel_brand: Optional[str] = Query(None, description="Filter by fuel brand (partial match)"),
    fuel_grade: Optional[str] = Query(None, description="Filter by fuel grade (partial match)"),
    sort_by: str = Query("date", regex="^(date|odometer_reading|station_name|fuel_brand|fuel_grade)$", description="Sort field"),
    sort_order: str = Query("desc", regex="^(asc|desc)$", description="Sort order")
):
    """List fuel entries with filtering, sorting, and pagination."""
    
    # Build base query
    query = db.query(FuelEntry).options(joinedload(FuelEntry.vehicle)).filter(
        FuelEntry.user_id == current_user.id
    )
    
    # Apply filters
    if vehicle_id:
        # Verify vehicle belongs to user
        vehicle = db.query(Vehicle).filter(
            and_(Vehicle.id == vehicle_id, Vehicle.user_id == current_user.id)
        ).first()
        if not vehicle:
            raise HTTPException(status_code=404, detail="Vehicle not found")
        query = query.filter(FuelEntry.vehicle_id == vehicle_id)
    
    if date_from:
        query = query.filter(FuelEntry.date >= date_from)
    
    if date_to:
        query = query.filter(FuelEntry.date <= date_to)
    
    if station_name:
        query = query.filter(FuelEntry.station_name.ilike(f"%{station_name}%"))
    
    if fuel_brand:
        query = query.filter(FuelEntry.fuel_brand.ilike(f"%{fuel_brand}%"))
    
    if fuel_grade:
        query = query.filter(FuelEntry.fuel_grade.ilike(f"%{fuel_grade}%"))
    
    # Apply sorting
    sort_column = getattr(FuelEntry, sort_by)
    if sort_order == "desc":
        query = query.order_by(desc(sort_column))
    else:
        query = query.order_by(asc(sort_column))
    
    # Add secondary sort by ID for consistent ordering
    query = query.order_by(desc(FuelEntry.id))
    
    # Get total count
    total_count = query.count()
    
    # Apply pagination
    offset = (page - 1) * page_size
    entries = query.offset(offset).limit(page_size).all()
    
    # Calculate metrics for each entry
    response_entries = []
    for entry in entries:
        previous_entry = get_previous_entry(db, current_user.id, entry.vehicle_id, entry.date, entry.id)
        metrics = calculate_entry_metrics(entry, previous_entry)
        
        response_entries.append(FuelEntryResponse(
            id=entry.id,
            vehicle_id=entry.vehicle_id,
            vehicle_name=entry.vehicle.name,
            date=entry.date,
            odometer_reading=entry.odometer_reading,
            station_name=entry.station_name,
            fuel_brand=entry.fuel_brand,
            fuel_grade=entry.fuel_grade,
            quantity_liters=entry.quantity_liters,
            total_amount=entry.total_amount,
            notes=entry.notes,
            unit_price=metrics["unit_price"],
            distance_since_last=metrics["distance_since_last"],
            consumption_l100km=metrics["consumption_l100km"],
            cost_per_km=metrics["cost_per_km"],
            created_at=entry.created_at,
            updated_at=entry.updated_at
        ))
    
    total_pages = (total_count + page_size - 1) // page_size
    
    return FuelEntryListResponse(
        entries=response_entries,
        total_count=total_count,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )


@router.get("/{entry_id}", response_model=FuelEntryResponse)
def get_fuel_entry(
    entry_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_authenticated_user)
):
    """Get a specific fuel entry by ID."""
    
    entry = db.query(FuelEntry).options(joinedload(FuelEntry.vehicle)).filter(
        and_(FuelEntry.id == entry_id, FuelEntry.user_id == current_user.id)
    ).first()
    
    if not entry:
        raise HTTPException(status_code=404, detail="Fuel entry not found")
    
    # Calculate metrics
    previous_entry = get_previous_entry(db, current_user.id, entry.vehicle_id, entry.date, entry.id)
    metrics = calculate_entry_metrics(entry, previous_entry)
    
    return FuelEntryResponse(
        id=entry.id,
        vehicle_id=entry.vehicle_id,
        vehicle_name=entry.vehicle.name,
        date=entry.date,
        odometer_reading=entry.odometer_reading,
        station_name=entry.station_name,
        fuel_brand=entry.fuel_brand,
        fuel_grade=entry.fuel_grade,
        quantity_liters=entry.quantity_liters,
        total_amount=entry.total_amount,
        notes=entry.notes,
        unit_price=metrics["unit_price"],
        distance_since_last=metrics["distance_since_last"],
        consumption_l100km=metrics["consumption_l100km"],
        cost_per_km=metrics["cost_per_km"],
        created_at=entry.created_at,
        updated_at=entry.updated_at
    )


@router.put("/{entry_id}", response_model=FuelEntryResponse)
def update_fuel_entry(
    entry_id: int,
    entry_data: FuelEntryUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_authenticated_user)
):
    """Update a fuel entry with validation."""
    
    # Get existing entry
    entry = db.query(FuelEntry).options(joinedload(FuelEntry.vehicle)).filter(
        and_(FuelEntry.id == entry_id, FuelEntry.user_id == current_user.id)
    ).first()
    
    if not entry:
        raise HTTPException(status_code=404, detail="Fuel entry not found")
    
    # Prepare updated data
    update_data = entry_data.dict(exclude_unset=True)
    
    if not update_data:
        raise HTTPException(status_code=422, detail="No data provided for update")
    
    # If vehicle_id is being changed, verify new vehicle belongs to user
    if "vehicle_id" in update_data:
        vehicle = db.query(Vehicle).filter(
            and_(Vehicle.id == update_data["vehicle_id"], Vehicle.user_id == current_user.id)
        ).first()
        if not vehicle:
            raise HTTPException(status_code=404, detail="Vehicle not found")
    
    # Merge current data with updates for validation
    validation_data = {
        "vehicle_id": update_data.get("vehicle_id", entry.vehicle_id),
        "date": update_data.get("date", entry.date),
        "odometer_reading": update_data.get("odometer_reading", entry.odometer_reading),
        "station_name": update_data.get("station_name", entry.station_name),
        "fuel_brand": update_data.get("fuel_brand", entry.fuel_brand),
        "fuel_grade": update_data.get("fuel_grade", entry.fuel_grade),
        "quantity_liters": update_data.get("quantity_liters", entry.quantity_liters),
        "total_amount": update_data.get("total_amount", entry.total_amount)
    }
    
    # Validate updated data
    validation_errors = validate_fuel_entry_data(
        session=db,
        vehicle_id=validation_data["vehicle_id"],
        entry_date=validation_data["date"],
        odometer_reading=validation_data["odometer_reading"],
        station_name=validation_data["station_name"],
        fuel_brand=validation_data["fuel_brand"],
        fuel_grade=validation_data["fuel_grade"],
        quantity_liters=validation_data["quantity_liters"],
        total_amount=validation_data["total_amount"],
        exclude_entry_id=entry_id
    )
    
    if validation_errors:
        raise HTTPException(status_code=422, detail={"errors": validation_errors})
    
    # Update entry
    for field, value in update_data.items():
        setattr(entry, field, value)
    
    db.commit()
    db.refresh(entry)
    
    # Calculate metrics
    previous_entry = get_previous_entry(db, current_user.id, entry.vehicle_id, entry.date, entry.id)
    metrics = calculate_entry_metrics(entry, previous_entry)
    
    return FuelEntryResponse(
        id=entry.id,
        vehicle_id=entry.vehicle_id,
        vehicle_name=entry.vehicle.name,
        date=entry.date,
        odometer_reading=entry.odometer_reading,
        station_name=entry.station_name,
        fuel_brand=entry.fuel_brand,
        fuel_grade=entry.fuel_grade,
        quantity_liters=entry.quantity_liters,
        total_amount=entry.total_amount,
        notes=entry.notes,
        unit_price=metrics["unit_price"],
        distance_since_last=metrics["distance_since_last"],
        consumption_l100km=metrics["consumption_l100km"],
        cost_per_km=metrics["cost_per_km"],
        created_at=entry.created_at,
        updated_at=entry.updated_at
    )


@router.delete("/{entry_id}", status_code=204)
def delete_fuel_entry(
    entry_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_authenticated_user)
):
    """Delete a fuel entry."""
    
    entry = db.query(FuelEntry).filter(
        and_(FuelEntry.id == entry_id, FuelEntry.user_id == current_user.id)
    ).first()
    
    if not entry:
        raise HTTPException(status_code=404, detail="Fuel entry not found")
    
    db.delete(entry)
    db.commit()
    
    return None