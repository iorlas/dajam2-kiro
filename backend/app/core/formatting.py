"""
Display formatting functions for fuel tracker calculations.

This module implements proper rounding and decimal place formatting for different unit systems
as specified in requirements 5.6, 5.7, and 5.8.
"""
from typing import Optional, Union, Dict, Any
from decimal import Decimal, ROUND_HALF_UP
import locale


class DisplayFormatter:
    """Handles display formatting for fuel tracker calculations."""
    
    # Conversion constants
    LITERS_PER_GALLON = Decimal('3.78541')
    KM_PER_MILE = Decimal('1.60934')
    
    @staticmethod
    def format_efficiency_metric(
        value: Optional[Union[Decimal, float]], 
        unit_system: str = 'metric'
    ) -> Optional[str]:
        """
        Format fuel efficiency values with proper decimal places.
        
        Args:
            value: Efficiency value (L/100km or MPG)
            unit_system: 'metric' for L/100km, 'imperial' for MPG
            
        Returns:
            Formatted string with 1 decimal place, or None if value is None
            
        Requirements: 5.6 - L/100km and MPG with 1 decimal place
        """
        if value is None:
            return None
            
        decimal_value = Decimal(str(value))
        formatted_value = decimal_value.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        
        if unit_system == 'metric':
            return f"{formatted_value} L/100km"
        else:  # imperial
            return f"{formatted_value} MPG"
    
    @staticmethod
    def format_price_per_unit(
        value: Optional[Union[Decimal, float]], 
        currency: str = 'USD',
        unit_system: str = 'metric'
    ) -> Optional[str]:
        """
        Format price per unit values with 2-3 decimal places.
        
        Args:
            value: Price per unit value
            currency: Currency code (e.g., 'USD', 'EUR')
            unit_system: 'metric' for per liter, 'imperial' for per gallon
            
        Returns:
            Formatted price string with 2-3 decimal places, or None if value is None
            
        Requirements: 5.7 - Cost per liter with 2-3 decimal places
        """
        if value is None:
            return None
            
        decimal_value = Decimal(str(value))
        
        # For prices, use 2 decimal places as standard formatting
        # This provides consistent, readable price display
        formatted_value = decimal_value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        value_str = f"{formatted_value:.2f}"
        
        unit_label = '/L' if unit_system == 'metric' else '/gal'
        currency_symbol = DisplayFormatter._get_currency_symbol(currency)
        
        return f"{currency_symbol}{value_str}{unit_label}"
    
    @staticmethod
    def format_distance(
        value: Optional[Union[int, float, Decimal]], 
        unit_system: str = 'metric'
    ) -> Optional[str]:
        """
        Format distance values as integers.
        
        Args:
            value: Distance value in km or miles
            unit_system: 'metric' for km, 'imperial' for miles
            
        Returns:
            Formatted distance string as integer, or None if value is None
            
        Requirements: 5.8 - Distances as integer values for km/mi
        """
        if value is None:
            return None
            
        # Round to nearest integer
        int_value = round(float(value))
        unit_label = 'km' if unit_system == 'metric' else 'mi'
        
        return f"{int_value:,} {unit_label}"
    
    @staticmethod
    def format_cost_per_distance(
        value: Optional[Union[Decimal, float]], 
        currency: str = 'USD',
        unit_system: str = 'metric'
    ) -> Optional[str]:
        """
        Format cost per distance values with appropriate precision.
        
        Args:
            value: Cost per distance value
            currency: Currency code
            unit_system: 'metric' for per km, 'imperial' for per mile
            
        Returns:
            Formatted cost per distance string, or None if value is None
        """
        if value is None:
            return None
            
        decimal_value = Decimal(str(value))
        formatted_value = decimal_value.quantize(Decimal('0.001'), rounding=ROUND_HALF_UP)
        
        # Convert to string and handle trailing zeros
        value_str = str(formatted_value)
        if '.' in value_str:
            value_str = value_str.rstrip('0').rstrip('.')
        
        # Ensure at least 2 decimal places for currency
        if '.' not in value_str:
            value_str += '.00'
        elif len(value_str.split('.')[1]) == 1:
            value_str += '0'
        
        unit_label = '/km' if unit_system == 'metric' else '/mi'
        currency_symbol = DisplayFormatter._get_currency_symbol(currency)
        
        return f"{currency_symbol}{value_str}{unit_label}"
    
    @staticmethod
    def format_currency_amount(
        value: Optional[Union[Decimal, float]], 
        currency: str = 'USD'
    ) -> Optional[str]:
        """
        Format currency amounts with 2 decimal places.
        
        Args:
            value: Currency amount
            currency: Currency code
            
        Returns:
            Formatted currency string with 2 decimal places, or None if value is None
        """
        if value is None:
            return None
            
        decimal_value = Decimal(str(value))
        formatted_value = decimal_value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        
        currency_symbol = DisplayFormatter._get_currency_symbol(currency)
        return f"{currency_symbol}{formatted_value:,.2f}"
    
    @staticmethod
    def format_volume(
        value: Optional[Union[Decimal, float]], 
        unit_system: str = 'metric'
    ) -> Optional[str]:
        """
        Format volume values with appropriate precision.
        
        Args:
            value: Volume value in liters or gallons
            unit_system: 'metric' for liters, 'imperial' for gallons
            
        Returns:
            Formatted volume string, or None if value is None
        """
        if value is None:
            return None
            
        decimal_value = Decimal(str(value))
        
        # Use 2 decimal places for volume
        formatted_value = decimal_value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        
        unit_label = 'L' if unit_system == 'metric' else 'gal'
        return f"{formatted_value} {unit_label}"
    
    @staticmethod
    def convert_and_format_metrics(
        metrics: Dict[str, Any], 
        unit_system: str = 'metric',
        currency: str = 'USD'
    ) -> Dict[str, Any]:
        """
        Convert metrics to the specified unit system and format for display.
        
        Args:
            metrics: Dictionary of calculated metrics
            unit_system: 'metric' or 'imperial'
            currency: Currency code for formatting
            
        Returns:
            Dictionary with formatted display values
        """
        formatted = {}
        
        # Distance formatting
        if 'distance_since_last' in metrics:
            distance_km = metrics['distance_since_last']
            if unit_system == 'imperial' and distance_km is not None:
                distance_miles = float(distance_km) / float(DisplayFormatter.KM_PER_MILE)
                formatted['distance_since_last'] = DisplayFormatter.format_distance(
                    distance_miles, 'imperial'
                )
            else:
                formatted['distance_since_last'] = DisplayFormatter.format_distance(
                    distance_km, 'metric'
                )
        
        # Unit price formatting (convert to per gallon for imperial)
        if 'unit_price' in metrics:
            unit_price = metrics['unit_price']
            if unit_system == 'imperial' and unit_price is not None:
                # Convert from price per liter to price per gallon
                price_per_gallon = float(unit_price) * float(DisplayFormatter.LITERS_PER_GALLON)
                formatted['unit_price'] = DisplayFormatter.format_price_per_unit(
                    price_per_gallon, currency, 'imperial'
                )
            else:
                formatted['unit_price'] = DisplayFormatter.format_price_per_unit(
                    unit_price, currency, 'metric'
                )
        
        # Consumption formatting
        if unit_system == 'metric':
            if 'consumption_l100km' in metrics:
                formatted['consumption'] = DisplayFormatter.format_efficiency_metric(
                    metrics['consumption_l100km'], 'metric'
                )
        else:  # imperial
            if 'consumption_mpg' in metrics:
                formatted['consumption'] = DisplayFormatter.format_efficiency_metric(
                    metrics['consumption_mpg'], 'imperial'
                )
        
        # Cost per distance formatting
        if unit_system == 'metric':
            if 'cost_per_km' in metrics:
                formatted['cost_per_distance'] = DisplayFormatter.format_cost_per_distance(
                    metrics['cost_per_km'], currency, 'metric'
                )
        else:  # imperial
            if 'cost_per_mile' in metrics:
                formatted['cost_per_distance'] = DisplayFormatter.format_cost_per_distance(
                    metrics['cost_per_mile'], currency, 'imperial'
                )
        
        # Remove None values from formatted output for cleaner API
        return {k: v for k, v in formatted.items() if v is not None}
    
    @staticmethod
    def _get_currency_symbol(currency: str) -> str:
        """
        Get currency symbol for common currencies.
        
        Args:
            currency: Currency code
            
        Returns:
            Currency symbol string
        """
        currency_symbols = {
            'USD': '$',
            'EUR': '€',
            'GBP': '£',
            'CAD': 'C$',
            'AUD': 'A$',
            'JPY': '¥',
            'CHF': 'CHF ',
            'SEK': 'kr ',
            'NOK': 'kr ',
            'DKK': 'kr ',
        }
        
        return currency_symbols.get(currency.upper(), f'{currency.upper()} ')


