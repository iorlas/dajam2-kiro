"""
Tests for fuel entries API endpoints.
"""
import pytest
from datetime import date, timedelta
from decimal import Decimal
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.models import Base
from app.models.user import User
from app.models.vehicle import Vehicle
from app.models.fuel_entry import FuelEntry
from app.core.security import hash_password
from app.core.sessions import SessionManager
from main import app
from app.database.connection import get_db


@pytest.fixture
def db_session():
    """Create a test database session."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    yield session
    session.close()


@pytest.fixture
def client(db_session):
    """Create a test client with database dependency override."""
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()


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
def test_vehicle(db_session, test_user):
    """Create a test vehicle."""
    vehicle = Vehicle(
        user_id=test_user.id,
        name="Test Car",
        make="Toyota",
        model="Camry",
        year=2020
    )
    db_session.add(vehicle)
    db_session.commit()
    db_session.refresh(vehicle)
    return vehicle


@pytest.fixture
def auth_headers(db_session, test_user):
    """Create authentication headers for test user."""
    session_id = SessionManager.create_session(db_session, test_user.id)
    return {"Cookie": f"session_id={session_id}"}


@pytest.fixture
def sample_fuel_entry_data(test_vehicle):
    """Sample fuel entry data for testing."""
    return {
        "vehicle_id": test_vehicle.id,
        "date": str(date.today()),
        "odometer_reading": 10000,
        "station_name": "Shell Station",
        "fuel_brand": "Shell",
        "fuel_grade": "Regular",
        "quantity_liters": "40.5",
        "total_amount": "65.50",
        "notes": "Test fill-up"
    }


class TestCreateFuelEntry:
    """Test fuel entry creation."""
    
    def test_create_fuel_entry_success(self, client, auth_headers, sample_fuel_entry_data):
        """Test successful fuel entry creation."""
        response = client.post(
            "/api/fuel-entries/",
            json=sample_fuel_entry_data,
            headers=auth_headers
        )
        
        assert response.status_code == 201
        data = response.json()
        
        assert data["vehicle_id"] == sample_fuel_entry_data["vehicle_id"]
        assert data["date"] == sample_fuel_entry_data["date"]
        assert data["odometer_reading"] == sample_fuel_entry_data["odometer_reading"]
        assert data["station_name"] == sample_fuel_entry_data["station_name"]
        assert data["fuel_brand"] == sample_fuel_entry_data["fuel_brand"]
        assert data["fuel_grade"] == sample_fuel_entry_data["fuel_grade"]
        assert data["quantity_liters"] == "40.500"  # Database stores with 3 decimal places
        assert data["total_amount"] == "65.50"  # Database stores with 2 decimal places
        assert data["notes"] == sample_fuel_entry_data["notes"]
        
        # Check calculated fields
        assert "unit_price" in data
        assert "distance_since_last" in data
        assert "consumption_l100km" in data
        assert "cost_per_km" in data
        assert "created_at" in data
        assert "updated_at" in data
    
    def test_create_fuel_entry_invalid_vehicle(self, client, auth_headers, sample_fuel_entry_data):
        """Test fuel entry creation with invalid vehicle ID."""
        sample_fuel_entry_data["vehicle_id"] = 99999
        
        response = client.post(
            "/api/fuel-entries/",
            json=sample_fuel_entry_data,
            headers=auth_headers
        )
        
        assert response.status_code == 404
        assert "Vehicle not found" in response.json()["detail"]
    
    def test_create_fuel_entry_validation_errors(self, client, auth_headers, sample_fuel_entry_data):
        """Test fuel entry creation with validation errors."""
        # Test future date
        sample_fuel_entry_data["date"] = str(date.today() + timedelta(days=1))
        
        response = client.post(
            "/api/fuel-entries/",
            json=sample_fuel_entry_data,
            headers=auth_headers
        )
        
        assert response.status_code == 422
        assert "errors" in response.json()["detail"]
    
    def test_create_fuel_entry_negative_values(self, client, auth_headers, sample_fuel_entry_data):
        """Test fuel entry creation with negative values."""
        sample_fuel_entry_data["quantity_liters"] = "-10.5"
        sample_fuel_entry_data["total_amount"] = "-50.00"
        
        response = client.post(
            "/api/fuel-entries/",
            json=sample_fuel_entry_data,
            headers=auth_headers
        )
        
        assert response.status_code == 422
    
    def test_create_fuel_entry_unauthenticated(self, client, sample_fuel_entry_data):
        """Test fuel entry creation without authentication."""
        response = client.post(
            "/api/fuel-entries/",
            json=sample_fuel_entry_data
        )
        
        assert response.status_code == 401


class TestListFuelEntries:
    """Test fuel entry listing."""
    
    def test_list_fuel_entries_empty(self, client, auth_headers):
        """Test listing fuel entries when none exist."""
        response = client.get("/api/fuel-entries/", headers=auth_headers)
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["entries"] == []
        assert data["total_count"] == 0
        assert data["page"] == 1
        assert data["page_size"] == 25
        assert data["total_pages"] == 0
    
    def test_list_fuel_entries_with_data(self, client, auth_headers, db_session, test_user, test_vehicle):
        """Test listing fuel entries with existing data."""
        # Create test entries
        entries = []
        for i in range(3):
            entry = FuelEntry(
                user_id=test_user.id,
                vehicle_id=test_vehicle.id,
                date=date.today() - timedelta(days=i),
                odometer_reading=10000 + (i * 100),
                station_name=f"Station {i}",
                fuel_brand="Shell",
                fuel_grade="Regular",
                quantity_liters=Decimal("40.0"),
                total_amount=Decimal("60.00")
            )
            entries.append(entry)
        
        db_session.add_all(entries)
        db_session.commit()
        
        response = client.get("/api/fuel-entries/", headers=auth_headers)
        
        assert response.status_code == 200
        data = response.json()
        
        assert len(data["entries"]) == 3
        assert data["total_count"] == 3
        assert data["page"] == 1
        assert data["page_size"] == 25
        assert data["total_pages"] == 1
        
        # Check that entries are sorted by date descending by default
        dates = [entry["date"] for entry in data["entries"]]
        assert dates == sorted(dates, reverse=True)
    
    def test_list_fuel_entries_pagination(self, client, auth_headers, db_session, test_user, test_vehicle):
        """Test fuel entry pagination."""
        # Create 30 test entries
        entries = []
        for i in range(30):
            entry = FuelEntry(
                user_id=test_user.id,
                vehicle_id=test_vehicle.id,
                date=date.today() - timedelta(days=i),
                odometer_reading=10000 + (i * 100),
                station_name=f"Station {i}",
                fuel_brand="Shell",
                fuel_grade="Regular",
                quantity_liters=Decimal("40.0"),
                total_amount=Decimal("60.00")
            )
            entries.append(entry)
        
        db_session.add_all(entries)
        db_session.commit()
        
        # Test first page
        response = client.get("/api/fuel-entries/?page=1&page_size=10", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        
        assert len(data["entries"]) == 10
        assert data["total_count"] == 30
        assert data["page"] == 1
        assert data["page_size"] == 10
        assert data["total_pages"] == 3
        
        # Test second page
        response = client.get("/api/fuel-entries/?page=2&page_size=10", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        
        assert len(data["entries"]) == 10
        assert data["page"] == 2
    
    def test_list_fuel_entries_filtering(self, client, auth_headers, db_session, test_user, test_vehicle):
        """Test fuel entry filtering."""
        # Create test entries with different attributes
        entry1 = FuelEntry(
            user_id=test_user.id,
            vehicle_id=test_vehicle.id,
            date=date.today() - timedelta(days=5),
            odometer_reading=10000,
            station_name="Shell Station",
            fuel_brand="Shell",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        
        entry2 = FuelEntry(
            user_id=test_user.id,
            vehicle_id=test_vehicle.id,
            date=date.today() - timedelta(days=3),
            odometer_reading=10100,
            station_name="BP Station",
            fuel_brand="BP",
            fuel_grade="Premium",
            quantity_liters=Decimal("35.0"),
            total_amount=Decimal("70.00")
        )
        
        db_session.add_all([entry1, entry2])
        db_session.commit()
        
        # Test brand filtering
        response = client.get("/api/fuel-entries/?fuel_brand=Shell", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert len(data["entries"]) == 1
        assert data["entries"][0]["fuel_brand"] == "Shell"
        
        # Test station filtering
        response = client.get("/api/fuel-entries/?station_name=BP", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert len(data["entries"]) == 1
        assert data["entries"][0]["station_name"] == "BP Station"
        
        # Test date range filtering
        date_from = str(date.today() - timedelta(days=4))
        response = client.get(f"/api/fuel-entries/?date_from={date_from}", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert len(data["entries"]) == 1
        assert data["entries"][0]["fuel_brand"] == "BP"
    
    def test_list_fuel_entries_sorting(self, client, auth_headers, db_session, test_user, test_vehicle):
        """Test fuel entry sorting."""
        # Create test entries
        entry1 = FuelEntry(
            user_id=test_user.id,
            vehicle_id=test_vehicle.id,
            date=date.today() - timedelta(days=2),
            odometer_reading=10000,
            station_name="A Station",
            fuel_brand="Shell",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        
        entry2 = FuelEntry(
            user_id=test_user.id,
            vehicle_id=test_vehicle.id,
            date=date.today() - timedelta(days=1),
            odometer_reading=10100,
            station_name="Z Station",
            fuel_brand="BP",
            fuel_grade="Premium",
            quantity_liters=Decimal("35.0"),
            total_amount=Decimal("70.00")
        )
        
        db_session.add_all([entry1, entry2])
        db_session.commit()
        
        # Test sorting by station name ascending
        response = client.get("/api/fuel-entries/?sort_by=station_name&sort_order=asc", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        
        stations = [entry["station_name"] for entry in data["entries"]]
        assert stations == ["A Station", "Z Station"]
        
        # Test sorting by odometer reading descending
        response = client.get("/api/fuel-entries/?sort_by=odometer_reading&sort_order=desc", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        
        odometers = [entry["odometer_reading"] for entry in data["entries"]]
        assert odometers == [10100, 10000]


class TestGetFuelEntry:
    """Test getting individual fuel entry."""
    
    def test_get_fuel_entry_success(self, client, auth_headers, db_session, test_user, test_vehicle):
        """Test successful fuel entry retrieval."""
        entry = FuelEntry(
            user_id=test_user.id,
            vehicle_id=test_vehicle.id,
            date=date.today(),
            odometer_reading=10000,
            station_name="Shell Station",
            fuel_brand="Shell",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        db_session.add(entry)
        db_session.commit()
        db_session.refresh(entry)
        
        response = client.get(f"/api/fuel-entries/{entry.id}", headers=auth_headers)
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["id"] == entry.id
        assert data["vehicle_id"] == entry.vehicle_id
        assert data["station_name"] == entry.station_name
        assert "unit_price" in data
    
    def test_get_fuel_entry_not_found(self, client, auth_headers):
        """Test getting non-existent fuel entry."""
        response = client.get("/api/fuel-entries/99999", headers=auth_headers)
        
        assert response.status_code == 404
        assert "Fuel entry not found" in response.json()["detail"]


class TestUpdateFuelEntry:
    """Test fuel entry updates."""
    
    def test_update_fuel_entry_success(self, client, auth_headers, db_session, test_user, test_vehicle):
        """Test successful fuel entry update."""
        entry = FuelEntry(
            user_id=test_user.id,
            vehicle_id=test_vehicle.id,
            date=date.today(),
            odometer_reading=10000,
            station_name="Shell Station",
            fuel_brand="Shell",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        db_session.add(entry)
        db_session.commit()
        db_session.refresh(entry)
        
        update_data = {
            "station_name": "Updated Station",
            "fuel_brand": "Updated Brand"
        }
        
        response = client.put(
            f"/api/fuel-entries/{entry.id}",
            json=update_data,
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["station_name"] == "Updated Station"
        assert data["fuel_brand"] == "Updated Brand"
        # Other fields should remain unchanged
        assert data["fuel_grade"] == "Regular"
        assert data["quantity_liters"] == "40.000"
    
    def test_update_fuel_entry_validation_error(self, client, auth_headers, db_session, test_user, test_vehicle):
        """Test fuel entry update with validation error."""
        entry = FuelEntry(
            user_id=test_user.id,
            vehicle_id=test_vehicle.id,
            date=date.today(),
            odometer_reading=10000,
            station_name="Shell Station",
            fuel_brand="Shell",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        db_session.add(entry)
        db_session.commit()
        db_session.refresh(entry)
        
        # Try to update with invalid data
        update_data = {
            "quantity_liters": "-10.0"
        }
        
        response = client.put(
            f"/api/fuel-entries/{entry.id}",
            json=update_data,
            headers=auth_headers
        )
        
        assert response.status_code == 422
    
    def test_update_fuel_entry_not_found(self, client, auth_headers):
        """Test updating non-existent fuel entry."""
        update_data = {"station_name": "Updated Station"}
        
        response = client.put(
            "/api/fuel-entries/99999",
            json=update_data,
            headers=auth_headers
        )
        
        assert response.status_code == 404


class TestDeleteFuelEntry:
    """Test fuel entry deletion."""
    
    def test_delete_fuel_entry_success(self, client, auth_headers, db_session, test_user, test_vehicle):
        """Test successful fuel entry deletion."""
        entry = FuelEntry(
            user_id=test_user.id,
            vehicle_id=test_vehicle.id,
            date=date.today(),
            odometer_reading=10000,
            station_name="Shell Station",
            fuel_brand="Shell",
            fuel_grade="Regular",
            quantity_liters=Decimal("40.0"),
            total_amount=Decimal("60.00")
        )
        db_session.add(entry)
        db_session.commit()
        db_session.refresh(entry)
        
        response = client.delete(f"/api/fuel-entries/{entry.id}", headers=auth_headers)
        
        assert response.status_code == 204
        
        # Verify entry is deleted
        deleted_entry = db_session.query(FuelEntry).filter(FuelEntry.id == entry.id).first()
        assert deleted_entry is None
    
    def test_delete_fuel_entry_not_found(self, client, auth_headers):
        """Test deleting non-existent fuel entry."""
        response = client.delete("/api/fuel-entries/99999", headers=auth_headers)
        
        assert response.status_code == 404