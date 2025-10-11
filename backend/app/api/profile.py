"""
User profile management API endpoints.
"""
from fastapi import APIRouter, Depends, HTTPException, Request, Response
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field, validator, ConfigDict
from typing import Optional
import csv
import io
from datetime import datetime

from app.database.connection import get_db
from app.models.user import User
from app.models.vehicle import Vehicle
from app.models.fuel_entry import FuelEntry
from app.models.auth_event import AuthEvent
from app.api.auth import get_current_user

router = APIRouter()


# Request/Response models
class ProfileUpdateRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    
    display_name: Optional[str] = Field(None, alias="displayName")
    preferred_currency: Optional[str] = Field(None, alias="preferredCurrency")
    preferred_distance_unit: Optional[str] = Field(None, alias="preferredDistanceUnit")
    preferred_volume_unit: Optional[str] = Field(None, alias="preferredVolumeUnit")
    timezone: Optional[str] = None

    @validator('preferred_currency')
    def validate_currency(cls, v):
        """Validate currency code format."""
        if v is not None:
            if len(v) != 3 or not v.isalpha():
                raise ValueError('Currency code must be a 3-letter alphabetic code (e.g., USD, EUR)')
            return v.upper()
        return v

    @validator('preferred_distance_unit')
    def validate_distance_unit(cls, v):
        """Validate distance unit."""
        if v is not None:
            valid_units = ['km', 'mi']
            if v not in valid_units:
                raise ValueError(f'Distance unit must be one of: {", ".join(valid_units)}')
        return v

    @validator('preferred_volume_unit')
    def validate_volume_unit(cls, v):
        """Validate volume unit."""
        if v is not None:
            valid_units = ['L', 'gal']
            if v not in valid_units:
                raise ValueError(f'Volume unit must be one of: {", ".join(valid_units)}')
        return v

    @validator('timezone')
    def validate_timezone(cls, v):
        """Validate timezone format."""
        if v is not None:
            # Basic validation - should be a reasonable length string
            if len(v) > 50:
                raise ValueError('Timezone string too long')
            # Could add more sophisticated timezone validation here
        return v

    @validator('display_name')
    def validate_display_name(cls, v):
        """Validate display name."""
        if v is not None:
            if len(v.strip()) == 0:
                raise ValueError('Display name cannot be empty')
            if len(v) > 100:
                raise ValueError('Display name cannot exceed 100 characters')
            return v.strip()
        return v


class ProfileResponse(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True,
        # This ensures aliases are used in JSON serialization
        ser_json_by_alias=True
    )
    
    id: int
    email: str
    display_name: Optional[str] = Field(None, alias="displayName")
    preferred_currency: str = Field(alias="preferredCurrency")
    preferred_distance_unit: str = Field(alias="preferredDistanceUnit")
    preferred_volume_unit: str = Field(alias="preferredVolumeUnit")
    timezone: Optional[str] = None


@router.get("", response_model=ProfileResponse)
async def get_profile(
    request: Request,
    db: Session = Depends(get_db)
):
    """
    Get current user's profile information.
    
    Requirements: 2.1
    """
    user = get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    return ProfileResponse.from_orm(user)


