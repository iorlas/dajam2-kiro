"""
Tests for fuel calculation functions.

Tests all per-fill calculation functions to ensure accuracy and edge case handling.
Requirements: 5.1, 5.2, 5.3, 5.4, 5.5
"""
import pytest
from decimal import Decimal
from datetime import date
from unittest.mock import Mock

from app.core.calculations import FuelCalculations, FuelStatistics
from app.models.fuel_entry import FuelEntry


class TestFuelCalculations:
    """Test suite for FuelCalculations class."""
    
    def test_calculate_distance_since_last_with_previous_entry(self):
        """Test distance calculation with valid previous entry."""
        # Requirements: 5.1
        current_odometer = 50000
        previous_odometer = 49500
        
        distance = FuelCalculations.calculate_distance_since_last(
            current_odometer, previous_odometer
        )
        
        assert distance == 500
    
    def test_calculate_distance_since_last_no_previous_entry(self):
        """Test distance calculation with no previous entry."""
        # Requirements: 5.1
        current_odometer = 50000
        previous_odometer = None
        
        distance = FuelCalculations.calculate_distance_since_last(
            current_odometer, previous_odometer
        )
        
        assert distance is None
    
    def test_calculate_distance_since_last_negative_distance(self):
        """Test distance calculation with negative distance (odometer rollback)."""
        # Requirements: 5.1
        current_odometer = 49000
        previous_odometer = 50000
        
        distance = FuelCalculations.calculate_distance_since_last(
            current_odometer, previous_odometer
        )
        
        assert distance is None
    
    def test_calculate_unit_price_normal_case(self):
        """Test unit price calculation with normal values."""
        # Requirements: 5.2
        total_amount = Decimal('75.50')
        quantity_liters = Decimal('50.000')
        
        unit_price = FuelCalculations.calculate_unit_price(total_amount, quantity_liters)
        
        expected = Decimal('1.510')  # 75.50 / 50.000 = 1.51
        assert unit_price == expected
    
    def test_calculate_unit_price_rounding(self):
        """Test unit price calculation with rounding to 3 decimal places."""
        # Requirements: 5.2, 5.7
        total_amount = Decimal('100.00')
        quantity_liters = Decimal('33.333')
        
        unit_price = FuelCalculations.calculate_unit_price(total_amount, quantity_liters)
        
        # 100.00 / 33.333 = 3.00030003... should round to 3.000
        expected = Decimal('3.000')
        assert unit_price == expected
    
    def test_calculate_unit_price_zero_quantity(self):
        """Test unit price calculation with zero quantity."""
        # Requirements: 5.2
        total_amount = Decimal('75.50')
        quantity_liters = Decimal('0.000')
        
        with pytest.raises(ValueError, match="Quantity must be greater than zero"):
            FuelCalculations.calculate_unit_price(total_amount, quantity_liters)
    
    def test_calculate_consumption_l100km_normal_case(self):
        """Test L/100km consumption calculation with normal values."""
        # Requirements: 5.3, 5.6
        quantity_liters = Decimal('45.000')
        distance_km = 600
        
        consumption = FuelCalculations.calculate_consumption_l100km(
            quantity_liters, distance_km
        )
        
        # 45.000 / 600 * 100 = 7.5 L/100km
        expected = Decimal('7.5')
        assert consumption == expected
    
    def test_calculate_consumption_l100km_rounding(self):
        """Test L/100km consumption calculation with rounding to 1 decimal place."""
        # Requirements: 5.3, 5.6
        quantity_liters = Decimal('33.333')
        distance_km = 500
        
        consumption = FuelCalculations.calculate_consumption_l100km(
            quantity_liters, distance_km
        )
        
        # 33.333 / 500 * 100 = 6.6666 should round to 6.7
        expected = Decimal('6.7')
        assert consumption == expected
    
    def test_calculate_consumption_l100km_no_distance(self):
        """Test L/100km consumption calculation with no distance."""
        # Requirements: 5.3
        quantity_liters = Decimal('45.000')
        distance_km = None
        
        consumption = FuelCalculations.calculate_consumption_l100km(
            quantity_liters, distance_km
        )
        
        assert consumption is None
    
    def test_calculate_consumption_l100km_zero_distance(self):
        """Test L/100km consumption calculation with zero distance."""
        # Requirements: 5.3
        quantity_liters = Decimal('45.000')
        distance_km = 0
        
        consumption = FuelCalculations.calculate_consumption_l100km(
            quantity_liters, distance_km
        )
        
        assert consumption is None
    
    def test_calculate_consumption_mpg_normal_case(self):
        """Test MPG consumption calculation with normal values."""
        # Requirements: 5.4, 5.7
        quantity_liters = Decimal('45.000')  # ~11.89 gallons
        distance_km = 600  # ~372.82 miles
        
        consumption = FuelCalculations.calculate_consumption_mpg(
            quantity_liters, distance_km
        )
        
        # 372.82 miles / 11.89 gallons ≈ 31.4 MPG
        expected = Decimal('31.4')
        assert consumption == expected
    
    def test_calculate_consumption_mpg_rounding(self):
        """Test MPG consumption calculation with rounding to 1 decimal place."""
        # Requirements: 5.4, 5.7
        quantity_liters = Decimal('50.000')
        distance_km = 700
        
        consumption = FuelCalculations.calculate_consumption_mpg(
            quantity_liters, distance_km
        )
        
        # Should be rounded to 1 decimal place
        assert isinstance(consumption, Decimal)
        assert str(consumption).count('.') == 1
        assert len(str(consumption).split('.')[1]) == 1
    
    def test_calculate_consumption_mpg_no_distance(self):
        """Test MPG consumption calculation with no distance."""
        # Requirements: 5.4
        quantity_liters = Decimal('45.000')
        distance_km = None
        
        consumption = FuelCalculations.calculate_consumption_mpg(
            quantity_liters, distance_km
        )
        
        assert consumption is None
    
    def test_calculate_cost_per_km_normal_case(self):
        """Test cost per km calculation with normal values."""
        # Requirements: 5.5
        total_amount = Decimal('75.50')
        distance_km = 500
        
        cost_per_km = FuelCalculations.calculate_cost_per_km(total_amount, distance_km)
        
        # 75.50 / 500 = 0.151
        expected = Decimal('0.151')
        assert cost_per_km == expected
    
    def test_calculate_cost_per_km_rounding(self):
        """Test cost per km calculation with rounding to 3 decimal places."""
        # Requirements: 5.5
        total_amount = Decimal('100.00')
        distance_km = 333
        
        cost_per_km = FuelCalculations.calculate_cost_per_km(total_amount, distance_km)
        
        # 100.00 / 333 = 0.300300300... should round to 0.300
        expected = Decimal('0.300')
        assert cost_per_km == expected
    
    def test_calculate_cost_per_km_no_distance(self):
        """Test cost per km calculation with no distance."""
        # Requirements: 5.5
        total_amount = Decimal('75.50')
        distance_km = None
        
        cost_per_km = FuelCalculations.calculate_cost_per_km(total_amount, distance_km)
        
        assert cost_per_km is None
    
    def test_calculate_cost_per_mile_normal_case(self):
        """Test cost per mile calculation with normal values."""
        # Requirements: 5.5
        total_amount = Decimal('75.50')
        distance_km = 500  # ~310.69 miles
        
        cost_per_mile = FuelCalculations.calculate_cost_per_mile(total_amount, distance_km)
        
        # 75.50 / 310.69 miles ≈ 0.243
        expected = Decimal('0.243')
        assert cost_per_mile == expected
    
    def test_calculate_cost_per_mile_rounding(self):
        """Test cost per mile calculation with rounding to 3 decimal places."""
        # Requirements: 5.5
        total_amount = Decimal('100.00')
        distance_km = 1000
        
        cost_per_mile = FuelCalculations.calculate_cost_per_mile(total_amount, distance_km)
        
        # Should be rounded to 3 decimal places
        assert isinstance(cost_per_mile, Decimal)
        decimal_places = len(str(cost_per_mile).split('.')[1])
        assert decimal_places <= 3
    
    def test_calculate_cost_per_mile_no_distance(self):
        """Test cost per mile calculation with no distance."""
        # Requirements: 5.5
        total_amount = Decimal('75.50')
        distance_km = None
        
        cost_per_mile = FuelCalculations.calculate_cost_per_mile(total_amount, distance_km)
        
        assert cost_per_mile is None
    
    def test_calculate_all_metrics_with_previous_entry(self):
        """Test complete metrics calculation with previous entry."""
        # Requirements: 5.1, 5.2, 5.3, 5.4, 5.5
        
        # Create mock fuel entries
        previous_entry = Mock(spec=FuelEntry)
        previous_entry.odometer_reading = 49500
        
        current_entry = Mock(spec=FuelEntry)
        current_entry.odometer_reading = 50000
        current_entry.quantity_liters = Decimal('45.000')
        current_entry.total_amount = Decimal('75.50')
        
        metrics = FuelCalculations.calculate_all_metrics(current_entry, previous_entry)
        
        # Verify all metrics are calculated
        assert metrics["distance_since_last"] == 500
        assert metrics["unit_price"] == 1.678  # 75.50 / 45.000
        assert metrics["consumption_l100km"] == 9.0  # 45.000 / 500 * 100
        assert metrics["consumption_mpg"] is not None
        assert metrics["cost_per_km"] == 0.151  # 75.50 / 500
        assert metrics["cost_per_mile"] is not None
    
    def test_calculate_all_metrics_no_previous_entry(self):
        """Test complete metrics calculation without previous entry."""
        # Requirements: 5.1, 5.2, 5.3, 5.4, 5.5
        
        current_entry = Mock(spec=FuelEntry)
        current_entry.odometer_reading = 50000
        current_entry.quantity_liters = Decimal('45.000')
        current_entry.total_amount = Decimal('75.50')
        
        metrics = FuelCalculations.calculate_all_metrics(current_entry, None)
        
        # Only unit price should be available
        assert metrics["distance_since_last"] is None
        assert metrics["unit_price"] == 1.678  # 75.50 / 45.000
        assert metrics["consumption_l100km"] is None
        assert metrics["consumption_mpg"] is None
        assert metrics["cost_per_km"] is None
        assert metrics["cost_per_mile"] is None
    
    def test_calculate_all_metrics_return_types(self):
        """Test that all metrics return correct types."""
        # Requirements: 5.1, 5.2, 5.3, 5.4, 5.5
        
        previous_entry = Mock(spec=FuelEntry)
        previous_entry.odometer_reading = 49500
        
        current_entry = Mock(spec=FuelEntry)
        current_entry.odometer_reading = 50000
        current_entry.quantity_liters = Decimal('45.000')
        current_entry.total_amount = Decimal('75.50')
        
        metrics = FuelCalculations.calculate_all_metrics(current_entry, previous_entry)
        
        # Verify return types
        assert isinstance(metrics["distance_since_last"], int)
        assert isinstance(metrics["unit_price"], float)
        assert isinstance(metrics["consumption_l100km"], float)
        assert isinstance(metrics["consumption_mpg"], float)
        assert isinstance(metrics["cost_per_km"], float)
        assert isinstance(metrics["cost_per_mile"], float)


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_very_small_quantities(self):
        """Test calculations with very small fuel quantities."""
        quantity_liters = Decimal('0.001')  # 1 mL
        distance_km = 1
        
        consumption = FuelCalculations.calculate_consumption_l100km(
            quantity_liters, distance_km
        )
        
        # 0.001 / 1 * 100 = 0.1 L/100km
        expected = Decimal('0.1')
        assert consumption == expected
    
    def test_very_large_quantities(self):
        """Test calculations with very large fuel quantities."""
        quantity_liters = Decimal('999.999')
        distance_km = 1000
        
        consumption = FuelCalculations.calculate_consumption_l100km(
            quantity_liters, distance_km
        )
        
        # 999.999 / 1000 * 100 = 100.0 L/100km
        expected = Decimal('100.0')
        assert consumption == expected
    
    def test_very_long_distance(self):
        """Test calculations with very long distances."""
        quantity_liters = Decimal('50.000')
        distance_km = 100000  # 100,000 km
        
        consumption = FuelCalculations.calculate_consumption_l100km(
            quantity_liters, distance_km
        )
        
        # 50.000 / 100000 * 100 = 0.1 L/100km (very efficient)
        expected = Decimal('0.1')
        assert consumption == expected
    
    def test_precision_edge_cases(self):
        """Test precision and rounding edge cases."""
        # Test case that results in exactly 0.5 (should round up)
        total_amount = Decimal('1.50')
        quantity_liters = Decimal('1.000')
        
        unit_price = FuelCalculations.calculate_unit_price(total_amount, quantity_liters)
        
        expected = Decimal('1.500')
        assert unit_price == expected
        
        # Test case with many decimal places
        total_amount = Decimal('33.333333')
        quantity_liters = Decimal('22.222222')
        
        unit_price = FuelCalculations.calculate_unit_price(total_amount, quantity_liters)
        
        # Should be rounded to 3 decimal places
        decimal_places = len(str(unit_price).split('.')[1])
        assert decimal_places <= 3


