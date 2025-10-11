"""
Comprehensive input validation utilities.
"""
import re
from datetime import datetime, date
from typing import Optional, Tuple, List, Dict, Any
from decimal import Decimal, InvalidOperation

from .exceptions import ValidationError


def validate_required_field(value: Any, field_name: str) -> None:
    """Validate that a required field is not None or empty."""
    if value is None:
        raise ValidationError(f"{field_name} is required", field=field_name)
    
    if isinstance(value, str) and not value.strip():
        raise ValidationError(f"{field_name} cannot be empty", field=field_name)


def validate_email_format(email: str) -> Tuple[bool, Optional[str]]:
    """
    Validate email format.
    Returns (is_valid, error_message)
    """
    if not email:
        return False, "Email is required"
    
    # Basic email regex pattern
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    if not re.match(pattern, email):
        return False, "Invalid email format"
    
    if len(email) > 255:
        return False, "Email address is too long"
    
    return True, None


def validate_password_strength(password: str) -> Tuple[bool, Optional[str]]:
    """
    Validate password strength requirements.
    Returns (is_valid, error_message)
    """
    if not password:
        return False, "Password is required"
    
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    
    if len(password) > 128:
        return False, "Password is too long"
    
    # Check for at least one letter and one number
    has_letter = re.search(r'[a-zA-Z]', password)
    has_number = re.search(r'\d', password)
    
    if not has_letter:
        return False, "Password must contain at least one letter"
    
    if not has_number:
        return False, "Password must contain at least one number"
    
    return True, None


def validate_string_length(
    value: str, 
    field_name: str, 
    min_length: int = 0, 
    max_length: Optional[int] = None
) -> None:
    """Validate string length constraints."""
    if len(value) < min_length:
        raise ValidationError(
            f"{field_name} must be at least {min_length} characters long",
            field=field_name
        )
    
    if max_length and len(value) > max_length:
        raise ValidationError(
            f"{field_name} must be no more than {max_length} characters long",
            field=field_name
        )


def validate_positive_number(
    value: Any, 
    field_name: str, 
    allow_zero: bool = False
) -> None:
    """Validate that a number is positive."""
    try:
        num_value = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        raise ValidationError(f"{field_name} must be a valid number", field=field_name)
    
    if allow_zero and num_value < 0:
        raise ValidationError(f"{field_name} must be zero or positive", field=field_name)
    elif not allow_zero and num_value <= 0:
        raise ValidationError(f"{field_name} must be positive", field=field_name)


def validate_integer_range(
    value: Any, 
    field_name: str, 
    min_value: Optional[int] = None, 
    max_value: Optional[int] = None
) -> None:
    """Validate integer within a range."""
    try:
        int_value = int(value)
    except (ValueError, TypeError):
        raise ValidationError(f"{field_name} must be a valid integer", field=field_name)
    
    if min_value is not None and int_value < min_value:
        raise ValidationError(
            f"{field_name} must be at least {min_value}",
            field=field_name
        )
    
    if max_value is not None and int_value > max_value:
        raise ValidationError(
            f"{field_name} must be no more than {max_value}",
            field=field_name
        )


def validate_date_not_future(value: Any, field_name: str) -> None:
    """Validate that a date is not in the future."""
    if isinstance(value, str):
        try:
            date_value = datetime.fromisoformat(value.replace('Z', '+00:00')).date()
        except ValueError:
            raise ValidationError(f"{field_name} must be a valid date", field=field_name)
    elif isinstance(value, datetime):
        date_value = value.date()
    elif isinstance(value, date):
        date_value = value
    else:
        raise ValidationError(f"{field_name} must be a valid date", field=field_name)
    
    today = date.today()
    if date_value > today:
        raise ValidationError(f"{field_name} cannot be in the future", field=field_name)


