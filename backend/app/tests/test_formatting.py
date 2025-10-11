"""
Tests for display formatting functions.

This module tests proper rounding and decimal place formatting for different unit systems
as specified in requirements 5.6, 5.7, and 5.8.
"""
import pytest
from decimal import Decimal
from app.core.formatting import DisplayFormatter, StatisticsFormatter


class TestDisplayFormatter:
    """Test cases for DisplayFormatter class."""
    
    def test_format_efficiency_metric_metric_system(self):
        """Test L/100km formatting with 1 decimal place."""
        # Test normal values
        assert DisplayFormatter.format_efficiency_metric(8.5, 'metric') == "8.5 L/100km"
        assert DisplayFormatter.format_efficiency_metric(12.34, 'metric') == "12.3 L/100km"
        assert DisplayFormatter.format_efficiency_metric(7.89, 'metric') == "7.9 L/100km"
        
        # Test rounding
        assert DisplayFormatter.format_efficiency_metric(8.55, 'metric') == "8.6 L/100km"
        assert DisplayFormatter.format_efficiency_metric(8.54, 'metric') == "8.5 L/100km"
        
        # Test with Decimal input
        assert DisplayFormatter.format_efficiency_metric(Decimal('9.67'), 'metric') == "9.7 L/100km"
        
        # Test None value
        assert DisplayFormatter.format_efficiency_metric(None, 'metric') is None
    
    def test_format_efficiency_metric_imperial_system(self):
        """Test MPG formatting with 1 decimal place."""
        # Test normal values
        assert DisplayFormatter.format_efficiency_metric(25.8, 'imperial') == "25.8 MPG"
        assert DisplayFormatter.format_efficiency_metric(32.15, 'imperial') == "32.2 MPG"
        
        # Test rounding
        assert DisplayFormatter.format_efficiency_metric(28.75, 'imperial') == "28.8 MPG"
        assert DisplayFormatter.format_efficiency_metric(28.74, 'imperial') == "28.7 MPG"
        
        # Test None value
        assert DisplayFormatter.format_efficiency_metric(None, 'imperial') is None
    
    def test_format_price_per_unit_metric_system(self):
        """Test cost per liter formatting with 2 decimal places."""
        # Test 2 decimal places
        assert DisplayFormatter.format_price_per_unit(1.45, 'USD', 'metric') == "$1.45/L"
        assert DisplayFormatter.format_price_per_unit(2.0, 'USD', 'metric') == "$2.00/L"
        
        # Test rounding to 2 decimal places
        assert DisplayFormatter.format_price_per_unit(1.234, 'USD', 'metric') == "$1.23/L"
        assert DisplayFormatter.format_price_per_unit(1.236, 'USD', 'metric') == "$1.24/L"
        assert DisplayFormatter.format_price_per_unit(1.999, 'USD', 'metric') == "$2.00/L"
        
        # Test more rounding cases
        assert DisplayFormatter.format_price_per_unit(1.2345, 'USD', 'metric') == "$1.23/L"
        assert DisplayFormatter.format_price_per_unit(1.2355, 'USD', 'metric') == "$1.24/L"
        
        # Test with Decimal input
        assert DisplayFormatter.format_price_per_unit(Decimal('1.567'), 'USD', 'metric') == "$1.57/L"
        
        # Test different currencies
        assert DisplayFormatter.format_price_per_unit(1.45, 'EUR', 'metric') == "€1.45/L"
        assert DisplayFormatter.format_price_per_unit(1.45, 'GBP', 'metric') == "£1.45/L"
        
        # Test None value
        assert DisplayFormatter.format_price_per_unit(None, 'USD', 'metric') is None
    
    def test_format_price_per_unit_imperial_system(self):
        """Test cost per gallon formatting with 2 decimal places."""
        # Test per gallon formatting
        assert DisplayFormatter.format_price_per_unit(3.45, 'USD', 'imperial') == "$3.45/gal"
        assert DisplayFormatter.format_price_per_unit(4.567, 'USD', 'imperial') == "$4.57/gal"
        
        # Test None value
        assert DisplayFormatter.format_price_per_unit(None, 'USD', 'imperial') is None
    
    def test_format_distance_metric_system(self):
        """Test distance formatting as integers for km."""
        # Test integer values
        assert DisplayFormatter.format_distance(150, 'metric') == "150 km"
        assert DisplayFormatter.format_distance(1500, 'metric') == "1,500 km"
        
        # Test float values (should round to integer)
        assert DisplayFormatter.format_distance(149.7, 'metric') == "150 km"
        assert DisplayFormatter.format_distance(149.4, 'metric') == "149 km"
        
        # Test Decimal values
        assert DisplayFormatter.format_distance(Decimal('200.6'), 'metric') == "201 km"
        
        # Test None value
        assert DisplayFormatter.format_distance(None, 'metric') is None
    
    def test_format_distance_imperial_system(self):
        """Test distance formatting as integers for miles."""
        # Test integer values
        assert DisplayFormatter.format_distance(95, 'imperial') == "95 mi"
        assert DisplayFormatter.format_distance(1250, 'imperial') == "1,250 mi"
        
        # Test float values (should round to integer)
        assert DisplayFormatter.format_distance(94.7, 'imperial') == "95 mi"
        assert DisplayFormatter.format_distance(94.4, 'imperial') == "94 mi"
        
        # Test None value
        assert DisplayFormatter.format_distance(None, 'imperial') is None
    
    def test_format_cost_per_distance_metric(self):
        """Test cost per km formatting."""
        assert DisplayFormatter.format_cost_per_distance(0.125, 'USD', 'metric') == "$0.125/km"
        assert DisplayFormatter.format_cost_per_distance(0.08, 'USD', 'metric') == "$0.08/km"
        assert DisplayFormatter.format_cost_per_distance(0.1, 'USD', 'metric') == "$0.10/km"
        
        # Test None value
        assert DisplayFormatter.format_cost_per_distance(None, 'USD', 'metric') is None
    
    def test_format_cost_per_distance_imperial(self):
        """Test cost per mile formatting."""
        assert DisplayFormatter.format_cost_per_distance(0.20, 'USD', 'imperial') == "$0.20/mi"
        assert DisplayFormatter.format_cost_per_distance(0.156, 'USD', 'imperial') == "$0.156/mi"
        
        # Test None value
        assert DisplayFormatter.format_cost_per_distance(None, 'USD', 'imperial') is None
    
    def test_format_currency_amount(self):
        """Test currency amount formatting with 2 decimal places."""
        assert DisplayFormatter.format_currency_amount(45.67, 'USD') == "$45.67"
        assert DisplayFormatter.format_currency_amount(1234.5, 'USD') == "$1,234.50"
        assert DisplayFormatter.format_currency_amount(100, 'EUR') == "€100.00"
        
        # Test rounding
        assert DisplayFormatter.format_currency_amount(45.678, 'USD') == "$45.68"
        assert DisplayFormatter.format_currency_amount(45.674, 'USD') == "$45.67"
        
        # Test None value
        assert DisplayFormatter.format_currency_amount(None, 'USD') is None
    
    def test_format_volume_metric(self):
        """Test volume formatting in liters."""
        assert DisplayFormatter.format_volume(45.67, 'metric') == "45.67 L"
        assert DisplayFormatter.format_volume(50.0, 'metric') == "50.00 L"
        
        # Test None value
        assert DisplayFormatter.format_volume(None, 'metric') is None
    
    def test_format_volume_imperial(self):
        """Test volume formatting in gallons."""
        assert DisplayFormatter.format_volume(12.05, 'imperial') == "12.05 gal"
        assert DisplayFormatter.format_volume(15.0, 'imperial') == "15.00 gal"
        
        # Test None value
        assert DisplayFormatter.format_volume(None, 'imperial') is None
    
    def test_convert_and_format_metrics_metric_system(self):
        """Test metric system conversion and formatting."""
        metrics = {
            'distance_since_last': 150,
            'unit_price': 1.45,
            'consumption_l100km': 8.5,
            'cost_per_km': 0.125
        }
        
        formatted = DisplayFormatter.convert_and_format_metrics(metrics, 'metric', 'USD')
        
        assert formatted['distance_since_last'] == "150 km"
        assert formatted['unit_price'] == "$1.45/L"
        assert formatted['consumption'] == "8.5 L/100km"
        assert formatted['cost_per_distance'] == "$0.125/km"
    
    def test_convert_and_format_metrics_imperial_system(self):
        """Test imperial system conversion and formatting."""
        metrics = {
            'distance_since_last': 160.934,  # 100 miles in km
            'unit_price': 1.0,  # $1.00 per liter
            'consumption_mpg': 25.5,
            'cost_per_mile': 0.20
        }
        
        formatted = DisplayFormatter.convert_and_format_metrics(metrics, 'imperial', 'USD')
        
        # Distance should be converted from km to miles and formatted as integer
        assert formatted['distance_since_last'] == "100 mi"
        
        # Unit price should be converted from per liter to per gallon
        # $1.00/L * 3.78541 L/gal = $3.79/gal (rounded to 2 decimal places)
        assert "$3.79/gal" in formatted['unit_price']
        
        # Consumption should use MPG
        assert formatted['consumption'] == "25.5 MPG"
        
        # Cost per distance should use miles
        assert formatted['cost_per_distance'] == "$0.20/mi"
    
    def test_convert_and_format_metrics_with_none_values(self):
        """Test formatting with None values."""
        metrics = {
            'distance_since_last': None,
            'unit_price': 1.45,
            'consumption_l100km': None,
            'cost_per_km': None
        }
        
        formatted = DisplayFormatter.convert_and_format_metrics(metrics, 'metric', 'USD')
        
        assert 'distance_since_last' not in formatted  # None values are excluded
        assert formatted['unit_price'] == "$1.45/L"
        # consumption and cost_per_distance should not be present since the source metrics don't have the right keys
        assert 'consumption' not in formatted
        assert 'cost_per_distance' not in formatted
    
    def test_get_currency_symbol(self):
        """Test currency symbol mapping."""
        assert DisplayFormatter._get_currency_symbol('USD') == '$'
        assert DisplayFormatter._get_currency_symbol('EUR') == '€'
        assert DisplayFormatter._get_currency_symbol('GBP') == '£'
        assert DisplayFormatter._get_currency_symbol('CAD') == 'C$'
        assert DisplayFormatter._get_currency_symbol('JPY') == '¥'
        
        # Test unknown currency
        assert DisplayFormatter._get_currency_symbol('XYZ') == 'XYZ '