class TestFuelStatistics:
    """Test suite for FuelStatistics aggregation and statistics functions."""
    
    def create_mock_fuel_entry(self, entry_id, vehicle_id, date_str, odometer, 
                              brand, grade, quantity, amount):
        """Helper to create mock fuel entries."""
        entry = Mock(spec=FuelEntry)
        entry.id = entry_id
        entry.vehicle_id = vehicle_id
        entry.date = date.fromisoformat(date_str)
        entry.odometer_reading = odometer
        entry.fuel_brand = brand
        entry.fuel_grade = grade
        entry.quantity_liters = Decimal(str(quantity))
        entry.total_amount = Decimal(str(amount))
        return entry
    
    def test_calculate_rolling_averages_empty_entries(self):
        """Test rolling averages calculation with no entries."""
        # Requirements: 6.1, 6.2
        from app.core.calculations import FuelStatistics
        
        result = FuelStatistics.calculate_rolling_averages([], 30)
        
        expected = {
            "average_cost_per_liter": None,
            "average_consumption": None,
            "average_distance_per_day": None,
            "average_cost_per_km": None,
            "total_spend": 0.0,
            "total_distance": 0,
            "period_days": 30,
            "fill_up_count": 0
        }
        
        assert result == expected
    
    def test_calculate_rolling_averages_single_entry(self):
        """Test rolling averages calculation with single entry (no distance)."""
        # Requirements: 6.1, 6.2
        from app.core.calculations import FuelStatistics
        
        entries = [
            self.create_mock_fuel_entry(1, 1, "2024-01-15", 50000, "Shell", "Regular", 45.0, 75.50)
        ]
        
        result = FuelStatistics.calculate_rolling_averages(entries, 30)
        
        # Only cost per liter should be calculated (no distance available)
        assert result["average_cost_per_liter"] == 1.678  # 75.50 / 45.0
        assert result["average_consumption"] is None
        assert result["average_distance_per_day"] is None
        assert result["average_cost_per_km"] is None
        assert result["total_spend"] == 75.50
        assert result["total_distance"] == 0
        assert result["fill_up_count"] == 1
    
    def test_calculate_rolling_averages_multiple_entries_same_vehicle(self):
        """Test rolling averages calculation with multiple entries for same vehicle."""
        # Requirements: 6.1, 6.2
        from app.core.calculations import FuelStatistics
        
        entries = [
            self.create_mock_fuel_entry(1, 1, "2024-01-10", 50000, "Shell", "Regular", 45.0, 75.50),
            self.create_mock_fuel_entry(2, 1, "2024-01-15", 50500, "BP", "Premium", 40.0, 80.00),
            self.create_mock_fuel_entry(3, 1, "2024-01-20", 51000, "Shell", "Regular", 42.0, 70.00)
        ]
        
        result = FuelStatistics.calculate_rolling_averages(entries, 30)
        
        # Total spend: 75.50 + 80.00 + 70.00 = 225.50
        # Total quantity: 45.0 + 40.0 + 42.0 = 127.0
        # Average cost per liter: 225.50 / 127.0 = 1.775
        assert result["average_cost_per_liter"] == 1.776  # Rounded to 3 decimal places
        
        # Total distance: (50500-50000) + (51000-50500) = 500 + 500 = 1000
        assert result["total_distance"] == 1000
        assert result["total_spend"] == 225.50
        assert result["fill_up_count"] == 3
        
        # Average distance per day: 1000 / 30 = 33.3
        assert result["average_distance_per_day"] == 33.3
        
        # Average cost per km: 225.50 / 1000 = 0.226
        assert result["average_cost_per_km"] == 0.226
        
        # Average consumption should be calculated (weighted average)
        assert result["average_consumption"] is not None
    
    def test_calculate_rolling_averages_multiple_vehicles(self):
        """Test rolling averages calculation with multiple vehicles."""
        # Requirements: 6.1, 6.2
        from app.core.calculations import FuelStatistics
        
        entries = [
            # Vehicle 1
            self.create_mock_fuel_entry(1, 1, "2024-01-10", 50000, "Shell", "Regular", 45.0, 75.50),
            self.create_mock_fuel_entry(2, 1, "2024-01-15", 50500, "BP", "Premium", 40.0, 80.00),
            # Vehicle 2
            self.create_mock_fuel_entry(3, 2, "2024-01-12", 30000, "Shell", "Regular", 35.0, 60.00),
            self.create_mock_fuel_entry(4, 2, "2024-01-18", 30400, "BP", "Regular", 38.0, 65.00)
        ]
        
        result = FuelStatistics.calculate_rolling_averages(entries, 30)
        
        # Should calculate distances only within same vehicle
        # Vehicle 1: 500 km, Vehicle 2: 400 km, Total: 900 km
        assert result["total_distance"] == 900
        
        # Total spend: 75.50 + 80.00 + 60.00 + 65.00 = 280.50
        assert result["total_spend"] == 280.50
        assert result["fill_up_count"] == 4
    
    def test_calculate_brand_grade_statistics_empty_entries(self):
        """Test brand/grade statistics calculation with no entries."""
        # Requirements: 6.3, 6.4
        from app.core.calculations import FuelStatistics
        
        result = FuelStatistics.calculate_brand_grade_statistics([])
        
        assert result == []
    
    def test_calculate_brand_grade_statistics_single_brand_grade(self):
        """Test brand/grade statistics calculation with single brand/grade."""
        # Requirements: 6.3, 6.4
        from app.core.calculations import FuelStatistics
        
        entries = [
            self.create_mock_fuel_entry(1, 1, "2024-01-10", 50000, "Shell", "Regular", 45.0, 75.50),
            self.create_mock_fuel_entry(2, 1, "2024-01-15", 50500, "Shell", "Regular", 40.0, 68.00)
        ]
        
        result = FuelStatistics.calculate_brand_grade_statistics(entries)
        
        assert len(result) == 1
        
        shell_regular = result[0]
        assert shell_regular["fuel_brand"] == "Shell"
        assert shell_regular["fuel_grade"] == "Regular"
        assert shell_regular["fill_up_count"] == 2
        
        # Average cost per liter: (75.50 + 68.00) / (45.0 + 40.0) = 143.50 / 85.0 = 1.688
        assert shell_regular["average_cost_per_liter"] == 1.688
        
        # Total spend and quantity
        assert shell_regular["total_spend"] == 143.50
        assert shell_regular["total_quantity"] == 85.0
        
        # Should have consumption and cost per km (distance available)
        assert shell_regular["average_consumption"] is not None
        assert shell_regular["average_cost_per_km"] is not None
    
    def test_calculate_brand_grade_statistics_multiple_brands_grades(self):
        """Test brand/grade statistics calculation with multiple brands and grades."""
        # Requirements: 6.3, 6.4
        from app.core.calculations import FuelStatistics
        
        entries = [
            # Shell Regular
            self.create_mock_fuel_entry(1, 1, "2024-01-10", 50000, "Shell", "Regular", 45.0, 75.50),
            self.create_mock_fuel_entry(2, 1, "2024-01-15", 50500, "Shell", "Regular", 40.0, 68.00),
            # Shell Premium
            self.create_mock_fuel_entry(3, 1, "2024-01-20", 51000, "Shell", "Premium", 42.0, 85.00),
            # BP Regular
            self.create_mock_fuel_entry(4, 1, "2024-01-25", 51500, "BP", "Regular", 38.0, 65.00)
        ]
        
        result = FuelStatistics.calculate_brand_grade_statistics(entries)
        
        # Should have 3 brand/grade combinations
        assert len(result) == 3
        
        # Results should be sorted by brand, then grade
        brands_grades = [(r["fuel_brand"], r["fuel_grade"]) for r in result]
        expected_order = [("BP", "Regular"), ("Shell", "Premium"), ("Shell", "Regular")]
        assert brands_grades == expected_order
        
        # Check BP Regular stats
        bp_regular = next(r for r in result if r["fuel_brand"] == "BP" and r["fuel_grade"] == "Regular")
        assert bp_regular["fill_up_count"] == 1
        assert bp_regular["average_cost_per_liter"] == 1.711  # 65.00 / 38.0
        
        # Check Shell Regular stats
        shell_regular = next(r for r in result if r["fuel_brand"] == "Shell" and r["fuel_grade"] == "Regular")
        assert shell_regular["fill_up_count"] == 2
        assert shell_regular["total_spend"] == 143.50
    
    def test_calculate_brand_grade_statistics_no_distance_data(self):
        """Test brand/grade statistics when no distance data available."""
        # Requirements: 6.3, 6.4
        from app.core.calculations import FuelStatistics
        
        entries = [
            # Single entry per vehicle (no previous entry for distance calculation)
            self.create_mock_fuel_entry(1, 1, "2024-01-10", 50000, "Shell", "Regular", 45.0, 75.50),
            self.create_mock_fuel_entry(2, 2, "2024-01-15", 30000, "BP", "Premium", 40.0, 80.00)
        ]
        
        result = FuelStatistics.calculate_brand_grade_statistics(entries)
        
        assert len(result) == 2
        
        for brand_grade_stat in result:
            # Should have cost per liter but no consumption or cost per km
            assert brand_grade_stat["average_cost_per_liter"] is not None
            assert brand_grade_stat["average_consumption"] is None
            assert brand_grade_stat["average_cost_per_km"] is None
    
    def test_calculate_brand_grade_statistics_consumption_calculation(self):
        """Test that consumption calculations are correct in brand/grade statistics."""
        # Requirements: 6.3, 6.4
        from app.core.calculations import FuelStatistics
        
        entries = [
            self.create_mock_fuel_entry(1, 1, "2024-01-10", 50000, "Shell", "Regular", 45.0, 75.50),
            self.create_mock_fuel_entry(2, 1, "2024-01-15", 50500, "Shell", "Regular", 40.0, 68.00),  # 500km, 8.0 L/100km
            self.create_mock_fuel_entry(3, 1, "2024-01-20", 51000, "Shell", "Regular", 50.0, 85.00)   # 500km, 10.0 L/100km
        ]
        
        result = FuelStatistics.calculate_brand_grade_statistics(entries)
        
        assert len(result) == 1
        
        shell_regular = result[0]
        # Average consumption should be (8.0 + 10.0) / 2 = 9.0 L/100km
        assert shell_regular["average_consumption"] == 9.0
        
        # Average cost per km should be calculated from individual entries
        # Entry 2: 68.00 / 500 = 0.136, Entry 3: 85.00 / 500 = 0.170
        # Average: (0.136 + 0.170) / 2 = 0.153
        assert shell_regular["average_cost_per_km"] == 0.153


