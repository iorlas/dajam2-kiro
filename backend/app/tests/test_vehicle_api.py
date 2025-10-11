"""
Tests for vehicle management API endpoints.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
# Import all models to ensure they're registered with SQLAlchemy
from app.models import Base, User, AuthEvent, AuthSession, Vehicle, FuelEntry
from app.database.connection import get_db
from app.core.security import hash_password
from main import app


# Test database setup
@pytest.fixture(scope="function")
def test_db():
    """Create a test database with all tables."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False}
    )
    # Create all tables
    Base.metadata.create_all(engine)
    
    # Create session factory
    TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    def override_get_db():
        """Override database dependency for testing."""
        db = TestSessionLocal()
        try:
            yield db
        finally:
            db.close()
    
    # Override the dependency
    app.dependency_overrides[get_db] = override_get_db
    
    # Return session factory for direct use in tests
    yield TestSessionLocal
    
    # Clean up
    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
def db_session(test_db):
    """Create a test database session."""
    session = test_db()
    yield session
    session.close()


@pytest.fixture(scope="function")
def client(test_db):
    """Create a test client with database dependency override."""
    client = TestClient(app)
    yield client


@pytest.fixture
def test_user(db_session):
    """Create a test user."""
    user = User(
        email="test@example.com",
        password_hash=hash_password("password123"),
        display_name="Test User"
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


@pytest.fixture
def authenticated_client(client, test_user):
    """Create an authenticated client."""
    # Sign in to get session cookie
    signin_data = {
        "email": "test@example.com",
        "password": "password123"
    }
    response = client.post("/api/auth/signin", json=signin_data)
    assert response.status_code == 200
    return client


@pytest.fixture
def test_vehicle(db_session, test_user):
    """Create a test vehicle."""
    vehicle = Vehicle(
        user_id=test_user.id,
        name="Test Car",
        make="Honda",
        model="Civic",
        year=2020,
        fuel_type="Gasoline"
    )
    db_session.add(vehicle)
    db_session.commit()
    db_session.refresh(vehicle)
    return vehicle


class TestGetVehicles:
    """Test getting vehicles endpoint."""
    
    def test_get_vehicles_success(self, authenticated_client, test_vehicle):
        """Test getting vehicles for authenticated user."""
        response = authenticated_client.get("/api/vehicles/")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["id"] == test_vehicle.id
        assert data[0]["name"] == "Test Car"
        assert data[0]["make"] == "Honda"
        assert data[0]["model"] == "Civic"
        assert data[0]["year"] == 2020
        assert data[0]["fuel_type"] == "Gasoline"
    
    def test_get_vehicles_empty(self, authenticated_client):
        """Test getting vehicles when user has none."""
        response = authenticated_client.get("/api/vehicles/")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 0
    
    def test_get_vehicles_unauthenticated(self, client):
        """Test getting vehicles without authentication."""
        response = client.get("/api/vehicles/")
        
        assert response.status_code == 401
        assert "Authentication required" in response.json()["detail"]
    
    def test_get_vehicles_user_isolation(self, client, db_session, test_vehicle):
        """Test that users only see their own vehicles."""
        # Create another user
        user2 = User(
            email="user2@example.com",
            password_hash=hash_password("password123"),
            display_name="User 2"
        )
        db_session.add(user2)
        db_session.commit()
        db_session.refresh(user2)
        
        # Create vehicle for user2
        vehicle2 = Vehicle(
            user_id=user2.id,
            name="User 2 Car",
            make="Toyota",
            model="Camry"
        )
        db_session.add(vehicle2)
        db_session.commit()
        
        # Sign in as user2
        signin_data = {
            "email": "user2@example.com",
            "password": "password123"
        }
        response = client.post("/api/auth/signin", json=signin_data)
        assert response.status_code == 200
        
        # Get vehicles for user2
        response = client.get("/api/vehicles/")
        assert response.status_code == 200
        data = response.json()
        
        # Should only see user2's vehicle
        assert len(data) == 1
        assert data[0]["name"] == "User 2 Car"
        assert data[0]["user_id"] == user2.id


class TestCreateVehicle:
    """Test creating vehicles endpoint."""
    
    def test_create_vehicle_success(self, authenticated_client, db_session, test_user):
        """Test creating a vehicle successfully."""
        vehicle_data = {
            "name": "My New Car",
            "make": "Toyota",
            "model": "Prius",
            "year": 2022,
            "fuel_type": "Hybrid"
        }
        
        response = authenticated_client.post("/api/vehicles/", json=vehicle_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "My New Car"
        assert data["make"] == "Toyota"
        assert data["model"] == "Prius"
        assert data["year"] == 2022
        assert data["fuel_type"] == "Hybrid"
        assert data["user_id"] == test_user.id
        
        # Verify vehicle was created in database
        vehicle = db_session.query(Vehicle).filter(Vehicle.name == "My New Car").first()
        assert vehicle is not None
        assert vehicle.user_id == test_user.id
    
    def test_create_vehicle_minimal_data(self, authenticated_client, db_session, test_user):
        """Test creating a vehicle with only required fields."""
        vehicle_data = {
            "name": "Minimal Car"
        }
        
        response = authenticated_client.post("/api/vehicles/", json=vehicle_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Minimal Car"
        assert data["make"] is None
        assert data["model"] is None
        assert data["year"] is None
        assert data["fuel_type"] is None
        assert data["user_id"] == test_user.id
    
    def test_create_vehicle_duplicate_name(self, authenticated_client, test_vehicle):
        """Test creating a vehicle with duplicate name for same user."""
        vehicle_data = {
            "name": "Test Car",  # Same as test_vehicle
            "make": "Ford"
        }
        
        response = authenticated_client.post("/api/vehicles/", json=vehicle_data)
        
        assert response.status_code == 400
        assert "already have a vehicle with this name" in response.json()["detail"]
    
    def test_create_vehicle_validation_errors(self, authenticated_client):
        """Test vehicle creation validation errors."""
        test_cases = [
            # Empty name
            {"name": "", "expected_error": "Vehicle name is required"},
            # Name too long
            {"name": "x" * 101, "expected_error": "Vehicle name must be 100 characters or less"},
            # Make too long
            {"name": "Valid Name", "make": "x" * 51, "expected_error": "Make must be 50 characters or less"},
            # Model too long
            {"name": "Valid Name", "model": "x" * 51, "expected_error": "Model must be 50 characters or less"},
            # Invalid year
            {"name": "Valid Name", "year": 1800, "expected_error": "Year must be between 1900 and 2030"},
            {"name": "Valid Name", "year": 2050, "expected_error": "Year must be between 1900 and 2030"},
            # Fuel type too long
            {"name": "Valid Name", "fuel_type": "x" * 21, "expected_error": "Fuel type must be 20 characters or less"},
        ]
        
        for case in test_cases:
            expected_error = case.pop("expected_error")
            response = authenticated_client.post("/api/vehicles/", json=case)
            assert response.status_code == 422
            # Check that the error message contains the expected text
            error_detail = str(response.json())
            assert expected_error in error_detail
    
    def test_create_vehicle_unauthenticated(self, client):
        """Test creating vehicle without authentication."""
        vehicle_data = {
            "name": "Unauthorized Car"
        }
        
        response = client.post("/api/vehicles/", json=vehicle_data)
        
        assert response.status_code == 401
        assert "Authentication required" in response.json()["detail"]


class TestGetVehicle:
    """Test getting single vehicle endpoint."""
    
    def test_get_vehicle_success(self, authenticated_client, test_vehicle):
        """Test getting a specific vehicle."""
        response = authenticated_client.get(f"/api/vehicles/{test_vehicle.id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == test_vehicle.id
        assert data["name"] == "Test Car"
        assert data["make"] == "Honda"
    
    def test_get_vehicle_not_found(self, authenticated_client):
        """Test getting non-existent vehicle."""
        response = authenticated_client.get("/api/vehicles/99999")
        
        assert response.status_code == 404
        assert "Vehicle not found" in response.json()["detail"]
    
    def test_get_vehicle_wrong_user(self, client, db_session, test_vehicle):
        """Test getting vehicle belonging to another user."""
        # Create another user
        user2 = User(
            email="user2@example.com",
            password_hash=hash_password("password123")
        )
        db_session.add(user2)
        db_session.commit()
        
        # Sign in as user2
        signin_data = {
            "email": "user2@example.com",
            "password": "password123"
        }
        response = client.post("/api/auth/signin", json=signin_data)
        assert response.status_code == 200
        
        # Try to get test_vehicle (belongs to different user)
        response = client.get(f"/api/vehicles/{test_vehicle.id}")
        
        assert response.status_code == 404
        assert "Vehicle not found" in response.json()["detail"]


class TestUpdateVehicle:
    """Test updating vehicle endpoint."""
    
    def test_update_vehicle_success(self, authenticated_client, test_vehicle):
        """Test updating a vehicle successfully."""
        update_data = {
            "name": "Updated Car Name",
            "make": "Toyota",
            "year": 2021
        }
        
        response = authenticated_client.put(f"/api/vehicles/{test_vehicle.id}", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Updated Car Name"
        assert data["make"] == "Toyota"
        assert data["model"] == "Civic"  # Unchanged
        assert data["year"] == 2021
        assert data["fuel_type"] == "Gasoline"  # Unchanged
    
    def test_update_vehicle_partial(self, authenticated_client, test_vehicle):
        """Test partial vehicle update."""
        update_data = {
            "year": 2023
        }
        
        response = authenticated_client.put(f"/api/vehicles/{test_vehicle.id}", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Test Car"  # Unchanged
        assert data["year"] == 2023  # Updated
    
    def test_update_vehicle_name_conflict(self, authenticated_client, db_session, test_user, test_vehicle):
        """Test updating vehicle name to conflict with existing vehicle."""
        # Create another vehicle
        vehicle2 = Vehicle(
            user_id=test_user.id,
            name="Another Car"
        )
        db_session.add(vehicle2)
        db_session.commit()
        
        # Try to update test_vehicle name to conflict with vehicle2
        update_data = {
            "name": "Another Car"
        }
        
        response = authenticated_client.put(f"/api/vehicles/{test_vehicle.id}", json=update_data)
        
        assert response.status_code == 400
        assert "already have a vehicle with this name" in response.json()["detail"]
    
    def test_update_vehicle_not_found(self, authenticated_client):
        """Test updating non-existent vehicle."""
        update_data = {
            "name": "Updated Name"
        }
        
        response = authenticated_client.put("/api/vehicles/99999", json=update_data)
        
        assert response.status_code == 404
        assert "Vehicle not found" in response.json()["detail"]


class TestDeleteVehicle:
    """Test deleting vehicle endpoint."""
    
    def test_delete_vehicle_success(self, authenticated_client, db_session, test_vehicle):
        """Test deleting a vehicle successfully."""
        vehicle_id = test_vehicle.id
        
        response = authenticated_client.delete(f"/api/vehicles/{vehicle_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert "Vehicle deleted successfully" in data["message"]
        assert data["deleted_fuel_entries"] == 0
        
        # Verify vehicle was deleted from database
        vehicle = db_session.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
        assert vehicle is None
    
    def test_delete_vehicle_with_fuel_entries(self, authenticated_client, db_session, test_vehicle):
        """Test deleting a vehicle that has fuel entries."""
        # Create fuel entries for the vehicle
        from app.models.fuel_entry import FuelEntry
        from datetime import date
        
        fuel_entry1 = FuelEntry(
            user_id=test_vehicle.user_id,
            vehicle_id=test_vehicle.id,
            date=date.today(),
            odometer_reading=10000,
            station_name="Test Station",
            fuel_brand="Shell",
            fuel_grade="Regular",
            quantity_liters=40.0,
            total_amount=50.0
        )
        fuel_entry2 = FuelEntry(
            user_id=test_vehicle.user_id,
            vehicle_id=test_vehicle.id,
            date=date.today(),
            odometer_reading=10500,
            station_name="Test Station 2",
            fuel_brand="BP",
            fuel_grade="Premium",
            quantity_liters=35.0,
            total_amount=55.0
        )
        
        db_session.add(fuel_entry1)
        db_session.add(fuel_entry2)
        db_session.commit()
        
        vehicle_id = test_vehicle.id
        
        response = authenticated_client.delete(f"/api/vehicles/{vehicle_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert "Vehicle deleted successfully" in data["message"]
        assert data["deleted_fuel_entries"] == 2
        
        # Verify vehicle and fuel entries were deleted
        vehicle = db_session.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
        assert vehicle is None
        
        fuel_entries = db_session.query(FuelEntry).filter(FuelEntry.vehicle_id == vehicle_id).all()
        assert len(fuel_entries) == 0
    
    def test_delete_vehicle_not_found(self, authenticated_client):
        """Test deleting non-existent vehicle."""
        response = authenticated_client.delete("/api/vehicles/99999")
        
        assert response.status_code == 404
        assert "Vehicle not found" in response.json()["detail"]
    
    def test_delete_vehicle_wrong_user(self, client, db_session, test_vehicle):
        """Test deleting vehicle belonging to another user."""
        # Create another user
        user2 = User(
            email="user2@example.com",
            password_hash=hash_password("password123")
        )
        db_session.add(user2)
        db_session.commit()
        
        # Sign in as user2
        signin_data = {
            "email": "user2@example.com",
            "password": "password123"
        }
        response = client.post("/api/auth/signin", json=signin_data)
        assert response.status_code == 200
        
        # Try to delete test_vehicle (belongs to different user)
        response = client.delete(f"/api/vehicles/{test_vehicle.id}")
        
        assert response.status_code == 404
        assert "Vehicle not found" in response.json()["detail"]


class TestVehicleDataIsolation:
    """Test vehicle data isolation between users."""
    
    def test_complete_vehicle_isolation(self, client, db_session):
        """Test complete vehicle data isolation between users."""
        # Create two users
        user1 = User(
            email="user1@example.com",
            password_hash=hash_password("password123")
        )
        user2 = User(
            email="user2@example.com",
            password_hash=hash_password("password123")
        )
        db_session.add(user1)
        db_session.add(user2)
        db_session.commit()
        db_session.refresh(user1)
        db_session.refresh(user2)
        
        # Create vehicles for each user
        vehicle1 = Vehicle(user_id=user1.id, name="User 1 Car")
        vehicle2 = Vehicle(user_id=user2.id, name="User 2 Car")
        db_session.add(vehicle1)
        db_session.add(vehicle2)
        db_session.commit()
        db_session.refresh(vehicle1)
        db_session.refresh(vehicle2)
        
        # Test user1 access
        signin_data = {"email": "user1@example.com", "password": "password123"}
        response = client.post("/api/auth/signin", json=signin_data)
        assert response.status_code == 200
        
        # User1 should only see their vehicle
        response = client.get("/api/vehicles/")
        assert response.status_code == 200
        vehicles = response.json()
        assert len(vehicles) == 1
        assert vehicles[0]["name"] == "User 1 Car"
        
        # User1 should not be able to access user2's vehicle
        response = client.get(f"/api/vehicles/{vehicle2.id}")
        assert response.status_code == 404
        
        # Sign out and sign in as user2
        client.post("/api/auth/signout")
        signin_data = {"email": "user2@example.com", "password": "password123"}
        response = client.post("/api/auth/signin", json=signin_data)
        assert response.status_code == 200
        
        # User2 should only see their vehicle
        response = client.get("/api/vehicles/")
        assert response.status_code == 200
        vehicles = response.json()
        assert len(vehicles) == 1
        assert vehicles[0]["name"] == "User 2 Car"
        
        # User2 should not be able to access user1's vehicle
        response = client.get(f"/api/vehicles/{vehicle1.id}")
        assert response.status_code == 404