class TestStatisticsFormatter:
    """Test cases for StatisticsFormatter class."""
    
    def test_format_rolling_averages_metric_system(self):
        """Test rolling averages formatting in metric system."""
        stats = {
            'average_cost_per_liter': 1.45,
            'average_consumption': 8.5,
            'average_distance_per_day': 45.7,
            'average_cost_per_km': 0.125,
            'total_spend': 234.56,
            'total_distance': 1500,
            'period_days': 30,
            'fill_up_count': 8
        }
        
        formatted = StatisticsFormatter.format_rolling_averages(stats, 'metric', 'USD')
        
        assert formatted['average_cost_per_unit'] == "$1.45/L"
        assert formatted['average_consumption'] == "8.5 L/100km"
        assert formatted['average_distance_per_day'] == "46 km"  # Rounded to integer
        assert formatted['average_cost_per_distance'] == "$0.125/km"
        assert formatted['total_spend'] == "$234.56"
        assert formatted['total_distance'] == "1,500 km"
        assert formatted['period_days'] == 30
        assert formatted['fill_up_count'] == 8
    
    def test_format_rolling_averages_imperial_system(self):
        """Test rolling averages formatting in imperial system."""
        stats = {
            'average_cost_per_liter': 1.0,  # Should convert to ~$3.79/gal
            'average_consumption': 8.0,  # Should convert to ~29.4 MPG
            'average_distance_per_day': 80.0,  # Should convert to ~50 miles
            'average_cost_per_km': 0.10,  # Should convert to ~$0.16/mi
            'total_spend': 150.00,
            'total_distance': 1000,  # Should convert to ~621 miles
            'period_days': 30,
            'fill_up_count': 5
        }
        
        formatted = StatisticsFormatter.format_rolling_averages(stats, 'imperial', 'USD')
        
        # Check conversions (approximate due to rounding)
        assert "$3.79/gal" in formatted['average_cost_per_unit']
        assert "29.4 MPG" in formatted['average_consumption']
        assert "50 mi" in formatted['average_distance_per_day']
        assert "$0.161/mi" in formatted['average_cost_per_distance']
        assert formatted['total_spend'] == "$150.00"
        assert "621 mi" in formatted['total_distance']
    
    def test_format_rolling_averages_with_none_values(self):
        """Test rolling averages formatting with None values."""
        stats = {
            'average_cost_per_liter': None,
            'average_consumption': None,
            'average_distance_per_day': None,
            'average_cost_per_km': None,
            'total_spend': 0.0,
            'total_distance': 0,
            'period_days': 30,
            'fill_up_count': 0
        }
        
        formatted = StatisticsFormatter.format_rolling_averages(stats, 'metric', 'USD')
        
        # For statistics, None values should be excluded from output
        assert 'average_cost_per_unit' not in formatted
        assert 'average_consumption' not in formatted
        assert 'average_distance_per_day' not in formatted
        assert 'average_cost_per_distance' not in formatted
        assert formatted['total_spend'] == "$0.00"
        assert formatted['total_distance'] == "0 km"
    
    def test_format_brand_statistics_metric_system(self):
        """Test brand statistics formatting in metric system."""
        brand_stats = [
            {
                'fuel_brand': 'Shell',
                'fuel_grade': 'Regular',
                'fill_up_count': 5,
                'average_cost_per_liter': 1.45,
                'average_consumption': 8.5,
                'average_cost_per_km': 0.125,
                'total_spend': 150.00,
                'total_quantity': 100.0
            }
        ]
        
        formatted = StatisticsFormatter.format_brand_statistics(brand_stats, 'metric', 'USD')
        
        assert len(formatted) == 1
        stat = formatted[0]
        
        assert stat['fuel_brand'] == 'Shell'
        assert stat['fuel_grade'] == 'Regular'
        assert stat['fill_up_count'] == 5
        assert stat['average_cost_per_unit'] == "$1.45/L"
        assert stat['average_consumption'] == "8.5 L/100km"
        assert stat['average_cost_per_distance'] == "$0.125/km"
        assert stat['total_spend'] == "$150.00"
        assert stat['total_quantity'] == "100.00 L"
    
    def test_format_brand_statistics_imperial_system(self):
        """Test brand statistics formatting in imperial system."""
        brand_stats = [
            {
                'fuel_brand': 'Exxon',
                'fuel_grade': 'Premium',
                'fill_up_count': 3,
                'average_cost_per_liter': 1.0,  # Should convert to ~$3.79/gal
                'average_consumption': 8.0,  # Should convert to ~29.4 MPG
                'average_cost_per_km': 0.10,  # Should convert to ~$0.16/mi
                'total_spend': 100.00,
                'total_quantity': 75.0  # Should convert to ~19.8 gal
            }
        ]
        
        formatted = StatisticsFormatter.format_brand_statistics(brand_stats, 'imperial', 'USD')
        
        assert len(formatted) == 1
        stat = formatted[0]
        
        assert stat['fuel_brand'] == 'Exxon'
        assert stat['fuel_grade'] == 'Premium'
        assert stat['fill_up_count'] == 3
        assert "$3.79/gal" in stat['average_cost_per_unit']
        assert "29.4 MPG" in stat['average_consumption']
        assert "$0.161/mi" in stat['average_cost_per_distance']
        assert stat['total_spend'] == "$100.00"
        assert "19.8" in stat['total_quantity'] and "gal" in stat['total_quantity']
    
    def test_format_brand_statistics_with_none_values(self):
        """Test brand statistics formatting with None values."""
        brand_stats = [
            {
                'fuel_brand': 'BP',
                'fuel_grade': 'Regular',
                'fill_up_count': 1,
                'average_cost_per_liter': None,
                'average_consumption': None,
                'average_cost_per_km': None,
                'total_spend': 50.00,
                'total_quantity': 35.0
            }
        ]
        
        formatted = StatisticsFormatter.format_brand_statistics(brand_stats, 'metric', 'USD')
        
        assert len(formatted) == 1
        stat = formatted[0]
        
        assert stat['fuel_brand'] == 'BP'
        assert stat['fuel_grade'] == 'Regular'
        assert stat['fill_up_count'] == 1
        # For brand statistics, None values should be excluded from output
        assert 'average_cost_per_unit' not in stat
        assert 'average_consumption' not in stat
        assert 'average_cost_per_distance' not in stat
        assert stat['total_spend'] == "$50.00"
        assert stat['total_quantity'] == "35.00 L"