class TestStatisticsHelperFunctions:
    """Test helper functions for statistics calculations."""
    
    def test_get_entries_for_period_functionality(self):
        """Test that get_entries_for_period function signature is correct."""
        # Requirements: 6.1, 6.2
        from app.core.calculations import get_entries_for_period
        
        # This is a basic signature test since we can't easily mock the database session
        # The actual database integration will be tested in integration tests
        import inspect
        
        sig = inspect.signature(get_entries_for_period)
        params = list(sig.parameters.keys())
        
        expected_params = ['session', 'user_id', 'vehicle_id', 'days']
        assert params == expected_params
        
        # Check default values
        assert sig.parameters['vehicle_id'].default is None
        assert sig.parameters['days'].default == 30


class TestCalculationEdgeCases:
    """Comprehensive edge case tests for calculation functions."""
    
    def test_unit_price_extreme_values(self):
        """Test unit price calculation with extreme values."""
        # Very small quantity
        total_amount = Decimal('100.00')
        quantity_liters = Decimal('0.001')  # 1 mL
        
        unit_price = FuelCalculations.calculate_unit_price(total_amount, quantity_liters)
        expected = Decimal('100000.000')  # $100,000 per liter
        assert unit_price == expected
        
        # Very large quantity
        total_amount = Decimal('1.00')
        quantity_liters = Decimal('1000.000')  # 1000 L
        
        unit_price = FuelCalculations.calculate_unit_price(total_amount, quantity_liters)
        expected = Decimal('0.001')  # $0.001 per liter
        assert unit_price == expected
    
    def test_unit_price_precision_edge_cases(self):
        """Test unit price calculation precision edge cases."""
        # Test case that results in repeating decimals
        total_amount = Decimal('10.00')
        quantity_liters = Decimal('3.000')
        
        unit_price = FuelCalculations.calculate_unit_price(total_amount, quantity_liters)
        
        # 10.00 / 3.000 = 3.333333... should round to 3.333
        expected = Decimal('3.333')
        assert unit_price == expected
        
        # Test case with exact 0.5 in fourth decimal place (should round up)
        total_amount = Decimal('1.0005')
        quantity_liters = Decimal('1.000')
        
        unit_price = FuelCalculations.calculate_unit_price(total_amount, quantity_liters)
        expected = Decimal('1.001')  # Should round up from 1.0005
        assert unit_price == expected
    
    def test_consumption_l100km_extreme_distances(self):
        """Test L/100km calculation with extreme distances."""
        # Very short distance
        quantity_liters = Decimal('50.000')
        distance_km = 1  # 1 km
        
        consumption = FuelCalculations.calculate_consumption_l100km(
            quantity_liters, distance_km
        )
        
        # 50.000 / 1 * 100 = 5000.0 L/100km (very inefficient)
        expected = Decimal('5000.0')
        assert consumption == expected
        
        # Very long distance
        quantity_liters = Decimal('1.000')
        distance_km = 100000  # 100,000 km
        
        consumption = FuelCalculations.calculate_consumption_l100km(
            quantity_liters, distance_km
        )
        
        # 1.000 / 100000 * 100 = 0.0 L/100km (rounds to 0.0)
        expected = Decimal('0.0')
        assert consumption == expected
    
    def test_consumption_l100km_rounding_edge_cases(self):
        """Test L/100km calculation rounding edge cases."""
        # Test case that results in exactly 0.05 (should round up to 0.1)
        quantity_liters = Decimal('0.5')
        distance_km = 1000
        
        consumption = FuelCalculations.calculate_consumption_l100km(
            quantity_liters, distance_km
        )
        
        # 0.5 / 1000 * 100 = 0.05 should round up to 0.1
        expected = Decimal('0.1')
        assert consumption == expected
        
        # Test case that results in exactly 0.04 (should round down to 0.0)
        quantity_liters = Decimal('0.4')
        distance_km = 1000
        
        consumption = FuelCalculations.calculate_consumption_l100km(
            quantity_liters, distance_km
        )
        
        # 0.4 / 1000 * 100 = 0.04 should round down to 0.0
        expected = Decimal('0.0')
        assert consumption == expected
    
    def test_consumption_mpg_extreme_values(self):
        """Test MPG calculation with extreme values."""
        # Very small quantity (very efficient)
        quantity_liters = Decimal('1.000')
        distance_km = 1000  # 1000 km
        
        consumption = FuelCalculations.calculate_consumption_mpg(
            quantity_liters, distance_km
        )
        
        # Should result in very high MPG (very efficient)
        assert consumption > Decimal('200')  # More than 200 MPG
        
        # Very large quantity (very inefficient)
        quantity_liters = Decimal('100.000')
        distance_km = 100  # 100 km
        
        consumption = FuelCalculations.calculate_consumption_mpg(
            quantity_liters, distance_km
        )
        
        # Should result in very low MPG (very inefficient)
        assert consumption < Decimal('10')  # Less than 10 MPG
    
    def test_consumption_mpg_conversion_accuracy(self):
        """Test MPG calculation conversion accuracy."""
        # Test known conversion values
        # 8.0 L/100km should equal approximately 29.4 MPG
        quantity_liters = Decimal('8.000')
        distance_km = 100
        
        consumption = FuelCalculations.calculate_consumption_mpg(
            quantity_liters, distance_km
        )
        
        # Expected: 29.4 MPG (allowing for rounding)
        assert float(consumption) == pytest.approx(29.4, abs=0.1)
        
        # Test another known conversion
        # 10.0 L/100km should equal approximately 23.5 MPG
        quantity_liters = Decimal('10.000')
        distance_km = 100
        
        consumption = FuelCalculations.calculate_consumption_mpg(
            quantity_liters, distance_km
        )
        
        # Expected: 23.5 MPG (allowing for rounding)
        assert float(consumption) == pytest.approx(23.5, abs=0.1)
    
    def test_cost_per_km_extreme_values(self):
        """Test cost per km calculation with extreme values."""
        # Very expensive fuel, short distance
        total_amount = Decimal('1000.00')
        distance_km = 1
        
        cost_per_km = FuelCalculations.calculate_cost_per_km(total_amount, distance_km)
        expected = Decimal('1000.000')  # $1000 per km
        assert cost_per_km == expected
        
        # Very cheap fuel, long distance
        total_amount = Decimal('1.00')
        distance_km = 10000
        
        cost_per_km = FuelCalculations.calculate_cost_per_km(total_amount, distance_km)
        expected = Decimal('0.000')  # Rounds to 0.000
        assert cost_per_km == expected
    
    def test_cost_per_mile_conversion_accuracy(self):
        """Test cost per mile calculation conversion accuracy."""
        # Test known conversion
        # $0.10/km should equal approximately $0.161/mile
        total_amount = Decimal('10.00')
        distance_km = 100  # Results in $0.10/km
        
        cost_per_mile = FuelCalculations.calculate_cost_per_mile(total_amount, distance_km)
        
        # Expected: $0.161/mile (0.10 * 1.60934)
        expected = Decimal('0.161')  # Rounded to 3 decimal places
        assert cost_per_mile == expected
    
    def test_distance_calculation_edge_cases(self):
        """Test distance calculation edge cases."""
        # Odometer rollover (should return None)
        current_odometer = 5000
        previous_odometer = 999999  # Rollover case
        
        distance = FuelCalculations.calculate_distance_since_last(
            current_odometer, previous_odometer
        )
        
        assert distance is None
        
        # Zero distance (same odometer reading)
        current_odometer = 50000
        previous_odometer = 50000
        
        distance = FuelCalculations.calculate_distance_since_last(
            current_odometer, previous_odometer
        )
        
        assert distance is None
        
        # Maximum reasonable distance
        current_odometer = 999999
        previous_odometer = 0
        
        distance = FuelCalculations.calculate_distance_since_last(
            current_odometer, previous_odometer
        )
        
        assert distance == 999999
    
    def test_all_metrics_edge_cases(self):
        """Test calculate_all_metrics with edge cases."""
        # Test with zero distance (odometer rollback)
        previous_entry = Mock(spec=FuelEntry)
        previous_entry.odometer_reading = 50000
        
        current_entry = Mock(spec=FuelEntry)
        current_entry.odometer_reading = 49000  # Rollback
        current_entry.quantity_liters = Decimal('45.000')
        current_entry.total_amount = Decimal('75.50')
        
        metrics = FuelCalculations.calculate_all_metrics(current_entry, previous_entry)
        
        # Only unit price should be available
        assert metrics["distance_since_last"] is None
        assert metrics["unit_price"] == 1.678
        assert metrics["consumption_l100km"] is None
        assert metrics["consumption_mpg"] is None
        assert metrics["cost_per_km"] is None
        assert metrics["cost_per_mile"] is None
    
    def test_negative_quantity_edge_case(self):
        """Test calculations with negative quantity (should raise error)."""
        total_amount = Decimal('75.50')
        quantity_liters = Decimal('-45.000')  # Negative quantity
        
        with pytest.raises(ValueError, match="Quantity must be greater than zero"):
            FuelCalculations.calculate_unit_price(total_amount, quantity_liters)