def validate_currency_code(currency: str) -> None:
    """Validate currency code format."""
    validate_required_field(currency, "currency")
    
    if len(currency) != 3:
        raise ValidationError("Currency code must be 3 characters long", field="currency")
    
    if not currency.isupper():
        raise ValidationError("Currency code must be uppercase", field="currency")
    
    # Basic validation - in a real app you might check against a list of valid codes
    if not re.match(r'^[A-Z]{3}$', currency):
        raise ValidationError("Invalid currency code format", field="currency")


def validate_unit_preference(unit: str, field_name: str, valid_units: List[str]) -> None:
    """Validate unit preference against allowed values."""
    validate_required_field(unit, field_name)
    
    if unit not in valid_units:
        raise ValidationError(
            f"{field_name} must be one of: {', '.join(valid_units)}",
            field=field_name
        )


def validate_vehicle_data(data: Dict[str, Any]) -> None:
    """Validate vehicle creation/update data."""
    # Required fields
    validate_required_field(data.get('name'), 'name')
    validate_string_length(data['name'], 'name', min_length=1, max_length=100)
    
    # Optional fields with validation
    if data.get('make'):
        validate_string_length(data['make'], 'make', max_length=50)
    
    if data.get('model'):
        validate_string_length(data['model'], 'model', max_length=50)
    
    if data.get('year'):
        current_year = datetime.now().year
        validate_integer_range(data['year'], 'year', min_value=1900, max_value=current_year + 1)
    
    if data.get('fuel_type'):
        validate_string_length(data['fuel_type'], 'fuel_type', max_length=20)


def validate_fuel_entry_data(data: Dict[str, Any]) -> None:
    """Validate fuel entry creation/update data."""
    # Required fields
    validate_required_field(data.get('vehicle_id'), 'vehicle_id')
    validate_required_field(data.get('date'), 'date')
    validate_required_field(data.get('odometer_reading'), 'odometer_reading')
    validate_required_field(data.get('station_name'), 'station_name')
    validate_required_field(data.get('fuel_brand'), 'fuel_brand')
    validate_required_field(data.get('fuel_grade'), 'fuel_grade')
    validate_required_field(data.get('quantity_liters'), 'quantity_liters')
    validate_required_field(data.get('total_amount'), 'total_amount')
    
    # Validate data types and ranges
    validate_integer_range(data['vehicle_id'], 'vehicle_id', min_value=1)
    validate_date_not_future(data['date'], 'date')
    validate_integer_range(data['odometer_reading'], 'odometer_reading', min_value=0)
    validate_positive_number(data['quantity_liters'], 'quantity_liters')
    validate_positive_number(data['total_amount'], 'total_amount')
    
    # Validate string lengths
    validate_string_length(data['station_name'], 'station_name', min_length=1, max_length=100)
    validate_string_length(data['fuel_brand'], 'fuel_brand', min_length=1, max_length=50)
    validate_string_length(data['fuel_grade'], 'fuel_grade', min_length=1, max_length=30)
    
    # Validate optional notes
    if data.get('notes'):
        validate_string_length(data['notes'], 'notes', max_length=500)


def validate_user_profile_data(data: Dict[str, Any]) -> None:
    """Validate user profile update data."""
    if data.get('display_name'):
        validate_string_length(data['display_name'], 'display_name', max_length=100)
    
    if data.get('preferred_currency'):
        validate_currency_code(data['preferred_currency'])
    
    if data.get('preferred_distance_unit'):
        validate_unit_preference(
            data['preferred_distance_unit'], 
            'preferred_distance_unit', 
            ['km', 'mi']
        )
    
    if data.get('preferred_volume_unit'):
        validate_unit_preference(
            data['preferred_volume_unit'], 
            'preferred_volume_unit', 
            ['L', 'gal']
        )
    
    if data.get('timezone'):
        validate_string_length(data['timezone'], 'timezone', max_length=50)


def validate_pagination_params(page: int, per_page: int) -> None:
    """Validate pagination parameters."""
    validate_integer_range(page, 'page', min_value=1)
    validate_integer_range(per_page, 'per_page', min_value=1, max_value=100)