class TestFormattingRequirements:
    """Test cases specifically for requirements 5.6, 5.7, and 5.8."""
    
    def test_requirement_5_6_efficiency_formatting(self):
        """
        Test requirement 5.6: L/100km with 1 decimal place and MPG with 1 decimal place.
        """
        # Test L/100km with 1 decimal place
        assert DisplayFormatter.format_efficiency_metric(8.567, 'metric') == "8.6 L/100km"
        assert DisplayFormatter.format_efficiency_metric(12.34, 'metric') == "12.3 L/100km"
        assert DisplayFormatter.format_efficiency_metric(7.0, 'metric') == "7.0 L/100km"
        
        # Test MPG with 1 decimal place
        assert DisplayFormatter.format_efficiency_metric(25.67, 'imperial') == "25.7 MPG"
        assert DisplayFormatter.format_efficiency_metric(30.12, 'imperial') == "30.1 MPG"
        assert DisplayFormatter.format_efficiency_metric(28.0, 'imperial') == "28.0 MPG"
    
    def test_requirement_5_7_price_formatting(self):
        """
        Test requirement 5.7: Cost per liter with 2 decimal places for consistency.
        """
        # Test 2 decimal places (trailing zeros maintained)
        assert DisplayFormatter.format_price_per_unit(1.50, 'USD', 'metric') == "$1.50/L"
        assert DisplayFormatter.format_price_per_unit(2.00, 'USD', 'metric') == "$2.00/L"
        
        # Test rounding to 2 decimal places
        assert DisplayFormatter.format_price_per_unit(1.234, 'USD', 'metric') == "$1.23/L"
        assert DisplayFormatter.format_price_per_unit(1.567, 'USD', 'metric') == "$1.57/L"
        
        # Test rounding to 2 decimal places maximum
        assert DisplayFormatter.format_price_per_unit(1.23456, 'USD', 'metric') == "$1.23/L"
        assert DisplayFormatter.format_price_per_unit(1.23556, 'USD', 'metric') == "$1.24/L"
        
        # Test consistent 2 decimal places
        assert DisplayFormatter.format_price_per_unit(1.5, 'USD', 'metric') == "$1.50/L"
        assert DisplayFormatter.format_price_per_unit(1, 'USD', 'metric') == "$1.00/L"
    
    def test_requirement_5_8_distance_formatting(self):
        """
        Test requirement 5.8: Distances as integer values for km/mi.
        """
        # Test km formatting as integers
        assert DisplayFormatter.format_distance(150.7, 'metric') == "151 km"  # 150.7 rounds to 151
        assert DisplayFormatter.format_distance(149.4, 'metric') == "149 km"
        assert DisplayFormatter.format_distance(1500.0, 'metric') == "1,500 km"
        
        # Test miles formatting as integers
        assert DisplayFormatter.format_distance(95.8, 'imperial') == "96 mi"
        assert DisplayFormatter.format_distance(94.3, 'imperial') == "94 mi"
        assert DisplayFormatter.format_distance(1250.0, 'imperial') == "1,250 mi"
        
        # Test that decimal values are properly rounded to integers
        assert DisplayFormatter.format_distance(99.5, 'metric') == "100 km"
        assert DisplayFormatter.format_distance(99.4, 'metric') == "99 km"