@router.put("", response_model=ProfileResponse)
async def update_profile(
    profile_data: ProfileUpdateRequest,
    request: Request,
    db: Session = Depends(get_db)
):
    """
    Update current user's profile information.
    
    Requirements: 2.1, 2.2
    """
    user = get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    # Update only provided fields
    update_data = profile_data.dict(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(user, field, value)
    
    db.commit()
    db.refresh(user)
    
    return ProfileResponse.from_orm(user)


@router.delete("")
async def delete_profile(
    request: Request,
    db: Session = Depends(get_db)
):
    """
    Delete current user's account and all associated data.
    
    Requirements: 8.4, 8.5
    """
    user = get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    # Delete user (cascade will handle related data)
    db.delete(user)
    db.commit()
    
    return {"message": "Account deleted successfully"}


@router.get("/export")
async def export_profile_data(
    request: Request,
    db: Session = Depends(get_db)
):
    """
    Export user's data in CSV format for GDPR compliance.
    
    Requirements: 8.5
    """
    user = get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    # Create CSV content with all user data
    output = io.StringIO()
    
    # Export user profile data
    output.write("=== USER PROFILE ===\n")
    profile_writer = csv.writer(output)
    profile_writer.writerow(["Field", "Value"])
    profile_writer.writerow(["ID", user.id])
    profile_writer.writerow(["Email", user.email])
    profile_writer.writerow(["Display Name", user.display_name or ""])
    profile_writer.writerow(["Preferred Currency", user.preferred_currency])
    profile_writer.writerow(["Preferred Distance Unit", user.preferred_distance_unit])
    profile_writer.writerow(["Preferred Volume Unit", user.preferred_volume_unit])
    profile_writer.writerow(["Timezone", user.timezone or ""])
    profile_writer.writerow(["Created At", user.created_at.isoformat() if user.created_at else ""])
    profile_writer.writerow(["Updated At", user.updated_at.isoformat() if user.updated_at else ""])
    output.write("\n")
    
    # Export vehicles data
    vehicles = db.query(Vehicle).filter(Vehicle.user_id == user.id).all()
    output.write("=== VEHICLES ===\n")
    if vehicles:
        vehicle_writer = csv.writer(output)
        vehicle_writer.writerow(["ID", "Name", "Make", "Model", "Year", "Fuel Type", "Created At", "Updated At"])
        for vehicle in vehicles:
            vehicle_writer.writerow([
                vehicle.id,
                vehicle.name,
                vehicle.make or "",
                vehicle.model or "",
                vehicle.year or "",
                vehicle.fuel_type or "",
                vehicle.created_at.isoformat() if vehicle.created_at else "",
                vehicle.updated_at.isoformat() if vehicle.updated_at else ""
            ])
    else:
        output.write("No vehicles found\n")
    output.write("\n")
    
    # Export fuel entries data
    fuel_entries = db.query(FuelEntry).filter(FuelEntry.user_id == user.id).order_by(FuelEntry.date.desc()).all()
    output.write("=== FUEL ENTRIES ===\n")
    if fuel_entries:
        fuel_writer = csv.writer(output)
        fuel_writer.writerow([
            "ID", "Vehicle ID", "Date", "Odometer Reading", "Station Name", 
            "Fuel Brand", "Fuel Grade", "Quantity (Liters)", "Total Amount", 
            "Notes", "Created At", "Updated At"
        ])
        for entry in fuel_entries:
            fuel_writer.writerow([
                entry.id,
                entry.vehicle_id,
                entry.date.isoformat() if entry.date else "",
                entry.odometer_reading,
                entry.station_name,
                entry.fuel_brand,
                entry.fuel_grade,
                float(entry.quantity_liters) if entry.quantity_liters else "",
                float(entry.total_amount) if entry.total_amount else "",
                entry.notes or "",
                entry.created_at.isoformat() if entry.created_at else "",
                entry.updated_at.isoformat() if entry.updated_at else ""
            ])
    else:
        output.write("No fuel entries found\n")
    output.write("\n")
    
    # Export authentication events
    auth_events = db.query(AuthEvent).filter(AuthEvent.user_id == user.id).order_by(AuthEvent.created_at.desc()).limit(100).all()
    output.write("=== AUTHENTICATION EVENTS (Last 100) ===\n")
    if auth_events:
        auth_writer = csv.writer(output)
        auth_writer.writerow(["ID", "Event Type", "IP Address", "User Agent", "Created At"])
        for event in auth_events:
            auth_writer.writerow([
                event.id,
                event.event_type,
                event.ip_address or "",
                event.user_agent or "",
                event.created_at.isoformat() if event.created_at else ""
            ])
    else:
        output.write("No authentication events found\n")
    
    # Generate filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"fuel_tracker_export_{timestamp}.csv"
    
    # Return CSV as downloadable file
    csv_content = output.getvalue()
    output.close()
    
    return Response(
        content=csv_content,
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )