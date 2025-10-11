"""
Tests for fuel entry validation functions.
"""
import pytest
from datetime import date, timedelta
from decimal import Decimal
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from app.core.fuel_entry_validation import (
    validate_odometer_reading,
    validate_positive_values,
    validate_entry_date,
    validate_string_fields,
    validate_fuel_entry_data,
    FuelEntryValidationError
)
from app.models import Base
from app.models.user import User
from app.models.vehicle import Vehicle
from app.models.fuel_entry import FuelEntry


@pytest.fixture
def db_session():
    """Create a test database session."""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    yield session
    session.close()


class TestOdometerValidation:
    """Test odometer reading validation."""
    
    def test_positive_odometer_required(self, db_session: Session):
        """Test that odometer reading must be positive."""
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_odometer_reading(
                db_session, 1, 0, date.today()
            )
        assert exc_info.value.field == "odometer_reading"
        assert "must be positive" in exc_info.value.message
        
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_odometer_reading(
                db_session, 1, -100, date.today()
            )
        assert exc_info.value.field == "odometer_reading"
        assert "must be positive" in exc_info.value.message
    
    def test_odometer_must_increase(self, db_session: Session):
        """Test that odometer reading must increase over time."""
        # Create test user and vehicle
        user = User(email="test@example.com", password_hash="hash")
        db_session.add(user)
        db_session.flush()
        
        vehicle = Vehicle(user_id=user.id, name="Test Car")
        db_session.add(vehicle)
        db_session.flush()
        
        # Create first entry
        entry1 = FuelEntry(
            user_id=user.id,
            vehicle_id=vehicle.id,
            date=date.today() - timedelta(days=7),
            odometer_reading=10000,
            station_name="Station A",
            fuel_brand="Brand A",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        db_session.add(entry1)
        db_session.commit()
        
        # Test that new entry must have higher odometer reading
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_odometer_reading(
                db_session, vehicle.id, 9999, date.today()
            )
        assert exc_info.value.field == "odometer_reading"
        assert "must be greater than previous reading" in exc_info.value.message
        assert "10000" in exc_info.value.message
        
        # Test that equal odometer reading is also invalid
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_odometer_reading(
                db_session, vehicle.id, 10000, date.today()
            )
        assert exc_info.value.field == "odometer_reading"
        assert "must be greater than previous reading" in exc_info.value.message
        
        # Test that higher odometer reading is valid
        validate_odometer_reading(
            db_session, vehicle.id, 10100, date.today()
        )  # Should not raise
    
    def test_odometer_validation_with_future_entries(self, db_session: Session):
        """Test odometer validation when there are future entries."""
        # Create test user and vehicle
        user = User(email="test@example.com", password_hash="hash")
        db_session.add(user)
        db_session.flush()
        
        vehicle = Vehicle(user_id=user.id, name="Test Car")
        db_session.add(vehicle)
        db_session.flush()
        
        # Create entries before and after target date
        entry1 = FuelEntry(
            user_id=user.id,
            vehicle_id=vehicle.id,
            date=date.today() - timedelta(days=10),
            odometer_reading=10000,
            station_name="Station A",
            fuel_brand="Brand A",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        
        entry3 = FuelEntry(
            user_id=user.id,
            vehicle_id=vehicle.id,
            date=date.today() + timedelta(days=5),
            odometer_reading=10300,
            station_name="Station C",
            fuel_brand="Brand C",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        
        db_session.add_all([entry1, entry3])
        db_session.commit()
        
        # Test inserting entry between existing entries
        target_date = date.today()
        
        # Should fail if odometer is too low (less than previous)
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_odometer_reading(
                db_session, vehicle.id, 9999, target_date
            )
        assert "must be greater than previous reading" in exc_info.value.message
        
        # Should fail if odometer is too high (greater than next)
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_odometer_reading(
                db_session, vehicle.id, 10400, target_date
            )
        assert "must be less than next reading" in exc_info.value.message
        
        # Should pass if odometer is between previous and next
        validate_odometer_reading(
            db_session, vehicle.id, 10150, target_date
        )  # Should not raise
    
    def test_odometer_validation_excludes_current_entry(self, db_session: Session):
        """Test that odometer validation excludes current entry when updating."""
        # Create test user and vehicle
        user = User(email="test@example.com", password_hash="hash")
        db_session.add(user)
        db_session.flush()
        
        vehicle = Vehicle(user_id=user.id, name="Test Car")
        db_session.add(vehicle)
        db_session.flush()
        
        # Create entry to update
        entry = FuelEntry(
            user_id=user.id,
            vehicle_id=vehicle.id,
            date=date.today(),
            odometer_reading=10000,
            station_name="Station A",
            fuel_brand="Brand A",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        db_session.add(entry)
        db_session.commit()
        
        # Should be able to update with same odometer reading
        validate_odometer_reading(
            db_session, vehicle.id, 10000, date.today(), exclude_entry_id=entry.id
        )  # Should not raise
        
        # Should be able to update with higher odometer reading
        validate_odometer_reading(
            db_session, vehicle.id, 10100, date.today(), exclude_entry_id=entry.id
        )  # Should not raise


class TestPositiveValuesValidation:
    """Test positive values validation."""
    
    def test_quantity_must_be_positive(self):
        """Test that fuel quantity must be positive."""
        errors = validate_positive_values(Decimal("0"), Decimal("60.00"))
        assert len(errors) == 1
        assert errors[0]["field"] == "quantity_liters"
        assert "must be greater than zero" in errors[0]["message"]
        
        errors = validate_positive_values(Decimal("-10.5"), Decimal("60.00"))
        assert len(errors) == 1
        assert errors[0]["field"] == "quantity_liters"
        assert "must be greater than zero" in errors[0]["message"]
    
    def test_amount_must_be_positive(self):
        """Test that total amount must be positive."""
        errors = validate_positive_values(Decimal("40.0"), Decimal("0"))
        assert len(errors) == 1
        assert errors[0]["field"] == "total_amount"
        assert "must be greater than zero" in errors[0]["message"]
        
        errors = validate_positive_values(Decimal("40.0"), Decimal("-60.00"))
        assert len(errors) == 1
        assert errors[0]["field"] == "total_amount"
        assert "must be greater than zero" in errors[0]["message"]
    
    def test_both_values_invalid(self):
        """Test that both quantity and amount errors are returned when both are invalid."""
        errors = validate_positive_values(Decimal("0"), Decimal("-60.00"))
        assert len(errors) == 2
        
        error_fields = {error["field"] for error in errors}
        assert "quantity_liters" in error_fields
        assert "total_amount" in error_fields
    
    def test_valid_positive_values(self):
        """Test that valid positive values pass validation."""
        errors = validate_positive_values(Decimal("40.0"), Decimal("60.00"))
        assert errors == []
        
        errors = validate_positive_values(Decimal("0.1"), Decimal("0.01"))
        assert errors == []


class TestDateValidation:
    """Test date validation."""
    
    def test_future_date_not_allowed(self):
        """Test that future dates are not allowed."""
        future_date = date.today() + timedelta(days=1)
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_entry_date(future_date)
        assert exc_info.value.field == "date"
        assert "cannot be in the future" in exc_info.value.message
        
        far_future_date = date.today() + timedelta(days=365)
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_entry_date(far_future_date)
        assert exc_info.value.field == "date"
        assert "cannot be in the future" in exc_info.value.message
    
    def test_today_date_allowed(self):
        """Test that today's date is allowed."""
        validate_entry_date(date.today())  # Should not raise
    
    def test_past_date_allowed(self):
        """Test that past dates are allowed."""
        past_date = date.today() - timedelta(days=1)
        validate_entry_date(past_date)  # Should not raise
        
        old_date = date.today() - timedelta(days=365)
        validate_entry_date(old_date)  # Should not raise


class TestStringFieldsValidation:
    """Test string fields validation."""
    
    def test_station_name_required(self):
        """Test that station name is required."""
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_string_fields("", "Brand A", "Regular")
        assert exc_info.value.field == "station_name"
        assert "is required" in exc_info.value.message
        
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_string_fields("   ", "Brand A", "Regular")
        assert exc_info.value.field == "station_name"
        assert "is required" in exc_info.value.message
    
    def test_fuel_brand_required(self):
        """Test that fuel brand is required."""
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_string_fields("Station A", "", "Regular")
        assert exc_info.value.field == "fuel_brand"
        assert "is required" in exc_info.value.message
        
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_string_fields("Station A", "   ", "Regular")
        assert exc_info.value.field == "fuel_brand"
        assert "is required" in exc_info.value.message
    
    def test_fuel_grade_required(self):
        """Test that fuel grade is required."""
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_string_fields("Station A", "Brand A", "")
        assert exc_info.value.field == "fuel_grade"
        assert "is required" in exc_info.value.message
        
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_string_fields("Station A", "Brand A", "   ")
        assert exc_info.value.field == "fuel_grade"
        assert "is required" in exc_info.value.message
    
    def test_valid_string_fields(self):
        """Test that valid string fields pass validation."""
        validate_string_fields("Station A", "Brand A", "Regular")  # Should not raise
        validate_string_fields("Shell", "Shell", "Premium")  # Should not raise


class TestComprehensiveValidation:
    """Test comprehensive fuel entry validation."""
    
    def test_valid_fuel_entry_data(self, db_session: Session):
        """Test that valid fuel entry data passes all validations."""
        # Create test user and vehicle
        user = User(email="test@example.com", password_hash="hash")
        db_session.add(user)
        db_session.flush()
        
        vehicle = Vehicle(user_id=user.id, name="Test Car")
        db_session.add(vehicle)
        db_session.flush()
        
        errors = validate_fuel_entry_data(
            session=db_session,
            vehicle_id=vehicle.id,
            entry_date=date.today(),
            odometer_reading=10000,
            station_name="Station A",
            fuel_brand="Brand A",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        
        assert errors == []
    
    def test_multiple_validation_errors(self, db_session: Session):
        """Test that multiple validation errors are collected."""
        # Create test user and vehicle
        user = User(email="test@example.com", password_hash="hash")
        db_session.add(user)
        db_session.flush()
        
        vehicle = Vehicle(user_id=user.id, name="Test Car")
        db_session.add(vehicle)
        db_session.flush()
        
        # Create invalid data with multiple errors
        future_date = date.today() + timedelta(days=1)
        
        errors = validate_fuel_entry_data(
            session=db_session,
            vehicle_id=vehicle.id,
            entry_date=future_date,
            odometer_reading=-100,
            station_name="",
            fuel_brand="Brand A",
            fuel_grade="Regular",
            quantity_liters=Decimal("0"),
            total_amount=Decimal("-60.00")
        )
        
        # Should have multiple errors
        assert len(errors) > 1
        
        # Check that all expected error fields are present
        error_fields = {error["field"] for error in errors}
        expected_fields = {"date", "odometer_reading", "station_name", "quantity_liters", "total_amount"}
        assert expected_fields.issubset(error_fields)
    
    def test_validation_with_exclude_entry_id(self, db_session: Session):
        """Test validation when excluding an entry ID (for updates)."""
        # Create test user and vehicle
        user = User(email="test@example.com", password_hash="hash")
        db_session.add(user)
        db_session.flush()
        
        vehicle = Vehicle(user_id=user.id, name="Test Car")
        db_session.add(vehicle)
        db_session.flush()
        
        # Create existing entry
        entry = FuelEntry(
            user_id=user.id,
            vehicle_id=vehicle.id,
            date=date.today(),
            odometer_reading=10000,
            station_name="Station A",
            fuel_brand="Brand A",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        db_session.add(entry)
        db_session.commit()
        
        # Should be able to validate same data when excluding the entry
        errors = validate_fuel_entry_data(
            session=db_session,
            vehicle_id=vehicle.id,
            entry_date=date.today(),
            odometer_reading=10000,
            station_name="Station A",
            fuel_brand="Brand A",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00"),
            exclude_entry_id=entry.id
        )
        
        assert errors == []


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_odometer_validation_with_same_date_entries(self, db_session: Session):
        """Test odometer validation when multiple entries have the same date."""
        # Create test user and vehicle
        user = User(email="test@example.com", password_hash="hash")
        db_session.add(user)
        db_session.flush()
        
        vehicle = Vehicle(user_id=user.id, name="Test Car")
        db_session.add(vehicle)
        db_session.flush()
        
        # Create two entries on the same date
        same_date = date.today() - timedelta(days=5)
        entry1 = FuelEntry(
            user_id=user.id,
            vehicle_id=vehicle.id,
            date=same_date,
            odometer_reading=10000,
            station_name="Station A",
            fuel_brand="Brand A",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        
        entry2 = FuelEntry(
            user_id=user.id,
            vehicle_id=vehicle.id,
            date=same_date,
            odometer_reading=10050,
            station_name="Station B",
            fuel_brand="Brand B",
            fuel_grade="Regular",
            quantity_liters=Decimal("35.0"),
            total_amount=Decimal("55.00")
        )
        
        db_session.add_all([entry1, entry2])
        db_session.commit()
        
        # Try to add another entry on the same date with odometer between existing ones
        # Should fail because it would be less than the highest existing reading
        with pytest.raises(FuelEntryValidationError) as exc_info:
            validate_odometer_reading(
                db_session, vehicle.id, 10025, same_date
            )
        assert "must be greater than previous reading" in exc_info.value.message
        assert "10050" in exc_info.value.message
    
    def test_odometer_validation_different_vehicles(self, db_session: Session):
        """Test that odometer validation is isolated per vehicle."""
        # Create test user and two vehicles
        user = User(email="test@example.com", password_hash="hash")
        db_session.add(user)
        db_session.flush()
        
        vehicle1 = Vehicle(user_id=user.id, name="Car 1")
        vehicle2 = Vehicle(user_id=user.id, name="Car 2")
        db_session.add_all([vehicle1, vehicle2])
        db_session.flush()
        
        # Create entry for vehicle 1
        entry1 = FuelEntry(
            user_id=user.id,
            vehicle_id=vehicle1.id,
            date=date.today() - timedelta(days=5),
            odometer_reading=50000,
            station_name="Station A",
            fuel_brand="Brand A",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        db_session.add(entry1)
        db_session.commit()
        
        # Should be able to add entry for vehicle 2 with lower odometer reading
        validate_odometer_reading(
            db_session, vehicle2.id, 10000, date.today()
        )  # Should not raise
    
    def test_decimal_precision_validation(self):
        """Test validation with various decimal precisions."""
        # Test very small positive values
        errors = validate_positive_values(Decimal("0.001"), Decimal("0.01"))
        assert errors == []
        
        # Test high precision values
        errors = validate_positive_values(Decimal("40.123"), Decimal("65.456"))
        assert errors == []
        
        # Test boundary values
        errors = validate_positive_values(Decimal("0.000001"), Decimal("0.000001"))
        assert errors == []
    
    def test_string_validation_with_whitespace_variations(self):
        """Test string validation with various whitespace scenarios."""
        # Test strings with leading/trailing whitespace
        with pytest.raises(FuelEntryValidationError):
            validate_string_fields("  ", "Brand A", "Regular")
        
        with pytest.raises(FuelEntryValidationError):
            validate_string_fields("Station A", "  ", "Regular")
        
        with pytest.raises(FuelEntryValidationError):
            validate_string_fields("Station A", "Brand A", "  ")
        
        # Test strings with only tabs and newlines
        with pytest.raises(FuelEntryValidationError):
            validate_string_fields("\t\n", "Brand A", "Regular")
        
        # Test valid strings with internal whitespace
        validate_string_fields("Shell Station", "Brand A", "Super Premium")  # Should not raise
    
    def test_comprehensive_validation_with_mixed_errors(self, db_session: Session):
        """Test comprehensive validation with multiple different types of errors."""
        # Create test user and vehicle
        user = User(email="test@example.com", password_hash="hash")
        db_session.add(user)
        db_session.flush()
        
        vehicle = Vehicle(user_id=user.id, name="Test Car")
        db_session.add(vehicle)
        db_session.flush()
        
        # Create existing entry to trigger odometer validation
        existing_entry = FuelEntry(
            user_id=user.id,
            vehicle_id=vehicle.id,
            date=date.today() - timedelta(days=5),
            odometer_reading=10000,
            station_name="Station A",
            fuel_brand="Brand A",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        db_session.add(existing_entry)
        db_session.commit()
        
        # Test with all possible validation errors
        future_date = date.today() + timedelta(days=1)
        
        errors = validate_fuel_entry_data(
            session=db_session,
            vehicle_id=vehicle.id,
            entry_date=future_date,  # Future date error
            odometer_reading=9999,   # Odometer too low error
            station_name="",         # Empty station name error
            fuel_brand="   ",        # Whitespace-only brand error
            fuel_grade="",           # Empty grade error
            quantity_liters=Decimal("-5.0"),  # Negative quantity error
            total_amount=Decimal("0")          # Zero amount error
        )
        
        # Should have at least 5 different errors
        assert len(errors) >= 5
        
        # Verify expected error types are present
        error_fields = {error["field"] for error in errors}
        expected_fields = {
            "date", "odometer_reading", "station_name", 
            "quantity_liters", "total_amount"
        }
        assert expected_fields.issubset(error_fields)
        
        # Check that we have the specific errors we expect
        error_messages = [error["message"] for error in errors]
        assert any("cannot be in the future" in msg for msg in error_messages)
        assert any("must be greater than previous reading" in msg for msg in error_messages)
        assert any("Station name is required" in msg for msg in error_messages)
        assert any("Fuel quantity must be greater than zero" in msg for msg in error_messages)
        assert any("Total amount must be greater than zero" in msg for msg in error_messages)
    
    def test_validation_performance_with_many_entries(self, db_session: Session):
        """Test validation performance with a large number of existing entries."""
        # Create test user and vehicle
        user = User(email="test@example.com", password_hash="hash")
        db_session.add(user)
        db_session.flush()
        
        vehicle = Vehicle(user_id=user.id, name="Test Car")
        db_session.add(vehicle)
        db_session.flush()
        
        # Create many entries to test query performance
        entries = []
        base_date = date.today() - timedelta(days=1000)
        for i in range(100):
            entry = FuelEntry(
                user_id=user.id,
                vehicle_id=vehicle.id,
                date=base_date + timedelta(days=i * 10),
                odometer_reading=10000 + (i * 1000),
                station_name=f"Station {i}",
                fuel_brand="Shell",
                fuel_grade="Regular",
                quantity_liters=Decimal("40.0"),
                total_amount=Decimal("60.00")
            )
            entries.append(entry)
        
        db_session.add_all(entries)
        db_session.commit()
        
        # Test validation with many existing entries - should still work efficiently
        import time
        start_time = time.time()
        
        validate_odometer_reading(
            db_session, vehicle.id, 110000, date.today()
        )
        
        end_time = time.time()
        
        # Validation should complete quickly even with many entries
        assert (end_time - start_time) < 1.0  # Should take less than 1 second