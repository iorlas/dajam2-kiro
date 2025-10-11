"""
User profile management API endpoints.
"""
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field, validator, ConfigDict
from typing import Optional

from app.database.connection import get_db
from app.models.user import User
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
    
    # For now, return basic user data
    # This will be expanded when we implement vehicles and fuel entries
    export_data = {
        "user_profile": {
            "id": user.id,
            "email": user.email,
            "display_name": user.display_name,
            "preferred_currency": user.preferred_currency,
            "preferred_distance_unit": user.preferred_distance_unit,
            "preferred_volume_unit": user.preferred_volume_unit,
            "timezone": user.timezone,
            "created_at": user.created_at.isoformat() if user.created_at else None,
            "updated_at": user.updated_at.isoformat() if user.updated_at else None
        }
    }
    
    return export_data