class TestFormattingEdgeCases:
    """Comprehensive edge case tests for formatting functions."""
    
    def test_format_efficiency_extreme_values(self):
        """Test efficiency formatting with extreme values."""
        # Very high consumption (inefficient)
        assert DisplayFormatter.format_efficiency_metric(50.0, 'metric') == "50.0 L/100km"
        assert DisplayFormatter.format_efficiency_metric(100.5, 'metric') == "100.5 L/100km"
        
        # Very low consumption (efficient)
        assert DisplayFormatter.format_efficiency_metric(0.1, 'metric') == "0.1 L/100km"
        assert DisplayFormatter.format_efficiency_metric(0.05, 'metric') == "0.1 L/100km"  # Rounds up
        
        # Very high MPG (efficient)
        assert DisplayFormatter.format_efficiency_metric(100.0, 'imperial') == "100.0 MPG"
        assert DisplayFormatter.format_efficiency_metric(150.7, 'imperial') == "150.7 MPG"
        
        # Very low MPG (inefficient)
        assert DisplayFormatter.format_efficiency_metric(5.0, 'imperial') == "5.0 MPG"
        assert DisplayFormatter.format_efficiency_metric(1.23, 'imperial') == "1.2 MPG"
    
    def test_format_efficiency_rounding_edge_cases(self):
        """Test efficiency formatting rounding edge cases."""
        # Test exact 0.5 rounding (should round up)
        assert DisplayFormatter.format_efficiency_metric(8.55, 'metric') == "8.6 L/100km"
        assert DisplayFormatter.format_efficiency_metric(8.45, 'metric') == "8.5 L/100km"
        
        # Test with many decimal places
        assert DisplayFormatter.format_efficiency_metric(8.123456789, 'metric') == "8.1 L/100km"
        assert DisplayFormatter.format_efficiency_metric(8.987654321, 'metric') == "9.0 L/100km"
        
        # Test zero value
        assert DisplayFormatter.format_efficiency_metric(0.0, 'metric') == "0.0 L/100km"
        assert DisplayFormatter.format_efficiency_metric(0.0, 'imperial') == "0.0 MPG"
    
    def test_format_price_extreme_values(self):
        """Test price formatting with extreme values."""
        # Very expensive fuel
        assert DisplayFormatter.format_price_per_unit(10.0, 'USD', 'metric') == "$10.00/L"
        assert DisplayFormatter.format_price_per_unit(100.567, 'USD', 'metric') == "$100.57/L"
        
        # Very cheap fuel
        assert DisplayFormatter.format_price_per_unit(0.01, 'USD', 'metric') == "$0.01/L"
        assert DisplayFormatter.format_price_per_unit(0.001, 'USD', 'metric') == "$0.00/L"  # Rounds to 0.00
        
        # Test with different currencies and extreme values
        assert DisplayFormatter.format_price_per_unit(999.999, 'EUR', 'imperial') == "€1000.00/gal"
        assert DisplayFormatter.format_price_per_unit(0.0001, 'GBP', 'metric') == "£0.00/L"
    
    def test_format_price_rounding_precision(self):
        """Test price formatting rounding precision."""
        # Test exact 0.5 cent rounding (should round up)
        assert DisplayFormatter.format_price_per_unit(1.235, 'USD', 'metric') == "$1.24/L"
        assert DisplayFormatter.format_price_per_unit(1.225, 'USD', 'metric') == "$1.23/L"
        
        # Test many decimal places
        assert DisplayFormatter.format_price_per_unit(1.23456789, 'USD', 'metric') == "$1.23/L"
        assert DisplayFormatter.format_price_per_unit(1.99999999, 'USD', 'metric') == "$2.00/L"
        
        # Test edge case: exactly 0.005 (should round up to 0.01)
        assert DisplayFormatter.format_price_per_unit(0.005, 'USD', 'metric') == "$0.01/L"
    
    def test_format_distance_extreme_values(self):
        """Test distance formatting with extreme values."""
        # Very large distances
        assert DisplayFormatter.format_distance(999999, 'metric') == "999,999 km"
        assert DisplayFormatter.format_distance(1000000.7, 'metric') == "1,000,001 km"
        
        # Very small distances
        assert DisplayFormatter.format_distance(0.1, 'metric') == "0 km"  # Rounds to 0
        assert DisplayFormatter.format_distance(0.5, 'metric') == "0 km"  # Python's round() uses banker's rounding
        assert DisplayFormatter.format_distance(0.4, 'metric') == "0 km"  # Rounds down
        
        # Zero distance
        assert DisplayFormatter.format_distance(0, 'metric') == "0 km"
        assert DisplayFormatter.format_distance(0.0, 'imperial') == "0 mi"
    
    def test_format_distance_rounding_edge_cases(self):
        """Test distance formatting rounding edge cases."""
        # Test exact 0.5 rounding (Python uses banker's rounding)
        assert DisplayFormatter.format_distance(149.5, 'metric') == "150 km"
        assert DisplayFormatter.format_distance(148.5, 'metric') == "148 km"  # Banker's rounding
        
        # Test with negative values (edge case)
        assert DisplayFormatter.format_distance(-5.7, 'metric') == "-6 km"
        assert DisplayFormatter.format_distance(-5.3, 'imperial') == "-5 mi"
    
    def test_format_cost_per_distance_extreme_values(self):
        """Test cost per distance formatting with extreme values."""
        # Very expensive cost per distance
        assert DisplayFormatter.format_cost_per_distance(10.0, 'USD', 'metric') == "$10.00/km"
        assert DisplayFormatter.format_cost_per_distance(100.567, 'USD', 'imperial') == "$100.567/mi"
        
        # Very cheap cost per distance
        assert DisplayFormatter.format_cost_per_distance(0.001, 'USD', 'metric') == "$0.001/km"
        assert DisplayFormatter.format_cost_per_distance(0.0001, 'USD', 'metric') == "$0.00/km"  # Rounds to 0.00
        
        # Test with different currencies
        assert DisplayFormatter.format_cost_per_distance(5.123456, 'EUR', 'metric') == "€5.123/km"
        assert DisplayFormatter.format_cost_per_distance(0.999, 'GBP', 'imperial') == "£0.999/mi"
    
    def test_format_cost_per_distance_precision(self):
        """Test cost per distance formatting precision."""
        # Test trailing zero handling
        assert DisplayFormatter.format_cost_per_distance(0.100, 'USD', 'metric') == "$0.10/km"
        assert DisplayFormatter.format_cost_per_distance(0.120, 'USD', 'metric') == "$0.12/km"
        assert DisplayFormatter.format_cost_per_distance(1.000, 'USD', 'metric') == "$1.00/km"
        
        # Test rounding to 3 decimal places
        assert DisplayFormatter.format_cost_per_distance(0.1234, 'USD', 'metric') == "$0.123/km"
        assert DisplayFormatter.format_cost_per_distance(0.1235, 'USD', 'metric') == "$0.124/km"
    
    def test_format_currency_extreme_values(self):
        """Test currency formatting with extreme values."""
        # Very large amounts
        assert DisplayFormatter.format_currency_amount(999999.99, 'USD') == "$999,999.99"
        assert DisplayFormatter.format_currency_amount(1000000.567, 'USD') == "$1,000,000.57"
        
        # Very small amounts
        assert DisplayFormatter.format_currency_amount(0.01, 'USD') == "$0.01"
        assert DisplayFormatter.format_currency_amount(0.001, 'USD') == "$0.00"  # Rounds to 0.00
        
        # Zero amount
        assert DisplayFormatter.format_currency_amount(0.0, 'USD') == "$0.00"
        
        # Negative amounts
        assert DisplayFormatter.format_currency_amount(-45.67, 'USD') == "$-45.67"
    
    def test_format_volume_extreme_values(self):
        """Test volume formatting with extreme values."""
        # Very large volumes
        assert DisplayFormatter.format_volume(999.99, 'metric') == "999.99 L"
        assert DisplayFormatter.format_volume(1000.567, 'imperial') == "1000.57 gal"
        
        # Very small volumes
        assert DisplayFormatter.format_volume(0.01, 'metric') == "0.01 L"
        assert DisplayFormatter.format_volume(0.001, 'imperial') == "0.00 gal"  # Rounds to 0.00
        
        # Zero volume
        assert DisplayFormatter.format_volume(0.0, 'metric') == "0.00 L"
    
    def test_convert_and_format_metrics_edge_cases(self):
        """Test metric conversion and formatting with edge cases."""
        # Test with all None values
        metrics = {
            'distance_since_last': None,
            'unit_price': None,
            'consumption_l100km': None,
            'cost_per_km': None
        }
        
        formatted = DisplayFormatter.convert_and_format_metrics(metrics, 'metric', 'USD')
        assert formatted == {}  # All None values should be excluded
        
        # Test with mixed None and valid values
        metrics = {
            'distance_since_last': 150,
            'unit_price': None,
            'consumption_l100km': 8.5,
            'cost_per_km': None
        }
        
        formatted = DisplayFormatter.convert_and_format_metrics(metrics, 'metric', 'USD')
        assert 'distance_since_last' in formatted
        assert 'unit_price' not in formatted
        assert 'consumption' in formatted
        assert 'cost_per_distance' not in formatted
        
        # Test with extreme values in imperial conversion
        metrics = {
            'distance_since_last': 1609.34,  # Exactly 1000 miles
            'unit_price': 0.001,  # Very cheap per liter
            'consumption_mpg': 100.0,  # Very efficient
            'cost_per_mile': 0.001  # Very cheap per mile
        }
        
        formatted = DisplayFormatter.convert_and_format_metrics(metrics, 'imperial', 'USD')
        assert "1,000 mi" in formatted['distance_since_last']
        assert "$0.00/gal" in formatted['unit_price']  # 0.001 * 3.78541 ≈ 0.004, but rounds to 0.00
        assert "100.0 MPG" in formatted['consumption']
        assert "$0.001/mi" in formatted['cost_per_distance']
    
    def test_currency_symbol_edge_cases(self):
        """Test currency symbol handling with edge cases."""
        # Test all supported currencies
        assert DisplayFormatter._get_currency_symbol('USD') == '$'
        assert DisplayFormatter._get_currency_symbol('EUR') == '€'
        assert DisplayFormatter._get_currency_symbol('GBP') == '£'
        assert DisplayFormatter._get_currency_symbol('CAD') == 'C$'
        assert DisplayFormatter._get_currency_symbol('AUD') == 'A$'
        assert DisplayFormatter._get_currency_symbol('JPY') == '¥'
        assert DisplayFormatter._get_currency_symbol('CHF') == 'CHF '
        
        # Test case insensitivity
        assert DisplayFormatter._get_currency_symbol('usd') == '$'
        assert DisplayFormatter._get_currency_symbol('eur') == '€'
        
        # Test unknown currency
        assert DisplayFormatter._get_currency_symbol('XYZ') == 'XYZ '
        assert DisplayFormatter._get_currency_symbol('') == ' '


