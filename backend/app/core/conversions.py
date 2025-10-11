"""
Unit conversion utilities for metric/imperial conversions and formatting.
"""
from typing import Optional, Dict, Any
import locale
from decimal import Decimal, ROUND_HALF_UP


# Conversion constants as specified in requirements
LITERS_PER_GALLON = Decimal('3.78541')
KM_PER_MILE = Decimal('1.60934')


class UnitConverter:
    """Utility class for unit conversions and formatting."""
    
    @staticmethod
    def liters_to_gallons(liters: float) -> float:
        """
        Convert liters to US gallons.
        
        Requirements: 2.4
        """
        if liters is None:
            return None
        return float(Decimal(str(liters)) / LITERS_PER_GALLON)
    
    @staticmethod
    def gallons_to_liters(gallons: float) -> float:
        """
        Convert US gallons to liters.
        
        Requirements: 2.4
        """
        if gallons is None:
            return None
        return float(Decimal(str(gallons)) * LITERS_PER_GALLON)
    
    @staticmethod
    def km_to_miles(km: float) -> float:
        """
        Convert kilometers to miles.
        
        Requirements: 2.4
        """
        if km is None:
            return None
        return float(Decimal(str(km)) / KM_PER_MILE)
    
    @staticmethod
    def miles_to_km(miles: float) -> float:
        """
        Convert miles to kilometers.
        
        Requirements: 2.4
        """
        if miles is None:
            return None
        return float(Decimal(str(miles)) * KM_PER_MILE)
    
    @staticmethod
    def l_per_100km_to_mpg(l_per_100km: float) -> float:
        """
        Convert L/100km to MPG (US gallons).
        
        Formula: MPG = 235.214583 / (L/100km)
        
        Requirements: 5.4
        """
        if l_per_100km is None or l_per_100km <= 0:
            return None
        
        # Convert L/100km to MPG
        # 100 km = 62.1371 miles, 1 L = 0.264172 gallons
        # MPG = (100 km / L/100km) * (62.1371 miles / 100 km) * (1 / 0.264172 gallons/L)
        conversion_factor = Decimal('235.214583')
        return float(conversion_factor / Decimal(str(l_per_100km)))
    
    @staticmethod
    def mpg_to_l_per_100km(mpg: float) -> float:
        """
        Convert MPG (US gallons) to L/100km.
        
        Requirements: 5.4
        """
        if mpg is None or mpg <= 0:
            return None
        
        conversion_factor = Decimal('235.214583')
        return float(conversion_factor / Decimal(str(mpg)))
    
    @staticmethod
    def convert_distance(value: float, from_unit: str, to_unit: str) -> float:
        """
        Convert distance between units.
        
        Args:
            value: Distance value to convert
            from_unit: Source unit ('km' or 'mi')
            to_unit: Target unit ('km' or 'mi')
        
        Returns:
            Converted distance value
        """
        if value is None:
            return None
        
        if from_unit == to_unit:
            return value
        
        if from_unit == 'km' and to_unit == 'mi':
            return UnitConverter.km_to_miles(value)
        elif from_unit == 'mi' and to_unit == 'km':
            return UnitConverter.miles_to_km(value)
        else:
            raise ValueError(f"Unsupported distance conversion: {from_unit} to {to_unit}")
    
    @staticmethod
    def convert_volume(value: float, from_unit: str, to_unit: str) -> float:
        """
        Convert volume between units.
        
        Args:
            value: Volume value to convert
            from_unit: Source unit ('L' or 'gal')
            to_unit: Target unit ('L' or 'gal')
        
        Returns:
            Converted volume value
        """
        if value is None:
            return None
        
        if from_unit == to_unit:
            return value
        
        if from_unit == 'L' and to_unit == 'gal':
            return UnitConverter.liters_to_gallons(value)
        elif from_unit == 'gal' and to_unit == 'L':
            return UnitConverter.gallons_to_liters(value)
        else:
            raise ValueError(f"Unsupported volume conversion: {from_unit} to {to_unit}")


