"""
Unit tests for vehicle validation logic.
"""
import pytest
from pydantic import ValidationError
from app.api.vehicles import VehicleCreateRequest, VehicleUpdateRequest


class TestVehicleCreateValidation:
    """Test vehicle creation validation."""
    
    def test_valid_vehicle_data(self):
        """Test valid vehicle creation data."""
        # Complete data
        data = VehicleCreateRequest(
            name="My Car",
            make="Honda",
            model="Civic",
            year=2020,
            fuel_type="Gasoline"
        )
        assert data.name == "My Car"
        assert data.make == "Honda"
        assert data.model == "Civic"
        assert data.year == 2020
        assert data.fuel_type == "Gasoline"
        
        # Minimal data
        data = VehicleCreateRequest(name="Minimal Car")
        assert data.name == "Minimal Car"
        assert data.make is None
        assert data.model is None
        assert data.year is None
        assert data.fuel_type is None
    
    def test_name_validation(self):
        """Test vehicle name validation."""
        # Valid names
        VehicleCreateRequest(name="Valid Name")
        VehicleCreateRequest(name="A" * 100)  # Max length
        
        # Invalid names
        with pytest.raises(ValidationError) as exc_info:
            VehicleCreateRequest(name="")
        assert "Vehicle name is required" in str(exc_info.value)
        
        with pytest.raises(ValidationError) as exc_info:
            VehicleCreateRequest(name="   ")  # Whitespace only
        assert "Vehicle name is required" in str(exc_info.value)
        
        with pytest.raises(ValidationError) as exc_info:
            VehicleCreateRequest(name="A" * 101)  # Too long
        assert "Vehicle name must be 100 characters or less" in str(exc_info.value)
    
    def test_make_validation(self):
        """Test vehicle make validation."""
        # Valid makes
        VehicleCreateRequest(name="Test", make="Honda")
        VehicleCreateRequest(name="Test", make="A" * 50)  # Max length
        VehicleCreateRequest(name="Test", make="")  # Empty should become None
        VehicleCreateRequest(name="Test", make=None)
        
        # Invalid make
        with pytest.raises(ValidationError) as exc_info:
            VehicleCreateRequest(name="Test", make="A" * 51)  # Too long
        assert "Make must be 50 characters or less" in str(exc_info.value)
    
    def test_model_validation(self):
        """Test vehicle model validation."""
        # Valid models
        VehicleCreateRequest(name="Test", model="Civic")
        VehicleCreateRequest(name="Test", model="A" * 50)  # Max length
        VehicleCreateRequest(name="Test", model="")  # Empty should become None
        VehicleCreateRequest(name="Test", model=None)
        
        # Invalid model
        with pytest.raises(ValidationError) as exc_info:
            VehicleCreateRequest(name="Test", model="A" * 51)  # Too long
        assert "Model must be 50 characters or less" in str(exc_info.value)
    
    def test_year_validation(self):
        """Test vehicle year validation."""
        # Valid years
        VehicleCreateRequest(name="Test", year=1900)  # Min year
        VehicleCreateRequest(name="Test", year=2030)  # Max year
        VehicleCreateRequest(name="Test", year=2020)  # Normal year
        VehicleCreateRequest(name="Test", year=None)
        
        # Invalid years
        with pytest.raises(ValidationError) as exc_info:
            VehicleCreateRequest(name="Test", year=1899)  # Too old
        assert "Year must be between 1900 and 2030" in str(exc_info.value)
        
        with pytest.raises(ValidationError) as exc_info:
            VehicleCreateRequest(name="Test", year=2031)  # Too new
        assert "Year must be between 1900 and 2030" in str(exc_info.value)
    
    def test_fuel_type_validation(self):
        """Test vehicle fuel type validation."""
        # Valid fuel types
        VehicleCreateRequest(name="Test", fuel_type="Gasoline")
        VehicleCreateRequest(name="Test", fuel_type="A" * 20)  # Max length
        VehicleCreateRequest(name="Test", fuel_type="")  # Empty should become None
        VehicleCreateRequest(name="Test", fuel_type=None)
        
        # Invalid fuel type
        with pytest.raises(ValidationError) as exc_info:
            VehicleCreateRequest(name="Test", fuel_type="A" * 21)  # Too long
        assert "Fuel type must be 20 characters or less" in str(exc_info.value)
    
    def test_whitespace_trimming(self):
        """Test that whitespace is properly trimmed."""
        data = VehicleCreateRequest(
            name="  My Car  ",
            make="  Honda  ",
            model="  Civic  ",
            fuel_type="  Gasoline  "
        )
        assert data.name == "My Car"
        assert data.make == "Honda"
        assert data.model == "Civic"
        assert data.fuel_type == "Gasoline"
        
        # Empty strings after trimming should become None
        data = VehicleCreateRequest(
            name="Valid Name",
            make="   ",
            model="   ",
            fuel_type="   "
        )
        assert data.name == "Valid Name"
        assert data.make is None
        assert data.model is None
        assert data.fuel_type is None


class TestVehicleUpdateValidation:
    """Test vehicle update validation."""
    
    def test_valid_update_data(self):
        """Test valid vehicle update data."""
        # Complete update
        data = VehicleUpdateRequest(
            name="Updated Car",
            make="Toyota",
            model="Prius",
            year=2022,
            fuel_type="Hybrid"
        )
        assert data.name == "Updated Car"
        assert data.make == "Toyota"
        assert data.model == "Prius"
        assert data.year == 2022
        assert data.fuel_type == "Hybrid"
        
        # Partial update
        data = VehicleUpdateRequest(name="New Name")
        assert data.name == "New Name"
        assert data.make is None
        assert data.model is None
        assert data.year is None
        assert data.fuel_type is None
        
        # Empty update (all None)
        data = VehicleUpdateRequest()
        assert data.name is None
        assert data.make is None
        assert data.model is None
        assert data.year is None
        assert data.fuel_type is None
    
    def test_update_name_validation(self):
        """Test update name validation."""
        # Valid names
        VehicleUpdateRequest(name="Valid Name")
        VehicleUpdateRequest(name="A" * 100)  # Max length
        VehicleUpdateRequest(name=None)  # None is allowed for updates
        
        # Invalid names
        with pytest.raises(ValidationError) as exc_info:
            VehicleUpdateRequest(name="")
        assert "Vehicle name cannot be empty" in str(exc_info.value)
        
        with pytest.raises(ValidationError) as exc_info:
            VehicleUpdateRequest(name="   ")  # Whitespace only
        assert "Vehicle name cannot be empty" in str(exc_info.value)
        
        with pytest.raises(ValidationError) as exc_info:
            VehicleUpdateRequest(name="A" * 101)  # Too long
        assert "Vehicle name must be 100 characters or less" in str(exc_info.value)
    
    def test_update_field_validation(self):
        """Test validation of other update fields."""
        # All fields follow same validation as create, but allow None
        
        # Make validation
        VehicleUpdateRequest(make=None)
        VehicleUpdateRequest(make="Honda")
        with pytest.raises(ValidationError):
            VehicleUpdateRequest(make="A" * 51)
        
        # Model validation
        VehicleUpdateRequest(model=None)
        VehicleUpdateRequest(model="Civic")
        with pytest.raises(ValidationError):
            VehicleUpdateRequest(model="A" * 51)
        
        # Year validation
        VehicleUpdateRequest(year=None)
        VehicleUpdateRequest(year=2020)
        with pytest.raises(ValidationError):
            VehicleUpdateRequest(year=1899)
        with pytest.raises(ValidationError):
            VehicleUpdateRequest(year=2031)
        
        # Fuel type validation
        VehicleUpdateRequest(fuel_type=None)
        VehicleUpdateRequest(fuel_type="Gasoline")
        with pytest.raises(ValidationError):
            VehicleUpdateRequest(fuel_type="A" * 21)
    
    def test_update_whitespace_trimming(self):
        """Test whitespace trimming in updates."""
        data = VehicleUpdateRequest(
            name="  Updated Car  ",
            make="  Toyota  ",
            model="  Prius  ",
            fuel_type="  Hybrid  "
        )
        assert data.name == "Updated Car"
        assert data.make == "Toyota"
        assert data.model == "Prius"
        assert data.fuel_type == "Hybrid"
        
        # Empty strings after trimming should become None
        data = VehicleUpdateRequest(
            make="   ",
            model="   ",
            fuel_type="   "
        )
        assert data.make is None
        assert data.model is None
        assert data.fuel_type is None


class TestVehicleValidationEdgeCases:
    """Test edge cases in vehicle validation."""
    
    def test_unicode_and_special_characters(self):
        """Test handling of unicode and special characters."""
        # Unicode characters should be allowed
        data = VehicleCreateRequest(
            name="My Car 🚗",
            make="Citroën",
            model="C4 Picasso",
            fuel_type="Diesel"
        )
        assert data.name == "My Car 🚗"
        assert data.make == "Citroën"
        assert data.model == "C4 Picasso"
        
        # Special characters in names
        VehicleCreateRequest(name="Dad's Car")
        VehicleCreateRequest(name="Car #1")
        VehicleCreateRequest(name="Work Car (2020)")
    
    def test_boundary_values(self):
        """Test boundary values for validation."""
        # Year boundaries
        VehicleCreateRequest(name="Test", year=1900)  # Min valid
        VehicleCreateRequest(name="Test", year=2030)  # Max valid
        
        # Length boundaries
        VehicleCreateRequest(name="A" * 100)  # Max name length
        VehicleCreateRequest(name="A")  # Min name length
        VehicleCreateRequest(name="Test", make="A" * 50)  # Max make length
        VehicleCreateRequest(name="Test", model="A" * 50)  # Max model length
        VehicleCreateRequest(name="Test", fuel_type="A" * 20)  # Max fuel type length
    
    def test_case_sensitivity(self):
        """Test case sensitivity in validation."""
        # Validation should preserve case
        data = VehicleCreateRequest(
            name="My CAR",
            make="HONDA",
            model="civic",
            fuel_type="GaSOLiNe"
        )
        assert data.name == "My CAR"
        assert data.make == "HONDA"
        assert data.model == "civic"
        assert data.fuel_type == "GaSOLiNe"