class TestStatisticsFormatterEdgeCases:
    """Comprehensive edge case tests for StatisticsFormatter."""
    
    def test_format_rolling_averages_extreme_values(self):
        """Test rolling averages formatting with extreme values."""
        stats = {
            'average_cost_per_liter': 0.001,  # Very cheap
            'average_consumption': 100.0,  # Very inefficient
            'average_distance_per_day': 0.1,  # Very short
            'average_cost_per_km': 10.0,  # Very expensive
            'total_spend': 999999.99,  # Very high
            'total_distance': 1,  # Very short
            'period_days': 1,
            'fill_up_count': 1000
        }
        
        formatted = StatisticsFormatter.format_rolling_averages(stats, 'metric', 'USD')
        
        assert formatted['average_cost_per_unit'] == "$0.00/L"  # Rounds to 0.00
        assert formatted['average_consumption'] == "100.0 L/100km"
        assert formatted['average_distance_per_day'] == "0 km"  # Rounds to 0
        assert formatted['average_cost_per_distance'] == "$10.00/km"
        assert formatted['total_spend'] == "$999,999.99"
        assert formatted['total_distance'] == "1 km"
    
    def test_format_rolling_averages_imperial_extreme_conversions(self):
        """Test rolling averages imperial conversions with extreme values."""
        stats = {
            'average_cost_per_liter': 10.0,  # Very expensive per liter
            'average_consumption': 1.0,  # Very efficient in L/100km
            'average_distance_per_day': 1609.34,  # Exactly 1000 miles in km
            'average_cost_per_km': 1.0,  # Expensive per km
            'total_spend': 1000.0,
            'total_distance': 160934,  # 100,000 miles in km
            'period_days': 30,
            'fill_up_count': 50
        }
        
        formatted = StatisticsFormatter.format_rolling_averages(stats, 'imperial', 'USD')
        
        # $10/L should convert to ~$37.85/gal
        assert "$37.85/gal" in formatted['average_cost_per_unit']
        
        # 1.0 L/100km should convert to ~235.2 MPG
        assert "235.2 MPG" in formatted['average_consumption']
        
        # 1609.34 km/day should convert to 1000 mi/day
        assert "1,000 mi" in formatted['average_distance_per_day']
        
        # $1.00/km should convert to ~$1.61/mi
        assert "$1.609/mi" in formatted['average_cost_per_distance']
        
        # 160934 km should convert to 100,000 miles
        assert "100,000 mi" in formatted['total_distance']
    
    def test_format_brand_statistics_extreme_values(self):
        """Test brand statistics formatting with extreme values."""
        brand_stats = [
            {
                'fuel_brand': 'Premium',
                'fuel_grade': 'Super',
                'fill_up_count': 1,
                'average_cost_per_liter': 20.0,  # Very expensive
                'average_consumption': 0.5,  # Very efficient
                'average_cost_per_km': 5.0,  # Very expensive per km
                'total_spend': 1000.0,
                'total_quantity': 1.0  # Very small quantity
            }
        ]
        
        formatted = StatisticsFormatter.format_brand_statistics(brand_stats, 'metric', 'USD')
        
        stat = formatted[0]
        assert stat['average_cost_per_unit'] == "$20.00/L"
        assert stat['average_consumption'] == "0.5 L/100km"
        assert stat['average_cost_per_distance'] == "$5.00/km"
        assert stat['total_spend'] == "$1,000.00"
        assert stat['total_quantity'] == "1.00 L"
    
    def test_format_brand_statistics_imperial_extreme_conversions(self):
        """Test brand statistics imperial conversions with extreme values."""
        brand_stats = [
            {
                'fuel_brand': 'Efficient',
                'fuel_grade': 'Hybrid',
                'fill_up_count': 100,
                'average_cost_per_liter': 0.1,  # Very cheap per liter
                'average_consumption': 2.0,  # Very efficient L/100km
                'average_cost_per_km': 0.01,  # Very cheap per km
                'total_spend': 100.0,
                'total_quantity': 378.541  # Exactly 100 gallons in liters
            }
        ]
        
        formatted = StatisticsFormatter.format_brand_statistics(brand_stats, 'imperial', 'USD')
        
        stat = formatted[0]
        
        # $0.1/L should convert to ~$0.38/gal
        assert "$0.38/gal" in stat['average_cost_per_unit']
        
        # 2.0 L/100km should convert to ~117.6 MPG
        assert "117.6 MPG" in stat['average_consumption']
        
        # $0.01/km should convert to ~$0.016/mi
        assert "$0.016/mi" in stat['average_cost_per_distance']
        
        # 378.541 L should convert to exactly 100.0 gal
        assert "100.00 gal" in stat['total_quantity']
    
    def test_format_statistics_with_all_none_values(self):
        """Test statistics formatting when all calculated values are None."""
        # Rolling averages with all None
        stats = {
            'average_cost_per_liter': None,
            'average_consumption': None,
            'average_distance_per_day': None,
            'average_cost_per_km': None,
            'total_spend': 0.0,
            'total_distance': 0,
            'period_days': 30,
            'fill_up_count': 0
        }
        
        formatted = StatisticsFormatter.format_rolling_averages(stats, 'metric', 'USD')
        
        # Only non-None values should be present
        expected_keys = {'total_spend', 'total_distance', 'period_days', 'fill_up_count'}
        assert set(formatted.keys()) == expected_keys
        
        # Brand statistics with all None
        brand_stats = [
            {
                'fuel_brand': 'Unknown',
                'fuel_grade': 'Regular',
                'fill_up_count': 1,
                'average_cost_per_liter': None,
                'average_consumption': None,
                'average_cost_per_km': None,
                'total_spend': 50.0,
                'total_quantity': 30.0
            }
        ]
        
        formatted_brands = StatisticsFormatter.format_brand_statistics(brand_stats, 'metric', 'USD')
        
        stat = formatted_brands[0]
        expected_keys = {'fuel_brand', 'fuel_grade', 'fill_up_count', 'total_spend', 'total_quantity'}
        assert set(stat.keys()) == expected_keys
    
    def test_format_statistics_zero_values(self):
        """Test statistics formatting with zero values."""
        # Test zero consumption (should format as 0.0)
        stats = {
            'average_cost_per_liter': 0.0,
            'average_consumption': 0.0,
            'average_distance_per_day': 0.0,
            'average_cost_per_km': 0.0,
            'total_spend': 0.0,
            'total_distance': 0,
            'period_days': 30,
            'fill_up_count': 0
        }
        
        formatted = StatisticsFormatter.format_rolling_averages(stats, 'metric', 'USD')
        
        assert formatted['average_cost_per_unit'] == "$0.00/L"
        assert formatted['average_consumption'] == "0.0 L/100km"
        assert formatted['average_distance_per_day'] == "0 km"
        assert formatted['average_cost_per_distance'] == "$0.00/km"
        assert formatted['total_spend'] == "$0.00"
        assert formatted['total_distance'] == "0 km"