class TestStatisticsEdgeCases:
    """Comprehensive edge case tests for statistics functions."""
    
    def test_rolling_averages_single_vehicle_multiple_entries(self):
        """Test rolling averages with complex single vehicle scenario."""
        from app.core.calculations import FuelStatistics
        
        # Create entries with varying consumption patterns
        entries = [
            self.create_mock_fuel_entry(1, 1, "2024-01-01", 50000, "Shell", "Regular", 40.0, 70.00),
            self.create_mock_fuel_entry(2, 1, "2024-01-05", 50400, "BP", "Premium", 35.0, 75.00),    # 400km, 8.75 L/100km
            self.create_mock_fuel_entry(3, 1, "2024-01-10", 50900, "Shell", "Regular", 45.0, 80.00), # 500km, 9.0 L/100km
            self.create_mock_fuel_entry(4, 1, "2024-01-15", 51300, "Exxon", "Premium", 30.0, 65.00), # 400km, 7.5 L/100km
        ]
        
        result = FuelStatistics.calculate_rolling_averages(entries, 30)
        
        # Total distance: 400 + 500 + 400 = 1300 km
        assert result["total_distance"] == 1300
        
        # Total spend: 70.00 + 75.00 + 80.00 + 65.00 = 290.00
        assert result["total_spend"] == 290.00
        
        # Total quantity: 40.0 + 35.0 + 45.0 + 30.0 = 150.0
        # Average cost per liter: 290.00 / 150.0 = 1.933
        assert result["average_cost_per_liter"] == 1.933
        
        # Average distance per day: 1300 / 30 = 43.3
        assert result["average_distance_per_day"] == 43.3
        
        # Average cost per km: 290.00 / 1300 = 0.223
        assert result["average_cost_per_km"] == 0.223
        
        # Weighted average consumption calculation
        # Entry 2: 8.75 L/100km * 400km = 3500
        # Entry 3: 9.0 L/100km * 500km = 4500  
        # Entry 4: 7.5 L/100km * 400km = 3000
        # Total: 11000, Total distance: 1300, Average: 11000/1300 = 8.5
        assert result["average_consumption"] == 8.5
    
    def test_rolling_averages_multiple_vehicles_complex(self):
        """Test rolling averages with multiple vehicles and complex patterns."""
        from app.core.calculations import FuelStatistics
        
        entries = [
            # Vehicle 1 - Efficient car
            self.create_mock_fuel_entry(1, 1, "2024-01-01", 50000, "Shell", "Regular", 35.0, 60.00),
            self.create_mock_fuel_entry(2, 1, "2024-01-10", 50600, "Shell", "Regular", 40.0, 68.00), # 600km, 6.67 L/100km
            
            # Vehicle 2 - Less efficient car
            self.create_mock_fuel_entry(3, 2, "2024-01-05", 30000, "BP", "Premium", 50.0, 85.00),
            self.create_mock_fuel_entry(4, 2, "2024-01-12", 30400, "BP", "Premium", 45.0, 80.00),    # 400km, 11.25 L/100km
            
            # Vehicle 3 - Single entry (no distance calculation)
            self.create_mock_fuel_entry(5, 3, "2024-01-08", 20000, "Exxon", "Regular", 30.0, 50.00),
        ]
        
        result = FuelStatistics.calculate_rolling_averages(entries, 30)
        
        # Total distance: 600 (vehicle 1) + 400 (vehicle 2) = 1000 km
        assert result["total_distance"] == 1000
        
        # Total spend: 60 + 68 + 85 + 80 + 50 = 343.00
        assert result["total_spend"] == 343.00
        
        # Fill up count: 5
        assert result["fill_up_count"] == 5
        
        # Weighted average consumption: (6.67*600 + 11.25*400) / 1000 = 8.5
        expected_consumption = (6.67 * 600 + 11.25 * 400) / 1000
        assert result["average_consumption"] == pytest.approx(expected_consumption, abs=0.1)
    
    def test_brand_grade_statistics_complex_scenario(self):
        """Test brand/grade statistics with complex real-world scenario."""
        from app.core.calculations import FuelStatistics
        
        # Create comprehensive dataset with multiple brands, grades, and vehicles
        entries = [
            # Shell Regular - Vehicle 1
            self.create_mock_fuel_entry(1, 1, "2024-01-01", 50000, "Shell", "Regular", 40.0, 68.00),
            self.create_mock_fuel_entry(2, 1, "2024-01-10", 50500, "Shell", "Regular", 42.0, 71.40), # 500km, 8.4 L/100km
            self.create_mock_fuel_entry(3, 1, "2024-01-20", 51000, "Shell", "Regular", 38.0, 64.60), # 500km, 7.6 L/100km
            
            # Shell Premium - Vehicle 1
            self.create_mock_fuel_entry(4, 1, "2024-01-25", 51400, "Shell", "Premium", 35.0, 73.50), # 400km, 8.75 L/100km
            
            # BP Regular - Vehicle 2
            self.create_mock_fuel_entry(5, 2, "2024-01-05", 30000, "BP", "Regular", 45.0, 76.50),
            self.create_mock_fuel_entry(6, 2, "2024-01-15", 30600, "BP", "Regular", 48.0, 81.60),    # 600km, 8.0 L/100km
            
            # Exxon Premium - Vehicle 2
            self.create_mock_fuel_entry(7, 2, "2024-01-22", 31000, "Exxon", "Premium", 40.0, 84.00), # 400km, 10.0 L/100km
        ]
        
        result = FuelStatistics.calculate_brand_grade_statistics(entries)
        
        # Should have 4 brand/grade combinations
        assert len(result) == 4
        
        # Check Shell Regular statistics
        shell_regular = next(r for r in result if r["fuel_brand"] == "Shell" and r["fuel_grade"] == "Regular")
        assert shell_regular["fill_up_count"] == 3
        
        # Total spend for Shell Regular: 68.00 + 71.40 + 64.60 = 204.00
        # Total quantity: 40.0 + 42.0 + 38.0 = 120.0
        # Average cost per liter: 204.00 / 120.0 = 1.700
        assert shell_regular["average_cost_per_liter"] == 1.700
        
        # Average consumption for Shell Regular: (8.4 + 7.6) / 2 = 8.0 L/100km
        assert shell_regular["average_consumption"] == 8.0
        
        # Check BP Regular statistics
        bp_regular = next(r for r in result if r["fuel_brand"] == "BP" and r["fuel_grade"] == "Regular")
        assert bp_regular["fill_up_count"] == 2
        
        # Only one entry has distance calculation (entry 6)
        # Average consumption: 8.0 L/100km (only one data point)
        assert bp_regular["average_consumption"] == 8.0
    
    def test_brand_grade_statistics_no_consumption_data(self):
        """Test brand/grade statistics when entries have no consumption data."""
        from app.core.calculations import FuelStatistics
        
        # All entries are first entries for their vehicles (no previous entries)
        entries = [
            self.create_mock_fuel_entry(1, 1, "2024-01-01", 50000, "Shell", "Regular", 40.0, 68.00),
            self.create_mock_fuel_entry(2, 2, "2024-01-05", 30000, "BP", "Premium", 45.0, 81.00),
            self.create_mock_fuel_entry(3, 3, "2024-01-10", 20000, "Exxon", "Regular", 35.0, 59.50),
        ]
        
        result = FuelStatistics.calculate_brand_grade_statistics(entries)
        
        assert len(result) == 3
        
        for brand_stat in result:
            # Should have cost per liter but no consumption or cost per km
            assert brand_stat["average_cost_per_liter"] is not None
            assert brand_stat["average_consumption"] is None
            assert brand_stat["average_cost_per_km"] is None
            assert brand_stat["fill_up_count"] == 1
    
    def test_statistics_with_extreme_values(self):
        """Test statistics calculations with extreme values."""
        from app.core.calculations import FuelStatistics
        
        entries = [
            # Very expensive fuel
            self.create_mock_fuel_entry(1, 1, "2024-01-01", 50000, "Premium", "Super", 30.0, 150.00),
            self.create_mock_fuel_entry(2, 1, "2024-01-05", 50100, "Premium", "Super", 25.0, 125.00), # 100km, 25.0 L/100km (very inefficient)
            
            # Very cheap fuel
            self.create_mock_fuel_entry(3, 2, "2024-01-10", 30000, "Discount", "Regular", 50.0, 25.00),
            self.create_mock_fuel_entry(4, 2, "2024-01-15", 31000, "Discount", "Regular", 40.0, 20.00), # 1000km, 4.0 L/100km (very efficient)
        ]
        
        # Test rolling averages
        rolling_result = FuelStatistics.calculate_rolling_averages(entries, 30)
        
        # Total spend: 150 + 125 + 25 + 20 = 320.00
        # Total quantity: 30 + 25 + 50 + 40 = 145.0
        # Average cost per liter: 320.00 / 145.0 = 2.207
        assert rolling_result["average_cost_per_liter"] == 2.207
        
        # Weighted average consumption: (25.0*100 + 4.0*1000) / 1100 = 6.364
        expected_consumption = (25.0 * 100 + 4.0 * 1000) / 1100
        assert rolling_result["average_consumption"] == pytest.approx(expected_consumption, abs=0.1)
        
        # Test brand/grade statistics
        brand_result = FuelStatistics.calculate_brand_grade_statistics(entries)
        
        # Premium Super should have very high cost per liter
        premium_super = next(r for r in brand_result if r["fuel_brand"] == "Premium")
        assert premium_super["average_cost_per_liter"] == 5.0  # (150+125)/(30+25) = 275/55 = 5.0
        assert premium_super["average_consumption"] == 25.0  # Very inefficient
        
        # Discount Regular should have very low cost per liter
        discount_regular = next(r for r in brand_result if r["fuel_brand"] == "Discount")
        assert discount_regular["average_cost_per_liter"] < 1.0  # Very cheap
        assert discount_regular["average_consumption"] == 4.0  # Very efficient
    
    def create_mock_fuel_entry(self, entry_id, vehicle_id, date_str, odometer, 
                              brand, grade, quantity, amount):
        """Helper to create mock fuel entries."""
        entry = Mock(spec=FuelEntry)
        entry.id = entry_id
        entry.vehicle_id = vehicle_id
        entry.date = date.fromisoformat(date_str)
        entry.odometer_reading = odometer
        entry.fuel_brand = brand
        entry.fuel_grade = grade
        entry.quantity_liters = Decimal(str(quantity))
        entry.total_amount = Decimal(str(amount))
        return entry