class NumberFormatter:
    """Utility class for number and currency formatting."""
    
    @staticmethod
    def format_currency(amount: float, currency_code: str = 'USD', decimal_places: int = 2) -> str:
        """
        Format currency amount with locale-aware formatting.
        
        Requirements: 2.3
        """
        if amount is None:
            return None
        
        # Round to specified decimal places
        rounded_amount = float(Decimal(str(amount)).quantize(
            Decimal('0.01') if decimal_places == 2 else Decimal('0.001'),
            rounding=ROUND_HALF_UP
        ))
        
        # Basic currency formatting (can be enhanced with locale support)
        currency_symbols = {
            'USD': '$',
            'EUR': '€',
            'GBP': '£',
            'CAD': 'C$',
            'AUD': 'A$',
            'JPY': '¥'
        }
        
        symbol = currency_symbols.get(currency_code, currency_code)
        
        if decimal_places == 2:
            return f"{symbol}{rounded_amount:.2f}"
        else:
            return f"{symbol}{rounded_amount:.3f}"
    
    @staticmethod
    def format_distance(distance: float, unit: str, decimal_places: int = 0) -> str:
        """
        Format distance with appropriate decimal places.
        
        Requirements: 5.8
        """
        if distance is None:
            return None
        
        if decimal_places == 0:
            return f"{int(round(distance))} {unit}"
        else:
            return f"{distance:.{decimal_places}f} {unit}"
    
    @staticmethod
    def format_volume(volume: float, unit: str, decimal_places: int = 1) -> str:
        """
        Format volume with appropriate decimal places.
        
        Requirements: 5.6, 5.7
        """
        if volume is None:
            return None
        
        return f"{volume:.{decimal_places}f} {unit}"
    
    @staticmethod
    def format_consumption(consumption: float, unit_system: str) -> str:
        """
        Format fuel consumption with appropriate units and decimal places.
        
        Requirements: 5.6, 5.7
        """
        if consumption is None:
            return None
        
        if unit_system == 'metric':
            return f"{consumption:.1f} L/100km"
        else:  # imperial
            return f"{consumption:.1f} MPG"
    
    @staticmethod
    def format_unit_price(price: float, volume_unit: str, currency_code: str = 'USD') -> str:
        """
        Format unit price (price per liter/gallon).
        
        Requirements: 5.7
        """
        if price is None:
            return None
        
        formatted_price = NumberFormatter.format_currency(price, currency_code, decimal_places=3)
        return f"{formatted_price}/{volume_unit}"
    
    @staticmethod
    def format_cost_per_distance(cost: float, distance_unit: str, currency_code: str = 'USD') -> str:
        """
        Format cost per distance (cost per km/mile).
        
        Requirements: 5.5
        """
        if cost is None:
            return None
        
        formatted_cost = NumberFormatter.format_currency(cost, currency_code, decimal_places=3)
        return f"{formatted_cost}/{distance_unit}"


def get_user_display_values(
    value: float,
    value_type: str,
    user_preferences: Dict[str, Any],
    source_units: Optional[Dict[str, str]] = None
) -> Dict[str, Any]:
    """
    Convert and format values according to user preferences.
    
    Args:
        value: The numeric value to convert and format
        value_type: Type of value ('distance', 'volume', 'consumption', 'unit_price', 'cost_per_distance')
        user_preferences: User's unit preferences
        source_units: Source units if different from canonical (km, L)
    
    Returns:
        Dictionary with converted value and formatted display string
    
    Requirements: 2.2, 2.3, 2.4
    """
    if value is None:
        return {"value": None, "display": None}
    
    # Default source units (canonical format)
    default_source = {"distance": "km", "volume": "L"}
    source_units = source_units or default_source
    
    user_distance_unit = user_preferences.get('preferred_distance_unit', 'km')
    user_volume_unit = user_preferences.get('preferred_volume_unit', 'L')
    user_currency = user_preferences.get('preferred_currency', 'USD')
    
    if value_type == 'distance':
        source_unit = source_units.get('distance', 'km')
        converted_value = UnitConverter.convert_distance(value, source_unit, user_distance_unit)
        display = NumberFormatter.format_distance(converted_value, user_distance_unit)
        
    elif value_type == 'volume':
        source_unit = source_units.get('volume', 'L')
        converted_value = UnitConverter.convert_volume(value, source_unit, user_volume_unit)
        display = NumberFormatter.format_volume(converted_value, user_volume_unit)
        
    elif value_type == 'consumption':
        # Convert L/100km to user's preferred consumption format
        if user_distance_unit == 'mi' and user_volume_unit == 'gal':
            # Convert to MPG
            converted_value = UnitConverter.l_per_100km_to_mpg(value)
            display = NumberFormatter.format_consumption(converted_value, 'imperial')
        else:
            # Keep as L/100km (even if user prefers miles, we show L/100km for consistency)
            converted_value = value
            display = NumberFormatter.format_consumption(converted_value, 'metric')
            
    elif value_type == 'unit_price':
        # Convert price per liter to price per user's volume unit
        if user_volume_unit == 'gal':
            # Convert from price/L to price/gal
            converted_value = value * UnitConverter.liters_to_gallons(1)
        else:
            converted_value = value
        display = NumberFormatter.format_unit_price(converted_value, user_volume_unit, user_currency)
        
    elif value_type == 'cost_per_distance':
        # Convert cost per km to cost per user's distance unit
        if user_distance_unit == 'mi':
            # Convert from cost/km to cost/mile
            converted_value = value * UnitConverter.km_to_miles(1)
        else:
            converted_value = value
        display = NumberFormatter.format_cost_per_distance(converted_value, user_distance_unit, user_currency)
        
    else:
        raise ValueError(f"Unsupported value type: {value_type}")
    
    return {
        "value": converted_value,
        "display": display
    }