class TestFormattingRequirementsCompliance:
    """Test cases to verify compliance with specific formatting requirements."""
    
    def test_requirement_5_6_compliance(self):
        """Verify requirement 5.6: L/100km and MPG with 1 decimal place."""
        # Test various values to ensure consistent 1 decimal place formatting
        test_values = [0.0, 0.1, 1.0, 8.5, 12.34, 25.67, 100.0, 999.9]
        
        for value in test_values:
            # L/100km formatting
            result = DisplayFormatter.format_efficiency_metric(value, 'metric')
            assert result.endswith(' L/100km')
            
            # Extract numeric part and verify 1 decimal place
            numeric_part = result.replace(' L/100km', '')
            assert '.' in numeric_part
            decimal_places = len(numeric_part.split('.')[1])
            assert decimal_places == 1, f"Value {value} formatted as {result} has {decimal_places} decimal places"
            
            # MPG formatting
            result = DisplayFormatter.format_efficiency_metric(value, 'imperial')
            assert result.endswith(' MPG')
            
            # Extract numeric part and verify 1 decimal place
            numeric_part = result.replace(' MPG', '')
            assert '.' in numeric_part
            decimal_places = len(numeric_part.split('.')[1])
            assert decimal_places == 1, f"Value {value} formatted as {result} has {decimal_places} decimal places"
    
    def test_requirement_5_7_compliance(self):
        """Verify requirement 5.7: Cost per liter with 2 decimal places."""
        # Test various price values
        test_values = [0.01, 0.1, 1.0, 1.234, 1.567, 2.999, 10.0, 99.99]
        
        for value in test_values:
            # Metric system (per liter)
            result = DisplayFormatter.format_price_per_unit(value, 'USD', 'metric')
            assert result.startswith('$')
            assert result.endswith('/L')
            
            # Extract price part (remove $ and /L)
            price_part = result[1:-2]  # Remove $ and /L
            assert '.' in price_part
            decimal_places = len(price_part.split('.')[1])
            assert decimal_places == 2, f"Value {value} formatted as {result} has {decimal_places} decimal places"
            
            # Imperial system (per gallon)
            result = DisplayFormatter.format_price_per_unit(value, 'USD', 'imperial')
            assert result.startswith('$')
            assert result.endswith('/gal')
            
            # Extract price part (remove $ and /gal)
            price_part = result[1:-4]  # Remove $ and /gal
            assert '.' in price_part
            decimal_places = len(price_part.split('.')[1])
            assert decimal_places == 2, f"Value {value} formatted as {result} has {decimal_places} decimal places"
    
    def test_requirement_5_8_compliance(self):
        """Verify requirement 5.8: Distances as integer values."""
        # Test various distance values
        test_values = [0.0, 0.4, 0.5, 0.6, 1.0, 149.4, 149.5, 149.6, 1000.7, 9999.9]
        
        for value in test_values:
            # Metric system (km)
            result = DisplayFormatter.format_distance(value, 'metric')
            assert result.endswith(' km')
            
            # Extract numeric part and verify it's an integer
            numeric_part = result.replace(' km', '').replace(',', '')  # Remove km and commas
            assert '.' not in numeric_part, f"Distance {value} formatted as {result} contains decimal places"
            assert numeric_part.isdigit() or (numeric_part.startswith('-') and numeric_part[1:].isdigit()), \
                f"Distance {value} formatted as {result} is not an integer"
            
            # Imperial system (miles)
            result = DisplayFormatter.format_distance(value, 'imperial')
            assert result.endswith(' mi')
            
            # Extract numeric part and verify it's an integer
            numeric_part = result.replace(' mi', '').replace(',', '')  # Remove mi and commas
            assert '.' not in numeric_part, f"Distance {value} formatted as {result} contains decimal places"
            assert numeric_part.isdigit() or (numeric_part.startswith('-') and numeric_part[1:].isdigit()), \
                f"Distance {value} formatted as {result} is not an integer"
    
    def test_currency_formatting_consistency(self):
        """Test that currency formatting is consistent across all functions."""
        # Requirements: 2.3 - Currency with 2 decimal places
        test_amount = 45.678
        
        # Test currency amount formatting
        result = DisplayFormatter.format_currency_amount(test_amount, 'USD')
        assert result == "$45.68"  # Rounded to 2 decimal places
        
        # Test cost per distance formatting (should maintain currency precision)
        result = DisplayFormatter.format_cost_per_distance(test_amount, 'USD', 'metric')
        # Should have at least 2 decimal places for currency
        price_part = result[1:-3]  # Remove $ and /km
        decimal_places = len(price_part.split('.')[1])
        assert decimal_places >= 2, f"Cost per distance {result} has insufficient decimal places"
    
    def test_unit_conversion_accuracy(self):
        """Test that unit conversions maintain required accuracy."""
        # Requirements: 2.4 - Specific conversion factors
        
        # Test liter to gallon conversion accuracy
        liters = 3.78541  # Exactly 1 gallon
        converted = DisplayFormatter.convert_and_format_metrics(
            {'unit_price': 1.0}, 'imperial', 'USD'
        )
        # $1.00/L should convert to exactly $3.79/gal (rounded)
        assert "$3.79/gal" in converted['unit_price']
        
        # Test km to mile conversion accuracy
        km = 160.934  # Exactly 100 miles
        converted = DisplayFormatter.convert_and_format_metrics(
            {'distance_since_last': km}, 'imperial', 'USD'
        )
        assert "100 mi" in converted['distance_since_last']