class TestCalculationRequirements:
    """Test cases specifically for calculation requirements 5.1-5.8."""
    
    def test_requirement_5_1_distance_calculation(self):
        """Test requirement 5.1: Distance calculation as current minus previous odometer."""
        # Normal case
        assert FuelCalculations.calculate_distance_since_last(50500, 50000) == 500
        
        # Edge case: same reading
        assert FuelCalculations.calculate_distance_since_last(50000, 50000) is None
        
        # Edge case: rollback
        assert FuelCalculations.calculate_distance_since_last(49000, 50000) is None
        
        # Edge case: no previous
        assert FuelCalculations.calculate_distance_since_last(50000, None) is None
    
    def test_requirement_5_2_unit_price_calculation(self):
        """Test requirement 5.2: Unit price as total divided by liters."""
        # Normal case
        result = FuelCalculations.calculate_unit_price(Decimal('75.50'), Decimal('50.000'))
        assert result == Decimal('1.510')
        
        # Rounding case
        result = FuelCalculations.calculate_unit_price(Decimal('100.00'), Decimal('33.333'))
        assert result == Decimal('3.000')  # Rounded to 3 decimal places
        
        # Error case
        with pytest.raises(ValueError):
            FuelCalculations.calculate_unit_price(Decimal('75.50'), Decimal('0.000'))
    
    def test_requirement_5_3_consumption_l100km_calculation(self):
        """Test requirement 5.3: Consumption as (liters / distance) × 100."""
        # Normal case
        result = FuelCalculations.calculate_consumption_l100km(Decimal('45.000'), 600)
        assert result == Decimal('7.5')  # 45/600*100 = 7.5
        
        # Rounding case
        result = FuelCalculations.calculate_consumption_l100km(Decimal('33.333'), 500)
        assert result == Decimal('6.7')  # Rounded to 1 decimal place
        
        # No distance case
        result = FuelCalculations.calculate_consumption_l100km(Decimal('45.000'), None)
        assert result is None
    
    def test_requirement_5_4_consumption_mpg_calculation(self):
        """Test requirement 5.4: MPG calculation with proper conversions."""
        # Test known conversion: ~8 L/100km should be ~29.4 MPG
        result = FuelCalculations.calculate_consumption_mpg(Decimal('40.000'), 500)
        # 40L for 500km = 8 L/100km ≈ 29.4 MPG
        assert float(result) == pytest.approx(29.4, abs=0.1)
        
        # Test rounding to 1 decimal place
        result = FuelCalculations.calculate_consumption_mpg(Decimal('45.678'), 600)
        assert str(result).count('.') == 1
        assert len(str(result).split('.')[1]) == 1
        
        # No distance case
        result = FuelCalculations.calculate_consumption_mpg(Decimal('45.000'), None)
        assert result is None
    
    def test_requirement_5_5_cost_per_distance_calculation(self):
        """Test requirement 5.5: Cost per distance calculations."""
        # Cost per km
        result = FuelCalculations.calculate_cost_per_km(Decimal('75.50'), 500)
        assert result == Decimal('0.151')  # 75.50/500 = 0.151
        
        # Cost per mile (with conversion)
        result = FuelCalculations.calculate_cost_per_mile(Decimal('75.50'), 500)
        # 500km = ~310.69 miles, so 75.50/310.69 ≈ 0.243
        assert result == Decimal('0.243')
        
        # No distance case
        result = FuelCalculations.calculate_cost_per_km(Decimal('75.50'), None)
        assert result is None
    
    def test_requirement_5_6_efficiency_formatting(self):
        """Test requirement 5.6: L/100km and MPG with 1 decimal place."""
        # This is tested in the formatting module, but verify calculation precision
        result = FuelCalculations.calculate_consumption_l100km(Decimal('33.333'), 500)
        assert result == Decimal('6.7')  # Properly rounded to 1 decimal
        
        result = FuelCalculations.calculate_consumption_mpg(Decimal('40.123'), 500)
        # Should be rounded to 1 decimal place
        decimal_str = str(result)
        if '.' in decimal_str:
            assert len(decimal_str.split('.')[1]) == 1
    
    def test_requirement_5_7_price_formatting(self):
        """Test requirement 5.7: Price formatting with proper decimal places."""
        # Unit price should be calculated to 3 decimal places
        result = FuelCalculations.calculate_unit_price(Decimal('100.00'), Decimal('33.333'))
        assert result == Decimal('3.000')  # 3 decimal places
        
        # Cost per distance should be calculated to 3 decimal places
        result = FuelCalculations.calculate_cost_per_km(Decimal('100.00'), 333)
        assert result == Decimal('0.300')  # 3 decimal places
    
    def test_requirement_5_8_distance_integer_values(self):
        """Test requirement 5.8: Distance calculations return integers."""
        # Distance calculation should return integer
        result = FuelCalculations.calculate_distance_since_last(50500, 50000)
        assert isinstance(result, int)
        assert result == 500
        
        # Large distance should still be integer
        result = FuelCalculations.calculate_distance_since_last(999999, 0)
        assert isinstance(result, int)
        assert result == 999999