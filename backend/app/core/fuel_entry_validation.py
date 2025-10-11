"""
Fuel entry validation functions.

This module contains validation logic for fuel entries including:
- Odometer reading validation against previous entries
- Positive quantity and amount validation
- Date validation to prevent future dates
"""
from datetime import date, datetime
from decimal import Decimal
from typing import Optional, Dict, Any, List
from sqlalchemy.orm import Session
from sqlalchemy import and_, desc

from ..models.fuel_entry import FuelEntry


class FuelEntryValidationError(Exception):
    """Custom exception for fuel entry validation errors."""
    
    def __init__(self, field: str, message: str):
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


def validate_odometer_reading(
    session: Session,
    vehicle_id: int,
    odometer_reading: int,
    entry_date: date,
    exclude_entry_id: Optional[int] = None
) -> None:
    """
    Validate odometer reading against previous entries for the same vehicle.
    
    Args:
        session: Database session
        vehicle_id: ID of the vehicle
        odometer_reading: New odometer reading to validate
        entry_date: Date of the entry
        exclude_entry_id: Entry ID to exclude from validation (for updates)
        
    Raises:
        FuelEntryValidationError: If odometer reading is invalid
    """
    if odometer_reading <= 0:
        raise FuelEntryValidationError(
            "odometer_reading", 
            "Odometer reading must be positive"
        )
    
    # Find the most recent entry before this date for the same vehicle
    query = session.query(FuelEntry).filter(
        and_(
            FuelEntry.vehicle_id == vehicle_id,
            FuelEntry.date <= entry_date
        )
    )
    
    # Exclude current entry if updating
    if exclude_entry_id:
        query = query.filter(FuelEntry.id != exclude_entry_id)
    
    previous_entry = query.order_by(desc(FuelEntry.date), desc(FuelEntry.id)).first()
    
    if previous_entry and odometer_reading <= previous_entry.odometer_reading:
        raise FuelEntryValidationError(
            "odometer_reading",
            f"Odometer reading ({odometer_reading}) must be greater than "
            f"previous reading ({previous_entry.odometer_reading}) from {previous_entry.date}"
        )
    
    # Find the next entry after this date for the same vehicle
    query = session.query(FuelEntry).filter(
        and_(
            FuelEntry.vehicle_id == vehicle_id,
            FuelEntry.date >= entry_date
        )
    )
    
    # Exclude current entry if updating
    if exclude_entry_id:
        query = query.filter(FuelEntry.id != exclude_entry_id)
    
    next_entry = query.order_by(FuelEntry.date, FuelEntry.id).first()
    
    if next_entry and odometer_reading >= next_entry.odometer_reading:
        raise FuelEntryValidationError(
            "odometer_reading",
            f"Odometer reading ({odometer_reading}) must be less than "
            f"next reading ({next_entry.odometer_reading}) from {next_entry.date}"
        )


def validate_positive_values(quantity_liters: Decimal, total_amount: Decimal) -> List[Dict[str, str]]:
    """
    Validate that quantity and total amount are positive values.
    
    Args:
        quantity_liters: Fuel quantity in liters
        total_amount: Total cost amount
        
    Returns:
        List of validation errors (empty if valid)
    """
    errors = []
    
    if quantity_liters <= 0:
        errors.append({
            "field": "quantity_liters",
            "message": "Fuel quantity must be greater than zero"
        })
    
    if total_amount <= 0:
        errors.append({
            "field": "total_amount", 
            "message": "Total amount must be greater than zero"
        })
    
    return errors


def validate_entry_date(entry_date: date) -> None:
    """
    Validate that the entry date is not in the future.
    
    Args:
        entry_date: Date of the fuel entry
        
    Raises:
        FuelEntryValidationError: If date is in the future
    """
    today = date.today()
    if entry_date > today:
        raise FuelEntryValidationError(
            "date",
            f"Entry date ({entry_date}) cannot be in the future (today is {today})"
        )


def validate_string_fields(
    station_name: str,
    fuel_brand: str,
    fuel_grade: str
) -> None:
    """
    Validate required string fields are not empty.
    
    Args:
        station_name: Name of the fuel station
        fuel_brand: Brand of fuel
        fuel_grade: Grade of fuel
        
    Raises:
        FuelEntryValidationError: If any required field is empty
    """
    if not station_name or not station_name.strip():
        raise FuelEntryValidationError(
            "station_name",
            "Station name is required"
        )
    
    if not fuel_brand or not fuel_brand.strip():
        raise FuelEntryValidationError(
            "fuel_brand",
            "Fuel brand is required"
        )
    
    if not fuel_grade or not fuel_grade.strip():
        raise FuelEntryValidationError(
            "fuel_grade",
            "Fuel grade is required"
        )


def validate_fuel_entry_data(
    session: Session,
    vehicle_id: int,
    entry_date: date,
    odometer_reading: int,
    station_name: str,
    fuel_brand: str,
    fuel_grade: str,
    quantity_liters: Decimal,
    total_amount: Decimal,
    exclude_entry_id: Optional[int] = None
) -> List[Dict[str, str]]:
    """
    Comprehensive validation for fuel entry data.
    
    Args:
        session: Database session
        vehicle_id: ID of the vehicle
        entry_date: Date of the entry
        odometer_reading: Odometer reading
        station_name: Name of the fuel station
        fuel_brand: Brand of fuel
        fuel_grade: Grade of fuel
        quantity_liters: Fuel quantity in liters
        total_amount: Total cost amount
        exclude_entry_id: Entry ID to exclude from validation (for updates)
        
    Returns:
        List of validation errors (empty if valid)
    """
    errors = []
    
    try:
        validate_entry_date(entry_date)
    except FuelEntryValidationError as e:
        errors.append({"field": e.field, "message": e.message})
    
    positive_value_errors = validate_positive_values(quantity_liters, total_amount)
    errors.extend(positive_value_errors)
    
    try:
        validate_string_fields(station_name, fuel_brand, fuel_grade)
    except FuelEntryValidationError as e:
        errors.append({"field": e.field, "message": e.message})
    
    try:
        validate_odometer_reading(
            session, vehicle_id, odometer_reading, entry_date, exclude_entry_id
        )
    except FuelEntryValidationError as e:
        errors.append({"field": e.field, "message": e.message})
    
    return errors