class StatisticsFormatter:
    """Handles formatting for statistics and dashboard displays."""
    
    @staticmethod
    def format_rolling_averages(
        stats: Dict[str, Any], 
        unit_system: str = 'metric',
        currency: str = 'USD'
    ) -> Dict[str, Any]:
        """
        Format rolling averages for display.
        
        Args:
            stats: Dictionary of rolling average statistics
            unit_system: 'metric' or 'imperial'
            currency: Currency code
            
        Returns:
            Dictionary with formatted display values
        """
        formatted = {}
        
        # Average cost per liter/gallon
        if 'average_cost_per_liter' in stats:
            cost_per_unit = stats['average_cost_per_liter']
            if unit_system == 'imperial' and cost_per_unit is not None:
                # Convert to cost per gallon
                cost_per_gallon = cost_per_unit * float(DisplayFormatter.LITERS_PER_GALLON)
                formatted['average_cost_per_unit'] = DisplayFormatter.format_price_per_unit(
                    cost_per_gallon, currency, 'imperial'
                )
            else:
                formatted['average_cost_per_unit'] = DisplayFormatter.format_price_per_unit(
                    cost_per_unit, currency, 'metric'
                )
        
        # Average consumption
        if 'average_consumption' in stats:
            consumption = stats['average_consumption']
            if unit_system == 'imperial' and consumption is not None:
                # Convert L/100km to MPG
                # MPG = 235.214583 / (L/100km)
                mpg = 235.214583 / consumption if consumption > 0 else None
                formatted['average_consumption'] = DisplayFormatter.format_efficiency_metric(
                    mpg, 'imperial'
                )
            else:
                formatted['average_consumption'] = DisplayFormatter.format_efficiency_metric(
                    consumption, 'metric'
                )
        
        # Average distance per day
        if 'average_distance_per_day' in stats:
            distance = stats['average_distance_per_day']
            if unit_system == 'imperial' and distance is not None:
                distance_miles = distance / float(DisplayFormatter.KM_PER_MILE)
                formatted['average_distance_per_day'] = DisplayFormatter.format_distance(
                    distance_miles, 'imperial'
                )
            else:
                formatted['average_distance_per_day'] = DisplayFormatter.format_distance(
                    distance, 'metric'
                )
        
        # Average cost per distance
        if 'average_cost_per_km' in stats:
            cost_per_km = stats['average_cost_per_km']
            if unit_system == 'imperial' and cost_per_km is not None:
                # Convert cost per km to cost per mile
                cost_per_mile = float(cost_per_km) * float(DisplayFormatter.KM_PER_MILE)
                formatted['average_cost_per_distance'] = DisplayFormatter.format_cost_per_distance(
                    cost_per_mile, currency, 'imperial'
                )
            else:
                formatted['average_cost_per_distance'] = DisplayFormatter.format_cost_per_distance(
                    cost_per_km, currency, 'metric'
                )
        
        # Total spend
        if 'total_spend' in stats:
            formatted['total_spend'] = DisplayFormatter.format_currency_amount(
                stats['total_spend'], currency
            )
        
        # Total distance
        if 'total_distance' in stats:
            distance = stats['total_distance']
            if unit_system == 'imperial' and distance is not None:
                distance_miles = distance / float(DisplayFormatter.KM_PER_MILE)
                formatted['total_distance'] = DisplayFormatter.format_distance(
                    distance_miles, 'imperial'
                )
            else:
                formatted['total_distance'] = DisplayFormatter.format_distance(
                    distance, 'metric'
                )
        
        # Copy over non-formatting fields
        for key in ['period_days', 'fill_up_count']:
            if key in stats:
                formatted[key] = stats[key]
        
        # Remove None values from formatted output for cleaner API
        return {k: v for k, v in formatted.items() if v is not None}
    
    @staticmethod
    def format_brand_statistics(
        brand_stats: list, 
        unit_system: str = 'metric',
        currency: str = 'USD'
    ) -> list:
        """
        Format brand/grade statistics for display.
        
        Args:
            brand_stats: List of brand/grade statistics
            unit_system: 'metric' or 'imperial'
            currency: Currency code
            
        Returns:
            List with formatted display values
        """
        formatted_stats = []
        
        for stat in brand_stats:
            formatted = {}
            
            # Copy basic fields
            formatted['fuel_brand'] = stat['fuel_brand']
            formatted['fuel_grade'] = stat['fuel_grade']
            formatted['fill_up_count'] = stat['fill_up_count']
            
            # Format average cost per liter/gallon
            if 'average_cost_per_liter' in stat:
                cost_per_unit = stat['average_cost_per_liter']
                if unit_system == 'imperial' and cost_per_unit is not None:
                    cost_per_gallon = cost_per_unit * float(DisplayFormatter.LITERS_PER_GALLON)
                    formatted['average_cost_per_unit'] = DisplayFormatter.format_price_per_unit(
                        cost_per_gallon, currency, 'imperial'
                    )
                else:
                    formatted['average_cost_per_unit'] = DisplayFormatter.format_price_per_unit(
                        cost_per_unit, currency, 'metric'
                    )
            
            # Format average consumption
            if 'average_consumption' in stat:
                consumption = stat['average_consumption']
                if unit_system == 'imperial' and consumption is not None:
                    # Convert L/100km to MPG
                    mpg = 235.214583 / consumption if consumption > 0 else None
                    formatted['average_consumption'] = DisplayFormatter.format_efficiency_metric(
                        mpg, 'imperial'
                    )
                else:
                    formatted['average_consumption'] = DisplayFormatter.format_efficiency_metric(
                        consumption, 'metric'
                    )
            
            # Format average cost per distance
            if 'average_cost_per_km' in stat:
                cost_per_km = stat['average_cost_per_km']
                if unit_system == 'imperial' and cost_per_km is not None:
                    cost_per_mile = cost_per_km * float(DisplayFormatter.KM_PER_MILE)
                    formatted['average_cost_per_distance'] = DisplayFormatter.format_cost_per_distance(
                        cost_per_mile, currency, 'imperial'
                    )
                else:
                    formatted['average_cost_per_distance'] = DisplayFormatter.format_cost_per_distance(
                        cost_per_km, currency, 'metric'
                    )
            
            # Format totals
            if 'total_spend' in stat:
                formatted['total_spend'] = DisplayFormatter.format_currency_amount(
                    stat['total_spend'], currency
                )
            
            if 'total_quantity' in stat:
                quantity = stat['total_quantity']
                if unit_system == 'imperial' and quantity is not None:
                    quantity_gallons = quantity / float(DisplayFormatter.LITERS_PER_GALLON)
                    formatted['total_quantity'] = DisplayFormatter.format_volume(
                        quantity_gallons, 'imperial'
                    )
                else:
                    formatted['total_quantity'] = DisplayFormatter.format_volume(
                        quantity, 'metric'
                    )
            
            # Remove None values from formatted output for cleaner API
            formatted = {k: v for k, v in formatted.items() if v is not None}
            formatted_stats.append(formatted)
        
        return formatted_stats